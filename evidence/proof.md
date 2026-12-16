# S2-HI-04 Agent Memory Store proof

Date: Dec 16, 2026. Beta TestNet only, free faucet POKT, zero real money.

## Live proof

- Repo: https://github.com/Jayanng/pocket-agent-memory-store
- Public HTTPS API: https://pocket-agent-memory-store.vercel.app
  Health, namespace, write and read verified live, evidence/https-roundtrip.txt.
- Service ID: agent-memory-store-v1, 500 compute units per relay
- Owner and supplier operator: pokt1l3kvcux5whn6kyr4cye0u3xh0n8kdjgzzc3t24
- Registration tx: AED76655245F8078F13262FD98CC4759D1100D72A6693477E3030A47B0917F07
  Committed height 911509, code 0, gas used 155753.
  On-chain record verified with query service show-service,
  evidence/service-onchain.json. Explorer: https://explorer.pocket.network/services
- Supplier stake tx: FD7A6F60285343D463A8D0E63DB561FE69B7F571E1F497BD45CBAAEE8095BEE9
  Stake 59,500 test POKT, activation height 911541, endpoint REST.
- Gateway: pokt158c47rg4aepztwc2yuw3fsqmmxfd44dku0sspa, staked 5,000 test POKT,
  tx 9280FB701B9BE385F9129D67F712B8A6DE59BB2664335988C5DAEC64582E9A3C
- Application: pokt1ptn5peuatkduezp4v46zjxd4ppllehyjy0qp55, staked 1,100 test POKT
  for agent-memory-store-v1,
  tx EC85B38D9B79603F3A24435B48D2095DD2F79E2700B2EB5AD55D46163B549099
- Delegation tx: B669E91EE4C56247D14B642D662345631BDCEB0C9191FD8085278A656103CE15
- Faucet txs, 100,000 test POKT each: owner
  909BE0C693692B0577254E45A04310D099F2A71660C991B8429554825DB0B08A height 911505,
  gateway 65D7BF69C34428B48C1473E869F939B19F1F316BA1A22383FEFCC7FA47B850B2 height 911506,
  app 8A8897F3D246973786A996D3D9844D387F9B36C1491B7319B5BB558CCD3A75F2 height 911507.

## Verified successful relays

SAGE session f6d110971478c04ca408053e771aa0dd022756c970700c709eecbc5a9edb20cb,
blocks 911541 to 911560, supplier_count 1, our supplier.
RelayMiner metrics: ha_miner_relay_processing_latency_seconds_count
{service_id="agent-memory-store-v1",status_code="success"} 6.
Round trip through the gateway, evidence/relay-roundtrip.txt: namespace
created by relay, value written by relay version 1, read back by relay
exact, health by relay live_entries 1. Token redacted.
GET /v1/identity by relay returned {"service_id":"agent-memory-store-v1"}.

Public endpoint update, Dec 16, 2026: RelayMiner now runs on Johnson's
Instabox machine jayanng under /data/workspace/pocket-memory-store, backend
the public Vercel API, supervised with a restart loop for RelayMiner, tunnel
and SAGE. Supplier endpoint on chain:
https://b964a0fe3f6e02ec-54-201-33-141.serveousercontent.com
Update tx 639A9501C93807DF4F3E4CA8E69888C0E081989F7247D853669546382FDB41B3,
height 911809, code 0, activation 911821, verified by on-chain query.
External plain request returned HTTP 400 invalid relay request in about
1.3 seconds. Relay round trip through SAGE on jayanng, session
3ae5d6874dce4452868386f2a99669c1c0dab067ce2fcb626900672485646c7c, blocks
911821 to 911840, supplier_count 1: identity, namespace, write version 1,
read exact, health ok, RelayMiner metrics success count 8.
Evidence: evidence/relay-public.txt.

Honest limits: jayanng is a free plan machine, auto-suspend after 1800
seconds idle, maximum run 480 minutes, inbound ports blocked so the public
endpoint is a Serveo SSH tunnel. The tunnel hostname stays while the SSH
session lives and the supervisor restarts it, but a restart can change the
hostname, which then needs a supplier update on chain. Cloudflare quick
tunnel DNS returned NXDOMAIN and localhost.run rotated its domain and
throttled requests by 61 seconds, both probed and ruled out live. A stable
production listing still wants a named tunnel or a real public host.

## Docs followed, docs win over assumptions

- https://docs.pocket.network/services/ governed what a service is,
  permissionless registration, explorer listing.
- https://docs.pocket.network/services/register/ governed add-service with
  card file, validate-card first, confirm ID, owner, compute units on chain.
- https://docs.pocket.network/services/deploy/ governed backend rules.
  It states SAGE forwards method, path and query only and drops caller
  headers, so the build was fixed to accept the token in the JSON body,
  and an identity endpoint returning the service ID was added.
- https://docs.pocket.network/node-operators/supplier-staking/ governed
  supplier stake config shape and endpoint advertisement.
- https://docs.pocket.network/node-operators/relayminer-setup/ and the
  HA RelayMiner v0.1.6 standalone mode governed RelayMiner operation,
  checksum verified before running.
- https://docs.pocket.network/sage/ governed SAGE passthrough REST service
  config, type passthrough, rpc_types ["rest"], relay timeout 30s.
- https://docs.pocket.network/get-started/networks/ governed Beta TestNet
  choice, chain pocket-lego-testnet.

## Audit, line by line and live

- Code re-read before running: app.py auth, TTL, version conflict, size
  limits, namespace isolation. Tests re-run after every change, 2 tests OK,
  evidence/local-tests.txt.
- Parameters verified live before staking, never from memory: supplier
  min_stake 59,500 POKT, add_service_fee 1,000 POKT, gateway min 5,000,
  application min 1,000, all from pocketd query params on Beta.
- Service ID checked free on chain before registration, NotFound.
- Card validated with pocketd validate-card, 1476 bytes, valid.
- Addresses cross-checked from keyring output into every config and tx.
- Balances verified 100,000 POKT each after faucet, before staking.
- Every tx verified after broadcast by on-chain query, not by broadcast
  response alone: service record, supplier stake and activation height,
  gateway stake, application stake and delegation list.
- HTTPS verified live after deployment: health 200, identity 200,
  namespace write read round trip exact.
- Relay verified live: session fetched with supplier_count 1, ready true,
  6 successful relays in RelayMiner metrics, round trip values exact.
- Secrets: keyring outside repo at ~/.pocket-memory-store-beta, keys files
  mode 0600, mnemonics never printed or written, tokens redacted in evidence.
- Git identity checked before every commit: Jayanng,
  johnenyenihi2017@gmail.com. No other GitHub account used.
