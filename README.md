# Agent Memory Store

Persistent key-value memory for AI agents, registered as a Pocket Network
service on Beta TestNet. Agents persist state between runs: goals, progress,
facts, and checkpoints, in isolated namespaces they control with a token.

## API

Create a namespace, token shown once:

    POST /v1/namespaces {"namespace": "my-agent"}

Write, read, list, delete, bearer token required:

    PUT    /v1/memory/{namespace}/{key}   {"value": <any JSON>, "ttl_seconds": 3600}
    GET    /v1/memory/{namespace}/{key}
    GET    /v1/memory/{namespace}?prefix=goal
    DELETE /v1/memory/{namespace}/{key}
    GET    /v1/health

Writes return a version. Send If-Match with the version you read to guard
against two runs overwriting each other. Values up to 64 KB, TTL up to
30 days, tokens stored only as SHA-256 hashes.

## Run locally

    python3 app.py            # PORT and MEMORY_DB env vars optional
    python3 -m unittest discover -s tests -v

Standard library only, SQLite storage, no dependencies to install.

## Deploy on Pocket, Beta TestNet

1. Deploy this API to a public HTTPS endpoint, see deploy/.
2. Register the service on Beta with pocketd, service ID
   agent-memory-store-v1, card in deploy/service-card.template.json.
3. Stake a supplier for the service with test POKT from the Beta faucet.
4. Run RelayMiner pointed at the HTTPS endpoint, config template in
   deploy/relayminer.template.yaml, keys in environment only.
5. Send a real relay through a SAGE gateway and record the evidence:
   service ID, explorer reference, relay request and response, metrics.

No real money at any step. Beta TestNet and free faucet POKT only.
Secrets never enter this repository.
