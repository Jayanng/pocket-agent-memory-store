#!/usr/bin/env python3
"""Generate RelayMiner standalone config from environment, then exec it.

Required env: SUPPLIER_PRIVATE_KEY (64 hex chars, host secret, never in repo).
Optional: PORT (default 18080), BACKEND_URL (default public Vercel API).
"""
import os, sys

key = os.environ.get("SUPPLIER_PRIVATE_KEY", "").strip()
if len(key) != 64 or any(c not in "0123456789abcdefABCDEF" for c in key):
    sys.exit("SUPPLIER_PRIVATE_KEY must be set as a host secret, 64 hex characters")
port = os.environ.get("PORT", "18080")
backend = os.environ.get("BACKEND_URL", "https://pocket-agent-memory-store.vercel.app")
os.makedirs("/tmp/relayminer", exist_ok=True)
with open("/tmp/relayminer/supplier-keys.yaml", "w") as f:
    f.write("keys:\n  - \"%s\"\n" % key)
os.chmod("/tmp/relayminer/supplier-keys.yaml", 0o600)
config = f"""
pocket_node:
  query_node_rpc_url: "https://sauron-rpc.beta.infra.pocket.network"
  query_node_grpc_url: "sauron-grpc.beta.infra.pocket.network:443"
  chain_id: "pocket-lego-testnet"
  grpc_insecure: false
keys:
  keys_file: "/tmp/relayminer/supplier-keys.yaml"
storage:
  path: "/tmp/relayminer/standalone.db"
metrics:
  enabled: true
  addr: "127.0.0.1:19092"
logging:
  level: "info"
  format: "json"
relayer:
  listen_addr: "0.0.0.0:{port}"
  services:
    agent-memory-store-v1:
      validation_mode: eager
      timeout_profile: fast
      max_body_size_bytes: 1000000
      default_backend: rest
      backends:
        rest:
          url: "{backend}"
          health_check:
            enabled: true
            endpoint: "/v1/health"
            expected_body: '"ok"'
            interval_seconds: 10
            timeout_seconds: 5
            unhealthy_threshold: 3
            healthy_threshold: 2
miner:
  block_time_seconds: 30
"""
with open("/tmp/relayminer/standalone.yaml", "w") as f:
    f.write(config)
os.execvp("pocket-relay-miner", ["pocket-relay-miner", "standalone", "--config", "/tmp/relayminer/standalone.yaml"])
