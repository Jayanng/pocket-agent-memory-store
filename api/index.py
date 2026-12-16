#!/usr/bin/env python3
"""Agent Memory Store: persistent key-value memory for AI agents.

Standard library only. SQLite storage, namespace isolation, bearer token
auth per namespace, TTL expiry, optimistic concurrency with versions.
"""
import hashlib, hmac, json, os, re, secrets, sqlite3, threading, time, uuid
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs, unquote

DB_PATH = os.environ.get("MEMORY_DB", "/tmp/memory.db")
MAX_VALUE_BYTES = 65536
MAX_TTL = 30 * 24 * 3600
NAME_RE = re.compile(r"^[a-z0-9][a-z0-9_-]{2,63}$")
KEY_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._:/-]{0,255}$")
_lock = threading.Lock()

def db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL")
    conn.executescript("""
    CREATE TABLE IF NOT EXISTS namespaces(
      name TEXT PRIMARY KEY, token_hash TEXT NOT NULL, created_at INTEGER NOT NULL);
    CREATE TABLE IF NOT EXISTS entries(
      namespace TEXT NOT NULL, key TEXT NOT NULL, value TEXT NOT NULL,
      version INTEGER NOT NULL, created_at INTEGER NOT NULL,
      updated_at INTEGER NOT NULL, expires_at INTEGER,
      PRIMARY KEY(namespace, key));
    """)
    return conn

def token_hash(token):
    return hashlib.sha256(token.encode()).hexdigest()

class ApiError(Exception):
    def __init__(self, status, code, message):
        self.status, self.code, self.message = status, code, message

def now():
    return int(time.time())

def require_auth(conn, namespace, header):
    if not NAME_RE.match(namespace or ""):
        raise ApiError(400, "invalid_namespace", "namespace must be 3-64 chars: lowercase letters, digits, - or _")
    row = conn.execute("SELECT token_hash FROM namespaces WHERE name=?", (namespace,)).fetchone()
    if row is None:
        raise ApiError(404, "namespace_not_found", "namespace does not exist, create it first")
    token = (header or "").removeprefix("Bearer ").strip()
    if not token or not hmac.compare_digest(token_hash(token), row["token_hash"]):
        raise ApiError(401, "unauthorized", "valid namespace bearer token required")

def entry_view(row):
    return {"namespace": row["namespace"], "key": row["key"],
            "value": json.loads(row["value"]), "version": row["version"],
            "created_at": row["created_at"], "updated_at": row["updated_at"],
            "expires_at": row["expires_at"]}

