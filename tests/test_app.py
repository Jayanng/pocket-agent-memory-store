import json, os, sys, tempfile, threading, unittest, urllib.request, urllib.error
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
os.environ["MEMORY_DB"] = tempfile.mktemp(suffix=".db")
import app
from http.server import ThreadingHTTPServer

class MemoryStoreTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), app.Handler)
        cls.port = cls.server.server_address[1]
        threading.Thread(target=cls.server.serve_forever, daemon=True).start()
    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
    def call(self, method, path, body=None, token=None, headers=None):
        req = urllib.request.Request(f"http://127.0.0.1:{self.port}{path}", method=method,
            data=json.dumps(body).encode() if body is not None else None,
            headers={"Content-Type": "application/json", **({"Authorization": f"Bearer {token}"} if token else {}), **(headers or {})})
        try:
            with urllib.request.urlopen(req) as r:
                return r.status, json.loads(r.read())
        except urllib.error.HTTPError as e:
            return e.code, json.loads(e.read())
    def test_full_lifecycle(self):
        status, ns = self.call("POST", "/v1/namespaces", {"namespace": "agent-one"})
        self.assertEqual(status, 201); token = ns["token"]
        status, _ = self.call("POST", "/v1/namespaces", {"namespace": "agent-one"})
        self.assertEqual(status, 409)
        status, put = self.call("PUT", "/v1/memory/agent-one/goal", {"value": {"task": "ship", "step": 1}}, token)
        self.assertEqual((status, put["version"]), (201, 1))
        status, got = self.call("GET", "/v1/memory/agent-one/goal", token=token)
        self.assertEqual(got["value"]["task"], "ship")
        status, _ = self.call("GET", "/v1/memory/agent-one/goal", token="wrong")
        self.assertEqual(status, 401)
        status, put2 = self.call("PUT", "/v1/memory/agent-one/goal", {"value": {"task": "ship", "step": 2}}, token, {"If-Match": "1"})
        self.assertEqual(put2["version"], 2)
        status, _ = self.call("PUT", "/v1/memory/agent-one/goal", {"value": 3}, token, {"If-Match": "1"})
        self.assertEqual(status, 412)
        status, listing = self.call("GET", "/v1/memory/agent-one", token=token)
        self.assertEqual(listing["count"], 1)
        status, _ = self.call("DELETE", "/v1/memory/agent-one/goal", token=token)
        self.assertEqual(status, 200)
        status, _ = self.call("GET", "/v1/memory/agent-one/goal", token=token)
        self.assertEqual(status, 404)
    def test_validation_and_health(self):
        status, health = self.call("GET", "/v1/health")
        self.assertEqual((status, health["status"]), (200, "ok"))
        status, _ = self.call("POST", "/v1/namespaces", {"namespace": "Bad Name!"})
        self.assertEqual(status, 400)
        status, ns = self.call("POST", "/v1/namespaces", {"namespace": "agent-two"})
        token = ns["token"]
        status, _ = self.call("PUT", "/v1/memory/agent-two/k", {"value": "x", "ttl_seconds": 0}, token)
        self.assertEqual(status, 400)
        status, put = self.call("PUT", "/v1/memory/agent-two/temp", {"value": [1, 2], "ttl_seconds": 60}, token)
        self.assertEqual(status, 201); self.assertIsNotNone(put["expires_at"])
        status, _ = self.call("GET", "/v1/memory/ghost-ns/k", token=token)
        self.assertEqual(status, 404)

if __name__ == "__main__":
    unittest.main()
