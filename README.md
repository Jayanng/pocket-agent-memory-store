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

## Live on Pocket Beta TestNet

- Service ID: agent-memory-store-v1, 500 compute units per relay
- Owner and supplier operator: pokt1l3kvcux5whn6kyr4cye0u3xh0n8kdjgzzc3t24
- Registration tx: AED76655245F8078F13262FD98CC4759D1100D72A6693477E3030A47B0917F07, height 911509, code 0
- Supplier stake tx: FD7A6F60285343D463A8D0E63DB561FE69B7F571E1F497BD45CBAAEE8095BEE9, 59,500 test POKT
- Public HTTPS API: https://pocket-agent-memory-store.vercel.app
- Explorer: https://explorer.pocket.network/services
- Supplier endpoint: https://muirg-2a04-4e41-20-3d1a--6cd5-3d1a.run.pinggy-free.link
- Endpoint update tx: 181200C362790F8D326210D2CD1B354F57E6F826A680D682A7EE2256F83C75E4, height 917010, activation 917021
- Proof: evidence/proof.md

Tokens can also travel in the JSON body as "token", because gateways do
not forward caller headers. GET /v1/identity returns the service ID.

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