class Handler(BaseHTTPRequestHandler):
    server_version = "AgentMemoryStore/1.0"
    def log_message(self, fmt, *args):
        pass
    def send_json(self, status, payload):
        body = json.dumps(payload).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("X-Request-Id", uuid.uuid4().hex)
        self.end_headers()
        self.wfile.write(body)
    def read_json(self):
        length = int(self.headers.get("Content-Length") or 0)
        if length > MAX_VALUE_BYTES + 8192:
            raise ApiError(413, "too_large", "request body too large")
        raw = self.rfile.read(length) if length else b"{}"
        try:
            data = json.loads(raw)
        except json.JSONDecodeError:
            raise ApiError(400, "invalid_json", "body must be valid JSON")
        if not isinstance(data, dict):
            raise ApiError(400, "invalid_json", "body must be a JSON object")
        return data
    def route(self, method):
        parsed = urlparse(self.path)
        parts = [unquote(p) for p in parsed.path.split("/") if p]
        query = parse_qs(parsed.query)
        conn = db()
        try:
            with _lock:
                return self.dispatch(method, parts, query, conn)
        finally:
            conn.close()
    def dispatch(self, method, parts, query, conn):
        if parts == ["v1", "identity"] and method == "GET":
            return 200, {"service_id": "agent-memory-store-v1", "service": "agent-memory-store"}
        if parts == ["v1", "health"] and method == "GET":
            count = conn.execute("SELECT COUNT(*) c FROM entries WHERE expires_at IS NULL OR expires_at>?", (now(),)).fetchone()["c"]
            return 200, {"status": "ok", "service": "agent-memory-store", "live_entries": count, "time": now()}
        if parts == ["v1", "namespaces"] and method == "POST":
            data = self.read_json()
            name = data.get("namespace", "")
            if not NAME_RE.match(name or ""):
                raise ApiError(400, "invalid_namespace", "namespace must be 3-64 chars: lowercase letters, digits, - or _")
            if conn.execute("SELECT 1 FROM namespaces WHERE name=?", (name,)).fetchone():
                raise ApiError(409, "namespace_exists", "namespace already exists")
            token = "ams_" + secrets.token_urlsafe(32)
            conn.execute("INSERT INTO namespaces VALUES(?,?,?)", (name, token_hash(token), now()))
            conn.commit()
            return 201, {"namespace": name, "token": token,
                         "note": "store this token now, it is shown once and only its hash is kept"}
        if len(parts) >= 4 and parts[:2] == ["v1", "memory"]:
            namespace, key = parts[2], "/".join(parts[3:])
            if not KEY_RE.match(key):
                raise ApiError(400, "invalid_key", "key must be 1-256 safe characters")
            body_data = self.read_json() if method in ("PUT", "POST") else {}
            auth = self.headers.get("Authorization")
            if not auth and body_data.get("token"):
                auth = "Bearer " + str(body_data["token"])
            if not auth and query.get("token"):
                auth = "Bearer " + query["token"][0]
            require_auth(conn, namespace, auth)
            conn.execute("DELETE FROM entries WHERE namespace=? AND expires_at IS NOT NULL AND expires_at<=?", (namespace, now()))
            conn.commit()
            if method in ("PUT", "POST"):
                data = body_data
                if "value" not in data:
                    raise ApiError(400, "missing_value", "value is required, any JSON value")
                encoded = json.dumps(data["value"], separators=(",", ":"), sort_keys=True)
                if len(encoded.encode()) > MAX_VALUE_BYTES:
                    raise ApiError(413, "value_too_large", "value exceeds 65536 bytes")
                ttl = data.get("ttl_seconds")
                if ttl is not None and (not isinstance(ttl, int) or ttl < 1 or ttl > MAX_TTL):
                    raise ApiError(400, "invalid_ttl", "ttl_seconds must be an integer between 1 and 2592000")
                existing = conn.execute("SELECT * FROM entries WHERE namespace=? AND key=?", (namespace, key)).fetchone()
                if_match = self.headers.get("If-Match")
                if if_match is not None:
                    expected = if_match.strip().strip('"')
                    current = str(existing["version"]) if existing else "0"
                    if expected != current:
                        raise ApiError(412, "version_conflict", f"expected version {expected}, current version {current}")
                t = now()
                version = (existing["version"] + 1) if existing else 1
                created = existing["created_at"] if existing else t
                expires = t + ttl if ttl else None
                conn.execute("INSERT OR REPLACE INTO entries VALUES(?,?,?,?,?,?,?)",
                             (namespace, key, encoded, version, created, t, expires))
                conn.commit()
                row = conn.execute("SELECT * FROM entries WHERE namespace=? AND key=?", (namespace, key)).fetchone()
                return (200 if existing else 201), entry_view(row)
            if method == "GET" and key != "_list":
                row = conn.execute("SELECT * FROM entries WHERE namespace=? AND key=?", (namespace, key)).fetchone()
                if row is None:
                    raise ApiError(404, "key_not_found", "no live entry for this key")
                return 200, entry_view(row)
            if method == "DELETE":
                cur = conn.execute("DELETE FROM entries WHERE namespace=? AND key=?", (namespace, key))
                conn.commit()
                if cur.rowcount == 0:
                    raise ApiError(404, "key_not_found", "no live entry for this key")
                return 200, {"deleted": True, "namespace": namespace, "key": key}
        if len(parts) == 3 and parts[:2] == ["v1", "memory"] and method == "GET":
            namespace = parts[2]
            body_data = self.read_json() if method in ("PUT", "POST") else {}
            auth = self.headers.get("Authorization")
            if not auth and body_data.get("token"):
                auth = "Bearer " + str(body_data["token"])
            if not auth and query.get("token"):
                auth = "Bearer " + query["token"][0]
            require_auth(conn, namespace, auth)
            prefix = (query.get("prefix") or [""])[0]
            rows = conn.execute(
                "SELECT key, version, updated_at, expires_at FROM entries WHERE namespace=? AND key LIKE ? AND (expires_at IS NULL OR expires_at>?) ORDER BY key LIMIT 1000",
                (namespace, prefix + "%", now())).fetchall()
            return 200, {"namespace": namespace, "count": len(rows),
                         "keys": [dict(r) for r in rows]}
        raise ApiError(404, "not_found", "route not found")
    def handle_method(self, method):
        try:
            status, payload = self.route(method)
            self.send_json(status, payload)
        except ApiError as e:
            self.send_json(e.status, {"error": {"code": e.code, "message": e.message}})
        except Exception:
            self.send_json(500, {"error": {"code": "internal", "message": "internal error"}})
    do_GET = lambda s: s.handle_method("GET")
    do_POST = lambda s: s.handle_method("POST")
    do_PUT = lambda s: s.handle_method("PUT")
    do_DELETE = lambda s: s.handle_method("DELETE")

def main():
    port = int(os.environ.get("PORT", "8080"))
    db().close()
    ThreadingHTTPServer(("0.0.0.0", port), Handler).serve_forever()

if __name__ == "__main__":
    main()


handler = Handler
