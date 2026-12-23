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

Public endpoint update, Dec 16, 2026: RelayMiner runs on Johnson's
Instabox machine jayanng under /data/workspace/pocket-memory-store, backend
the public Vercel API, supervised with a restart loop for RelayMiner, tunnel
and SAGE, plus a waking schedule that checks the endpoint every 10 minutes,
resumes the machine if needed, and restarts the tunnel, RelayMiner or SAGE
through the supervisor. Supplier endpoint on chain:
https://jwjji-54-201-33-141.run.pinggy-free.link
Update tx DEC764DE864D9231A237E6C671F22E4CF3E440CF11AB6E60B69E7607F84F2CB8,
height 911926, code 0, gas used 161252, activation 911941, verified by
on-chain query, stake unchanged 59500001000upokt.
External plain request returned HTTP 400 invalid relay request.
Relay round trip through SAGE on jayanng, session
363bb03c5a5b504cd39d51913c2dc12e488e2db25b7e2c8724dc6b1ab43f246f, blocks
911941 to 911960, supplier_count 1: identity 200 agent-memory-store-v1,
namespace 201, write 201 version 1, read 200 exact, health 200 ok,
RelayMiner metrics success count 15.
Evidence: evidence/relay-public.txt.

Endpoint refresh, Dec 16, 2026: the tunnel hostname changed and the
supplier endpoint on chain was updated services-only, same stake
59500001000upokt, to:
https://gasvd-2600-1f14-34cf-7b47-3bd--a8.run.pinggy-free.link
Update tx ECDA363B066942FA00B7DA0EB84001A8D44ADC2694E44C0FCC402D09BA684224,
height 912061, code 0, gas used 161344, activation 912081, verified by
on-chain query. External plain request returned HTTP 400 invalid relay
request. Relay round trip through SAGE on jayanng, session
29cd2de2772f41fe0286809ad2c21ec89a7d4ace9da145aeed521c89187bb5ac, blocks
912081 to 912100, supplier_count 1: identity 200 agent-memory-store-v1,
namespace relay-1797452409 created 201, write 201 version 1, read 200
exact, health 200 ok, RelayMiner metrics success count 20.
Evidence: evidence/relay-public.txt.

Endpoint refresh, Dec 16, 2026: the tunnel hostname changed and the
supplier endpoint on chain was updated services-only, same stake
59500001000upokt, to:
https://trnms-2600-1f14-34cf-7b47-3bd--a8.run.pinggy-free.link
Update tx 4D786624DC5EDC65F8ABCFE2F611B4EEDE1BA811EEC79BD03B024002DDE0551B,
height 912180, code 0, gas used 161884, activation 912181, verified by
on-chain query. External plain request returned HTTP 400 invalid relay
request. Relay round trip through SAGE on jayanng, session
c74be5ca3785cf64fe9e46d0bba32c56638775d1d69eaf74fc3e33995bfda568, blocks
912181 to 912200, supplier_count 1: identity 200 agent-memory-store-v1,
namespace relay-1797455531 created 201, write 201 version 1, read 200
exact, health 200 ok.
Evidence: evidence/relay-public.txt.

Endpoint refresh, Dec 16, 2026: the tunnel hostname changed and the
supplier endpoint on chain was updated services-only, same stake
59500001000upokt, to:
https://zzjop-2600-1f14-34cf-7b47-3bd--a8.run.pinggy-free.link
Update tx 4BE3557FBFB3966CC03093537BE5F79CA04B2B1EA315D73D598390BB6A065827,
height 912280, code 0, gas used 161884, activation 912281, verified by
on-chain query. External plain request returned HTTP 400 invalid relay
request. Relay round trip through SAGE on jayanng, session
2f97371e737ea90fff9d57b9612cbc4e013ecf6ec0a3c1d784cfdb0c26828b34, blocks
912281 to 912300, supplier_count 1: identity 200 agent-memory-store-v1,
namespace relay-1797458579 created 201, write 201 version 1, read 200
exact, health 200 ok, RelayMiner metrics success count 30.
Evidence: evidence/relay-public.txt.

Endpoint refresh, Dec 16, 2026: the tunnel hostname changed and the
supplier endpoint on chain was updated services-only, same stake
59500001000upokt, to:
https://fyprx-2600-1f14-34cf-7b47-3bd--a8.run.pinggy-free.link
Update tx 978F565026DC789A9724EA07E8BC987B59EA359F2C674C6FDF6658E860E6BD66,
height 912396, code 0, gas used 161884, activation 912401, verified by
on-chain query. External plain request returned HTTP 400 invalid relay
request. Relay round trip through SAGE on jayanng, session
8dd248c44b7ad203150fa2c118433f501b81a8bbc800b92d2835849908cf797e, blocks
912401 to 912420, supplier_count 1: identity 200 agent-memory-store-v1,
namespace relay-1797462141 created 201, write 201 version 1, read 200
exact, health 200 ok, RelayMiner metrics success count 35.
Evidence: evidence/relay-public.txt.

Endpoint refresh, Dec 17, 2026: the tunnel hostname changed and the
supplier endpoint on chain was updated services-only, same stake
59500001000upokt, to:
https://fndtr-2a04-4e41-4-5c3a--ce46-5c3a.run.pinggy-free.link
Update tx C4ABCFDD4E07F4DDF4377976366E006C9E253661A3EAE50E024A33195EF7514B,
height 912586, code 0, gas used 161884, activation 912601, verified by
on-chain query. External plain request returned HTTP 400 invalid relay
request. Relay round trip through SAGE, session
81c55b3e25ef20fe77574bb16b850df254c986b6cde6fb942b074d9bc6fbe336, blocks
912601 to 912620, supplier_count 1: identity 200 agent-memory-store-v1,
namespace relay-1797468234 created 201, write 201 version 1, read 200
exact, health 200 ok, RelayMiner metrics 9 relays served and published.
Evidence: evidence/relay-public.txt.

Endpoint refresh, Dec 17, 2026: the tunnel hostname changed and the
supplier endpoint on chain was updated services-only, same stake
59500001000upokt, to:
https://cdcxt-2606-54c1-1-15c--58e-23.run.pinggy-free.link
Update tx 2595505869226FC07BD363EE17E4E4322242FCBE77445CE2FB8D0EAA2CE6BCE9,
height 912631, code 0, gas used 204998, activation 912641, verified by
on-chain query. External plain request returned HTTP 400 invalid relay
request. Relay round trip through SAGE, session
458bf29ae19e68331522529656a3591569ff72ca124b05674cf4e8b2e1bad1d3, blocks
912641 to 912660, supplier_count 1: identity 200 agent-memory-store-v1,
namespace relay-1797469545 created 201, write 201 version 1, read 200
exact, health 200 ok, RelayMiner metrics success count 11.
Evidence: evidence/relay-public.txt.

Endpoint refresh, Dec 17, 2026: the tunnel hostname changed and the
supplier endpoint on chain was updated services-only, same stake
59500001000upokt, to:
https://euwzu-2606-54c1-1-cd8--4d2-60.run.pinggy-free.link
Update tx 4C8FC8AE698D72D587188A63C7B1823160758201984736C40EFA50F01A298A61,
height 912672, code 0, gas used 204854, activation 912681, verified by
on-chain query. External plain request returned HTTP 400 invalid relay
request. Relay round trip through SAGE, session
3457e5833c5638ca28e6d8480cb5d949864c4bf292738e234f59a8ffb1bcc5d7, blocks
912681 to 912700, supplier_count 1: identity 200 agent-memory-store-v1,
namespace relay-1797470782 created 201, write 201 version 1, read 200
exact, health 200 ok, RelayMiner metrics success count 16.
Evidence: evidence/relay-public.txt.

Endpoint refresh, Dec 17, 2026: the tunnel hostname changed and the
supplier endpoint on chain was updated services-only, same stake
59500001000upokt, to:
https://fvdix-2a04-4e41-20-2ac1--276a-2ac1.run.pinggy-free.link
Update tx 64E4F7871DA30ABB874412650609EAFB5322B2C0C22B60E93C992304CBDB7647,
height 912711, code 0, gas used 204910, activation 912721, verified by
on-chain query. External plain request returned HTTP 400 invalid relay
request. Relay round trip through SAGE, session
6f60d5b32c237f3ba13c81bf1ee9997f8a583c2cfa9ece391e890cb4f7f8088f, blocks
912721 to 912740, supplier_count 1: identity 200 agent-memory-store-v1,
namespace relay-1797471925 created 201, write 201 version 1, read 200
exact, health 200 ok.
Evidence: evidence/relay-public.txt.

Endpoint refresh, Dec 17, 2026: the tunnel hostname changed and the
supplier endpoint on chain was updated services-only, same stake
59500001000upokt, to:
https://koumu-2606-54c1-1-15c--58d-4b.run.pinggy-free.link
Update tx 6B2F24FA306A39A82EB3615F68D2528E0D6A4B1A5C5C2E6D05EA68EF6DABD4D5,
height 912791, code 0, gas used 161760, activation 912801, verified by
on-chain query. External plain request returned HTTP 400 invalid relay
request. Relay round trip through SAGE, session
4c25668ecd3d8320b7bcf1a92765cc3ad8ad181aa5d9d9c82e05980840d92fda, blocks
912801 to 912820, supplier_count 1: identity 200 agent-memory-store-v1,
namespace relay-1797474302 created 201, write 201 version 1, read 200
exact, health 200 ok.
Evidence: evidence/relay-public.txt.

Endpoint refresh, Dec 17, 2026: the tunnel hostname changed and the
supplier endpoint on chain was updated services-only, same stake
59500001000upokt, to:
https://slmjh-2a04-4e41-4-35f8--ee8f-b5f8.run.pinggy-free.link
Update tx 5E4791A5D07FFC1DE55743220D025D55BC98094E2B414BECCC72D786316A6641,
height 912829, code 0, gas used 205050, activation 912841, verified by
on-chain query. External plain request returned HTTP 400 invalid relay
request. Relay round trip through SAGE, session
e3821d347f53ace5dce6f865e04c5ae62efaef28e16b4d3b21ab74c0a11c8fec, blocks
912841 to 912860, supplier_count 1: identity 200 agent-memory-store-v1,
namespace relay-1797475526 created 201, write 201 version 1, read 200
exact, health 200 ok.
Evidence: evidence/relay-public.txt.

Endpoint refresh, Dec 17, 2026: the tunnel hostname changed and the
supplier endpoint on chain was updated services-only, same stake
59500001000upokt, to:
https://jdpnw-2a04-4e41-50-1c13--d94c-9c13.run.pinggy-free.link
Update tx 3FF0FCD62698EB788CB31FF2480A8297AAD700327F0A4FCCD92A3AD885991725,
height 912851, code 0, gas used 205054, activation 912861, verified by
on-chain query. External plain request returned HTTP 400 invalid relay
request. Relay round trip through SAGE, session
49d7f35a3e1d55e1f2e9913f2c9e086d3f5c712bf05f2b022d0749514288e0f0, blocks
912861 to 912880, supplier_count 1: identity 200 agent-memory-store-v1,
namespace relay-1797476224 created 201, write 201 version 1, read 200
exact, health 200 ok.
Evidence: evidence/relay-public.txt.

Endpoint refresh, Dec 17, 2026: the tunnel hostname changed and the
supplier endpoint on chain was updated services-only, same stake
59500001000upokt, to:
https://ygopv-87-81-226-29.run.pinggy-free.link
Update tx 0259A7E0F87096460BB3630CD22B2DFED12E4BE10EF3CC9E094DFBD7A9A9B1A6,
height 912891, code 0, gas used 204554, activation 912901, verified by
on-chain query. External plain request returned HTTP 400 invalid relay
request. Relay round trip through SAGE, session
c13ebd7875fbf641dcb686e47671b867b0112abcb0a4e04b4e0c0a33b00c50e6, blocks
912901 to 912920, supplier_count 1: identity 200 agent-memory-store-v1,
namespace relay-1797477447 created 201, write 201 version 1, read 200
exact, health 200 ok.
Evidence: evidence/relay-public.txt.

Endpoint refresh, Dec 17, 2026: the tunnel hostname changed and the
supplier endpoint on chain was updated services-only, same stake
59500001000upokt, to:
https://fwmcs-2a04-4e41-0-123a--401c-923a.run.pinggy-free.link
Update tx 9AB673299FC8984F15214B6A21B8934503D73CCD02BE73C07BB2AFB0F85EFCD8,
height 912927, code 0, gas used 204618, activation 912941, verified by
on-chain query. External plain request returned HTTP 400 invalid relay
request. Relay round trip through SAGE, session
05b5d246e32336891b4246cdc10a06130079949a4e2ee7b3a720211202a2721f, blocks
912941 to 912960, supplier_count 1: identity 200 agent-memory-store-v1,
namespace relay-1797478570 created 201, write 201 version 1, read 200
exact, health 200 ok.
Evidence: evidence/relay-public.txt.

Endpoint refresh, Dec 17, 2026: the tunnel hostname changed and the
supplier endpoint on chain was updated services-only, same stake
59500001000upokt, to:
https://fsqag-2a04-4e41-20-a3d--91bd-a3d.run.pinggy-free.link
Update tx B425CD07790179FEF0E604DD6CC2B4EDC5CDA572060B8C448535589D510FD165,
height 912950, code 0, gas used 204542, activation 912961, verified by
on-chain query. External plain request returned HTTP 400 invalid relay
request. Relay round trip through SAGE, session
19bd6c7afc924c6bf7bb76683ef486c956a988410509b3aab54e5d412f94c3f8, blocks
912961 to 912980, supplier_count 1: identity 200 agent-memory-store-v1,
namespace relay-1797479167 created 201, write 201 version 1, read 200
exact, health 200 ok.
Evidence: evidence/relay-public.txt.

Endpoint refresh, Dec 17, 2026: the tunnel hostname changed and the
supplier endpoint on chain was updated services-only, same stake
59500001000upokt, to:
https://hzlqj-2a04-4e41-20-365e--8c3b-365e.run.pinggy-free.link
Update tx CDB618037409EE2D6925026E2FC038332364E0E5C9143B06A009695DE6FBC04A,
height 913026, code 0, gas used 161888, activation 913041, verified by
on-chain query. External plain request returned HTTP 400 invalid relay
request. Relay round trip through SAGE, session
4731bbde4d498edc20b62ab59bc24c08ca1a5a17d58ccd4a913dcc5ba7f96413, blocks
913041 to 913060, supplier_count 1: identity 200 agent-memory-store-v1,
namespace relay-1797481580 created 201, write 201 version 1, read 200
exact, health 200 ok.
Evidence: evidence/relay-public.txt.

Endpoint refresh, Dec 17, 2026: the tunnel hostname changed and the
supplier endpoint on chain was updated services-only, same stake
59500001000upokt, to:
https://etqvb-2a04-4e41-8-58d1--fcdf-58d1.run.pinggy-free.link
Update tx 8123732D21A0F2F72B732079DBD39E159096D9AD48CA41209FF9437E364035C6,
height 913106, code 0, gas used 161920, activation 913121, verified by
on-chain query. External plain request returned HTTP 400 invalid relay
request. Relay round trip through SAGE, session
5b457b07da1fa9109e4671ab07ae50ecd71ee0ccdabf0d272fe943866358970a, blocks
913121 to 913140, supplier_count 1: identity 200 agent-memory-store-v1,
namespace relay-1797484027 created 201, write 201 version 1, read 200
exact, health 200 ok.
Evidence: evidence/relay-public.txt.

Endpoint refresh, Dec 17, 2026: the tunnel hostname changed and the
supplier endpoint on chain was updated services-only, same stake
59500001000upokt, to:
https://zmduh-104-29-193-195.run.pinggy-free.link
Update tx 002FBBD3C8180BD7ED157C04B64045BE5F91E3D0E7FB779686DFBC96B9AC6CDF,
height 913144, code 0, gas used 204640, activation 913161, verified by
on-chain query. External plain request returned HTTP 400 invalid relay
request. Relay round trip through SAGE, session
9639e57dca44bcc6305a6e16b66114d20ec17695be78fb124cc286b1279187fb, blocks
913161 to 913180, supplier_count 1: identity 200 agent-memory-store-v1,
namespace relay-1797485266 created 201, write 201 version 1, read 200
exact, health 200 ok.
Evidence: evidence/relay-public.txt.

Endpoint refresh, Dec 17, 2026: the tunnel hostname changed and the
supplier endpoint on chain was updated services-only, same stake
59500001000upokt, to:
https://ivjux-2a04-4e41-4c-65b6--853a-e5b6.run.pinggy-free.link
Update tx 9EC0250D2A6358C1013B21400FAEFFF243C918D657B321E88CC3070015101E53,
height 913184, code 0, gas used 204700, activation 913201, verified by
on-chain query. External plain request returned HTTP 400 invalid relay
request. Relay round trip through SAGE, session
1e1cce65fc43548de0ee8af342c60d084322cced29696e81e4237f5e84707da1, blocks
913201 to 913220, supplier_count 1: identity 200 agent-memory-store-v1,
namespace relay-1797486476 created 201, write 201 version 1, read 200
exact, health 200 ok.
Evidence: evidence/relay-public.txt.

Endpoint refresh, Dec 17, 2026: the tunnel hostname changed and the
supplier endpoint on chain was updated services-only, same stake
59500001000upokt, to:
https://zjwif-2a04-4e41-24-166f--d78a-966f.run.pinggy-free.link
Update tx 621F7D9418179CEC98A37D97215EFADD1E9663B51D17691423A89A1063CA431D,
height 913224, code 0, gas used 204733, activation 913241, verified by
on-chain query. External plain request returned HTTP 400 invalid relay
request. Relay round trip through SAGE, session
5546d0f7bb2c14e6f723be54ef4065e054950e9f3d5a62e8516320f3b8a89b0f, blocks
913241 to 913260, supplier_count 1: identity 200 agent-memory-store-v1,
namespace relay-1797487705 created 201, write 201 version 1, read 200
exact, health 200 ok.
Evidence: evidence/relay-public.txt.

Endpoint refresh, Dec 17, 2026: the supplier endpoint on chain was
updated services-only, same stake 59500001000upokt, to:
https://zjwif-2a04-4e41-24-166f--d78a-966f.run.pinggy-free.link
Update tx DA49454ADBCEFBAB8E55B17990CE9F89B108B71481ACA08219A5E7D7269B3948,
height 913244, code 0, gas used 205276, activation 913261, verified by
on-chain query. External plain request returned HTTP 400 invalid relay
request. Relay round trip through SAGE, session
f1e5db123e76ef6bab21f27eff51b8f043e66032f5641df186cd67dd070347f8, blocks
913261 to 913280, supplier_count 1: identity 200 agent-memory-store-v1,
namespace created 201, write 201 version 1, read 200 exact, health 200 ok.
Evidence: evidence/relay-public.txt.

Endpoint refresh, Dec 17, 2026: the tunnel hostname changed and the
supplier endpoint on chain was updated services-only, same stake
59500001000upokt, to:
https://tqiip-2a04-4e41-4-3a98--52c5-ba98.run.pinggy-free.link
Update tx 94A3959DB7D2C28E6C44E3BCBB791D22F7B42F61A024BEF7B193991BDBCCCE95,
height 913362, code 0, gas used 161920, activation 913381, verified by
on-chain query. External plain request returned HTTP 400 invalid relay
request. Relay round trip through SAGE, session
231f9c49b13e8599656e39a87649b36d2ac16a3c4720c8ad3b03537eb55ff894, blocks
913381 to 913400, supplier_count 1: identity 200 agent-memory-store-v1,
namespace relay-1797491919 created 201, write 201 version 1, read 200
exact, health 200 ok.
Evidence: evidence/relay-public.txt.

Endpoint refresh, Dec 17, 2026: the tunnel hostname changed and the
supplier endpoint on chain was updated services-only, same stake
59500001000upokt, to:
https://ghlqo-2a04-4e41-2c-28e6--a163-a8e6.run.pinggy-free.link
Update tx 0F2751EAB2C04EB29C16008054943257B268AB3DEE1D03EBF8D3242FE6D0F5AA,
height 913462, code 0, gas used 161924, activation 913481, verified by
on-chain query. External plain request returned HTTP 400 invalid relay
request. Relay round trip through SAGE, session
c876c80ca984bf2293706dd0878d077be4abde1d5a4ea3d80b359ecea8f7374d, blocks
913481 to 913500, supplier_count 1: identity 200 agent-memory-store-v1,
namespace relay-1797494992 created 201, write 201 version 1, read 200
exact, health 200 ok.
Evidence: evidence/relay-public.txt.

Endpoint refresh, Dec 17, 2026: the tunnel hostname changed and the
supplier endpoint on chain was updated services-only, same stake
59500001000upokt, to:
https://chkvu-2a04-4e41-8-22a1--fad1-a2a1.run.pinggy-free.link
Update tx D14DB1136CA98DFD0305534869E4BC38F3E3CBD1709C4F07833AAF777C113C11,
height 913598, code 0, gas used 161920, activation 913601, verified by
on-chain query. External plain request returned HTTP 400 invalid relay
request. Relay round trip through SAGE, session
474f2ed2ed928b25ebfd47707d6a859c5844692e924b2f191ed2224b4bc69973, blocks
913601 to 913620, supplier_count 1: identity 200 agent-memory-store-v1,
namespace relay-1797498670 created 201, write 201 version 1, read 200
exact, health 200 ok.
Evidence: evidence/relay-public.txt.


Endpoint refresh, Dec 17, 2026: the tunnel hostname changed and the
supplier endpoint on chain was updated services-only, same stake
59500001000upokt, to:
https://dmjxk-2a04-4e41-24-3d71--96fd-bd71.run.pinggy-free.link
Update tx 4D86B5FDA05D5596494788DF25159A9FC883929BFEC9A319022230A9537F34F5,
height 913639, code 0, gas used 161924, activation 913641, verified by
on-chain query. External plain request returned HTTP 400 invalid relay
request. Relay round trip through SAGE, session
8a207c2dc30f63f2d7b58df43a9e2efedf8dc70651300c9e0dcd77dfc5f968bd, blocks
913641 to 913660, supplier_count 1: identity 200 agent-memory-store-v1,
namespace relay-1797499878 created 201, write 201 version 1, read 200
exact, health 200 ok.
Evidence: evidence/relay-public.txt.


Endpoint refresh, Dec 17, 2026: the tunnel hostname changed and the
supplier endpoint on chain was updated services-only, same stake
59500001000upokt, to:
https://rtxrk-104-29-194-55.run.pinggy-free.link
Update tx B2A44118A9AF03C22785D0248890DE6147C704B1DD9E43EA1547FAB70A6F45FC,
height 913737, code 0, gas used 161320, activation 913741, verified by
on-chain query. External plain request returned HTTP 400 invalid relay
request. Relay round trip through SAGE, session
e528fa765b88130d394b5ee034a408f089d5e8df29d892b592cd44a57d473577, blocks
913741 to 913760, supplier_count 1: identity 200 agent-memory-store-v1,
namespace relay-1797502887 created 201, write 201 version 1, read 200
exact, health 200 ok.
Evidence: evidence/relay-public.txt.

Endpoint refresh, Dec 17, 2026: the tunnel hostname changed and the
supplier endpoint on chain was updated services-only, same stake
59500001000upokt, to:
https://tqdaa-87-81-224-47.run.pinggy-free.link
Update tx 707920FEEA89C250DD58684712A82A9B13CE57FBC6B15635BB38B75316769115,
height 913777, code 0, gas used 160704, activation 913781, verified by
on-chain query. External plain request returned HTTP 400 invalid relay
request. Relay round trip through SAGE, session
60a6882f273417acd2680700500752ddea4872aed1b6d3a8c5ea07cf5fda82f6, blocks
913781 to 913800, supplier_count 1: identity 200 agent-memory-store-v1,
namespace relay-1797504093 created 201, write 201 version 1, read 200
exact, health 200 ok.
Evidence: evidence/relay-public.txt.

Endpoint refresh, Dec 17, 2026: the tunnel hostname changed and the
supplier endpoint on chain was updated services-only, same stake
59500001000upokt, to:
https://zdbcn-87-81-226-1.run.pinggy-free.link
Update tx F736EF46024C86D9982FA8C9147B9153B879C5F034C9AF59EB94226E62DCA907,
height 913914, code 0, gas used 160628, activation 913921, verified by
on-chain query. External plain request returned HTTP 400 invalid relay
request. Relay round trip through SAGE, session
1d6b794f12faf4cb0b4d6f4be94c0678f4d27d298d2133860f39b349b3ddb5bd, blocks
913921 to 913940, supplier_count 1: identity 200 agent-memory-store-v1,
namespace relay-1797508345 created 201, write 201 version 1, read 200
exact, health 200 ok.
Evidence: evidence/relay-public.txt.

Endpoint refresh, Dec 17, 2026: the tunnel hostname changed and the
supplier endpoint on chain was updated services-only, same stake
59500001000upokt, to:
https://zxqfs-2606-54c1-1-9ba--62-10a.run.pinggy-free.link
Update tx AFEFEB1A38D26B2124178FEEA6F4DB6782632831FF071AC61CE3C89479399D4E,
height 913953, code 0, gas used 203816, activation 913961, verified by
on-chain query. External plain request returned HTTP 400 invalid relay
request. Relay round trip through SAGE, session
fc7df68889f98ed0301b9328592b765a37a14099b13f0912a98022c67deb08dc, blocks
913961 to 913980, supplier_count 1: identity 200 agent-memory-store-v1,
namespace relay-1797509578 created 201, write 201 version 1, read 200
exact, health 200 ok.
Evidence: evidence/relay-public.txt.

Endpoint refresh, Dec 17, 2026: the tunnel hostname changed and the
supplier endpoint on chain was updated services-only, same stake
59500001000upokt, to:
https://kpztp-2606-54c1-1-14ed--286-d8.run.pinggy-free.link
Update tx 3286D52C853FAF3D2F1924A8178D5D3BC9DDF95ED0700AED7127C8621221D86F,
height 913994, code 0, gas used 204282, activation 914001, verified by
on-chain query. External plain request returned HTTP 400 invalid relay
request. Relay round trip through SAGE, session
97c944ea71917d2f8083bcf6a39ef15e6a657b66fdaaea8f9d31b8c4c4ac4166, blocks
914001 to 914020, supplier_count 1: identity 200 agent-memory-store-v1,
namespace relay-1797510832 created 201, write 201 version 1, read 200
exact, health 200 ok.
Evidence: evidence/relay-public.txt.

Endpoint refresh, Dec 17, 2026: the tunnel hostname changed and the
supplier endpoint on chain was updated services-only, same stake
59500001000upokt, to:
https://lowyt-2606-54c1-1-daa--1d0-be.run.pinggy-free.link
Update tx 120301FFBDA3F53365A6EFCCA661FDCD52DAB70C0E9ABD5D3AE37C024DA51D7A,
height 914053, code 0, gas used 161619, activation 914061, verified by
on-chain query. External plain request returned HTTP 400 invalid relay
request. Relay round trip through SAGE, session
8aa86866ed1b5ad6416e10437b7c478f93b568b98d358b398d1abc45655e11bb, blocks
914061 to 914080, supplier_count 1: identity 200 agent-memory-store-v1,
namespace relay-1797512722 created 201, write 201 version 1, read 200
exact, health 200 ok.
Evidence: evidence/relay-public.txt.

Endpoint refresh, Dec 17, 2026: the tunnel hostname changed and the
supplier endpoint on chain was updated services-only, same stake
59500001000upokt, to:
https://oxclh-87-81-228-124.run.pinggy-free.link
Update tx B0602446F85ED00C356B9FE93BFE14A2EC9584AFD7F0C88266BBEFDEF19A4B64,
height 914092, code 0, gas used 204306, activation 914101, verified by
on-chain query. External plain request returned HTTP 400 invalid relay
request. Relay round trip through SAGE, session
cf404ff3da0a6c11d0dc904f9eef8416a6080f1181eed0e1a94da66fc1cf7bb1, blocks
914101 to 914120, supplier_count 1: identity 200 agent-memory-store-v1,
namespace relay-1797513900 created 201, write 201 version 1, read 200
exact, health 200 ok.
Evidence: evidence/relay-public.txt.

Endpoint refresh, Dec 17, 2026: the tunnel hostname changed and the
supplier endpoint on chain was updated services-only, same stake
59500001000upokt, to:
https://kasse-2a04-4e41-4c-7fc--11e2-7fc.run.pinggy-free.link
Update tx C2E4E7F3CF644139D4EA9A4AF16DD6FD712CA0758E054EF2A5E681AB3542074E,
height 914131, code 0, gas used 204434, activation 914141, verified by
on-chain query. External plain request returned HTTP 400 invalid relay
request. Relay round trip through SAGE, session
4a70149f6e387fc90a8c40bad401ece5027b5399d922c5fb5117b9d558637e7e, blocks
914141 to 914160, supplier_count 1: identity 200 agent-memory-store-v1,
namespace relay-1797515097 created 201, write 201 version 1, read 200
exact, health 200 ok.
Evidence: evidence/relay-public.txt.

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
  checks, namespace isolation. Tests re-run after every change, 2 tests OK,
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

## Endpoint refresh 2026-12-17

- Supplier endpoint: https://swxce-2a04-4e41-8-6737--dafd-6737.run.pinggy-free.link
- Endpoint update tx: 610744B424148BC1AAC3137BB7DA08AFA51D13AEC6661293B090F2306E5E344F, height 914193, activation 914201
- Relay round trip exact through SAGE: identity 200 agent-memory-store-v1, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-17

- Supplier endpoint: https://lyusi-2606-54c1-1-eff--50c-36.run.pinggy-free.link
- Endpoint update tx: 5895E1EC3C3E20A178DCB1223593F3FBA45D8A5C9D0A536BD4056371C2553BF8, height 914231, activation 914241
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-17

- Supplier endpoint: https://pylpw-2a04-4e41-2c-74dd--cb83-74dd.run.pinggy-free.link
- Endpoint update tx: 377067D421FF9DBA0BE3F44A08782CC58412BDA46F75E6B9C52DB3CB09D4B098, height 914269, activation 914281
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-17

- Supplier endpoint: https://ajjcb-2a04-4e41-4-5cfe--6455-5cfe.run.pinggy-free.link
- Endpoint update tx: AFA3CB2ABE7AED47F2AA18A73010C6132C0C69D9E1E8B570A0519B975EF154D9, height 914308, activation 914321
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-17

- Supplier endpoint: https://ufxqf-87-81-236-103.run.pinggy-free.link
- Endpoint update tx: 5068895008C3970930CAA3DDE10C515992C2AA2DEA855FCBED7E4E21E16D5916, height 914348, activation 914361
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-17

- Supplier endpoint: https://ivxum-2a04-4e41-2c-1fe1--14c3-1fe1.run.pinggy-free.link
- Endpoint update tx: 79B417793C3AF46F47732E34461C26933D07BEF183EEDE3DB875A005C4EB9174, height 914368, activation 914381
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-17

- Supplier endpoint: https://bmwze-2a04-4e41-c-20c7--1cce-a0c7.run.pinggy-free.link
- Endpoint update tx: 2EAC92A80B105F5032562A0F5FF9BF127E4CE42A1F493B3DAD59DBA28CAC8C21, height 914409, activation 914421
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-17

- Supplier endpoint: https://aokuj-104-29-196-211.run.pinggy-free.link
- Endpoint update tx: 6C395096151BFABB9FCCB8A3386F4A80C27C2B8E82F03E68BDE502766BB2B640, height 914448, activation 914461
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-17

- Supplier endpoint: https://ykwmo-2a04-4e41-4-52a1--4f4-52a1.run.pinggy-free.link
- Endpoint update tx: 64D1ED0653CE7116ED4F83B4DA68D8FF3AA95D4B25C2D0D3215BBE014E23444E, height 914485, activation 914501
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-17

- Supplier endpoint: https://yjbea-2a04-4e41-14-731d--7b4d-f31d.run.pinggy-free.link
- Endpoint update tx: 4C26F123DBFB684B23FBAE80C2C1CFD3F992B28D722ED30344D2F118FB90B683, height 914524, activation 914541
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-17

- Supplier endpoint: https://cxvhe-2a04-4e41-0-7b97--6850-fb97.run.pinggy-free.link
- Endpoint update tx: FA3AFBE0A0D5872363F8118B52F944DB1ABD11A8DC307A440B3A64677D4551B4, height 914687, activation 914701
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-17

- Supplier endpoint: https://kczaq-2a04-4e41-c-323e--91da-b23e.run.pinggy-free.link
- Endpoint update tx: ABE9E5BB08985686A36B1FB24622007596F734222447C6C63BFC6555C4155071, height 914822, activation 914841
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-17

- Supplier endpoint: https://xobob-2a04-4e41-4c-6318--1564-e318.run.pinggy-free.link
- Endpoint update tx: 92BB1AA4A9A2D484B5D6D3100CB9F462A20C241CC5A2EC08B50C0121D8D9F723, height 914948, activation 914961
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-17

- Supplier endpoint: https://csyhs-2a04-4e41-50-4b25--9618-4b25.run.pinggy-free.link
- Endpoint update tx: 2373209F336162DF84A9C7D957A7142F8A52D8ADDA30505CBC44A11067C53930, height 915018, activation 915021
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-17

- Supplier endpoint: https://ncrie-2a04-4e41-20-74c4--f95d-f4c4.run.pinggy-free.link
- Endpoint update tx: 1B7A7737DB953D5FCFD7DAE9376F4BDA5A6C5D972D06BA185145525D642FEEE2, height 915070, activation 915081
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-17

- Supplier endpoint: https://ljqmy-2a04-4e41-8-6a97--a51d-6a97.run.pinggy-free.link
- Endpoint update tx: 4743DEABA3A4CE14B0FEC06D7637664776BE182238048BAFEA52B9CF281AD9BA, height 915118, activation 915121
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-17

- Supplier endpoint: https://amtpn-104-29-196-211.run.pinggy-free.link
- Endpoint update tx: 1B399628D7EAB8E6B7943E62BA5D0EA8AB7F2C48DAFC3008A86F2D1A10502F3A, height 915176, activation 915181
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-17

- Supplier endpoint: https://lgdit-104-29-200-164.run.pinggy-free.link
- Endpoint update tx: 880EC70C2F1700BCEAD11561B63C8C743E91FEDD048CE5099458752849CDB3B0, height 915337, activation 915341
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-18

- Supplier endpoint: https://pqmhl-2a04-4e41-20-70c2--87a1-70c2.run.pinggy-free.link
- Endpoint update tx: 8B7DA5F802154CDB08DD5E9EDCBE84FB49E6616405A4776AA3AA0CBA77C4B42C, height 915512, activation 915521
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-18

- Supplier endpoint: https://xfspu-2606-54c1-1-14ed--416-3c.run.pinggy-free.link
- Endpoint update tx: 7E19BF6FAAB409CD1E3E425DD81A54489F5F5C22443A4B11F31FC51B9EAFCA15, height 915551, activation 915561
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-18

- Supplier endpoint: https://axmog-2606-54c1-1-9ba--62-115.run.pinggy-free.link
- Endpoint update tx: ECB9F107B66B42491D542629E0C461402973B88EEF4109BD932AF97713EA3C77, height 915671, activation 915681
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-18

- Supplier endpoint: https://cnazd-2a04-4e41-34-aaa--7324-aaa.run.pinggy-free.link
- Endpoint update tx: 441D077E3439DBEDEA54C6A3EFCA4F2A1A604F1D86EE2386683D64703E2D529C, height 915928, activation 915941
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-18

- Supplier endpoint: https://hhwft-2606-54c1-1-eff--50c-80.run.pinggy-free.link
- Endpoint update tx: B4481F3D7223D71213A971F1C6585043584DBC33684A7B89659498F799121FD1, height 916044, activation 916061
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-18

- Supplier endpoint: https://ymgyt-2a04-4e41-4-647--93c8-647.run.pinggy-free.link
- Endpoint update tx: 13A29ED9968214740DDFE4A76289626A6C85EB85B84BD41081C3DFF67179ACCE, height 916082, activation 916101
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-18

- Supplier endpoint: https://hrlth-87-81-224-112.run.pinggy-free.link
- Endpoint update tx: 725CF8890894F70FBCAD691D6DD0C53AEA7D37F00332D62C2611A9B44634E5E2, height 916145, activation 916161
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-18

- Supplier endpoint: https://nmhxq-87-81-224-83.run.pinggy-free.link
- Endpoint update tx: 9DF3D7576C4622FEFEB3914993159027EFDA72205F0C1B13A9472B339D632AEC, height 916280, activation 916281
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-18

- Supplier endpoint: https://ongab-2a04-4e41-34-61ff--d0e8-61ff.run.pinggy-free.link
- Endpoint update tx: 8A0C686BAD7D119FFB00ADCE88FBF239FC71049EDF72C8AF51508D8553ACAA46, height 916300, activation 916301
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-18

- Supplier endpoint: https://njgzk-2a04-4e41-8-20e2--3439-a0e2.run.pinggy-free.link
- Endpoint update tx: 20647C48CC35E81CAF1708EDD811B6CB56839E35362ADCADDC92C0CD6A5C4F1F, height 916340, activation 916341
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-18

- Supplier endpoint: https://cuhdq-104-29-200-239.run.pinggy-free.link
- Endpoint update tx: 80D1559EF440FA4991EA27A042FCD84FA352C20636E78E3A2F469E16B2222BCC, height 916380, activation 916381
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-18

- Supplier endpoint: https://phylf-104-29-194-33.run.pinggy-free.link
- Endpoint update tx: 170BA90B627D03690A554D5BA98428D607ACF6E8C1F12222170F19959E1DA03D, height 916401, activation 916421
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-18

- Supplier endpoint: https://vdbag-2606-54c1-1-eff--5dd-11.run.pinggy-free.link
- Endpoint update tx: 87E741EDF9DC9D89F997B133D2C572D7BF08BC3AAC9433DB3298CADA0F527619, height 916458, activation 916461
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-18

- Supplier endpoint: https://mngqw-104-29-197-140.run.pinggy-free.link
- Endpoint update tx: 7F74E59F47253713DD3A3E7AA41E55E6F140061F0322DA9EA2EEA9B1ABFE73BD, height 916478, activation 916481
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-18

- Supplier endpoint: https://sifdt-2a04-4e41-0-5147--a3a1-5147.run.pinggy-free.link
- Endpoint update tx: 1141A0E1017537B3E3486CEA182118AB8B59AA60D23752A2E1BA083F2E35AF30, height 916577, activation 916581
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-18

- Supplier endpoint: https://hzgyd-2606-54c1-1-cd8--281-9a.run.pinggy-free.link
- Endpoint update tx: 6E3491F766CF44ABA6352CDF5C4C8CB9B4F68B19A53DA631179D93DCA5AEFD8F, height 916618, activation 916621
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-18

- Supplier endpoint: https://fnkwe-2a04-4e41-4-391e--ef1f-391e.run.pinggy-free.link
- Endpoint update tx: 7F41E34817BAB2BD896BF6575309504D32302B8D854AFB8441FE6ED6E0205079, height 916753, activation 916761
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-18

- Supplier endpoint: https://vdtxd-2a04-4e41-c-35a3--44a0-35a3.run.pinggy-free.link
- Endpoint update tx: 1C824FB0DD76F873D8C2BFEDD8730D92CF9C70061EABF4631FA15D0BE81D4FE2, height 916814, activation 916821
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-18

- Supplier endpoint: https://esqlo-2a04-4e41-0-3119--6ae4-b119.run.pinggy-free.link
- Endpoint update tx: 2F7976038455524369D5A11952DCA1E3463FE16F0EC65DEF4A5D67ADF587EF64, height 916853, activation 916861
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-18

- Supplier endpoint: https://eepqa-2606-54c1-1-15c--58e-2d.run.pinggy-free.link
- Endpoint update tx: 42AF832AF062CD2E88B8985B32E2BE15CD0396D0E5A339E3561AB503FD010D3C, height 916893, activation 916901
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-18

- Supplier endpoint: https://cthyx-2606-54c1-1-cd8--580-4.run.pinggy-free.link
- Endpoint update tx: 4B3BFC80452B70CF4C79834C225B0EAD34D8B3C5ACA258F668DABBA05AB9E02B, height 916932, activation 916941
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-18

- Supplier endpoint: https://mjnuf-2a04-4e41-24-554e--ad45-d54e.run.pinggy-free.link
- Endpoint update tx: DCE08E208DDF642EB624427AAA1FA98A92083DCA72B4B44F3D50670028B1F964, height 916970, activation 916981
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-18

- Supplier endpoint: https://muirg-2a04-4e41-20-3d1a--6cd5-3d1a.run.pinggy-free.link
- Endpoint update tx: 181200C362790F8D326210D2CD1B354F57E6F826A680D682A7EE2256F83C75E4, height 917010, activation 917021
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-18

- Supplier endpoint: https://vpayy-87-81-226-49.run.pinggy-free.link
- Endpoint update tx: 217ACD420D0D56094EAF9C5C59DEB2C0AB97147FA04AD55315C3338D0F59015E, height 917052, activation 917061
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-18

- Supplier endpoint: https://bbfuq-2606-54c1-1-9ba--62-11f.run.pinggy-free.link
- Endpoint update tx: DD2AA9D16E2F89BA632650365833938779DBE07B57D464F1D051059B7499B170, height 917091, activation 917101
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-18

- Supplier endpoint: https://azavq-2a04-4e41-34-5ce7--8851-dce7.run.pinggy-free.link
- Endpoint update tx: C45665983650A50D88A0F8C2A9A2B36AC7FAF176C054DA5FF56F30DA1502FA8D, height 917129, activation 917141
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-18

- Supplier endpoint: https://bxvls-104-29-197-140.run.pinggy-free.link
- Endpoint update tx: 162EEA4E5A3744D9024BF77B4544545CDF5DE08694175369D28FBEFBFEEEEB34, height 917188, activation 917201
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-18

- Supplier endpoint: https://ecajz-2a04-4e41-24-62d9--63bc-62d9.run.pinggy-free.link
- Endpoint update tx: 17EEC171EC42A25410ABAF4A4131F8E65760CA61083FF7C417B9925D078B88F1, height 917228, activation 917241
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-18

- Supplier endpoint: https://cipia-2a04-4e41-4-ff5--3199-8ff5.run.pinggy-free.link
- Endpoint update tx: 80E89C0323655437E6E8078E9041484A0B18D13C15E0CF876E6733174FCD2425, height 917267, activation 917281
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-18

- Supplier endpoint: https://mhodf-87-81-233-32.run.pinggy-free.link
- Endpoint update tx: F8221FB1875809F2FA31CE95FD2B592F0D54D20B68D06C503BF2B01CD9A3B73E, height 917307, activation 917321
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-18

- Supplier endpoint: https://uvoxw-2a04-4e41-4c-16ea--68bf-16ea.run.pinggy-free.link
- Endpoint update tx: 5D701F53B55C61884FD556A282FCAB8E84C1F07F8C74D3371B59A7DE5F0CDA87, height 917347, activation 917361
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-18

- Supplier endpoint: https://ektkz-2606-54c1-1-cd8--580-6.run.pinggy-free.link
- Endpoint update tx: 52A584BF0F498E4F38EB112F50704373E8264E67FCF9E2D5BA42B926DBA2BE59, height 917386, activation 917401
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-18

- Supplier endpoint: https://rrcor-2a04-4e41-24-f1f--a246-8f1f.run.pinggy-free.link
- Endpoint update tx: 84061B4CBEDFDC337220EA4A794CE692C72FCCEACD4E20EBE7995F1E6EB18D90, height 917424, activation 917441
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-18

- Supplier endpoint: https://mqleh-2a04-4e41-4-26f8--294e-26f8.run.pinggy-free.link
- Endpoint update tx: CFCF55D0547520AB47CBAE12784DEF80E5B5A9510932967E5210ADB8434A1E6F, height 917463, activation 917481
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-18

- Supplier endpoint: https://ndmsr-2a04-4e41-24-2118--2105-2118.run.pinggy-free.link
- Endpoint update tx: 51028709A2497AB9C1A9B1E9F23D5945C8A6192FEF65B56892CDEFEC49ED603D, height 917504, activation 917521
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-18

- Supplier endpoint: https://odzls-2a04-4e41-14-1f30--7d77-9f30.run.pinggy-free.link
- Endpoint update tx: 7615351694C40A2E852E21DF3D3546DA506C14E709B20B540FDD7BB19D9447DC, height 917542, activation 917561
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-18

- Supplier endpoint: https://hsgsz-2a04-4e41-34-6f13--4f7f-6f13.run.pinggy-free.link
- Endpoint update tx: 16EA488EF2C1821AAA32C7A8F818872FAA496D765D1214E68C60DBB234FB8C8B, height 917601, activation 917621
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-18

- Supplier endpoint: https://whjih-2a04-4e41-50-1461--c058-9461.run.pinggy-free.link
- Endpoint update tx: 41FA472AD683D22309BE65849194F2362C265DD9848B5A9792D1E3C1DCC7BDD2, height 917641, activation 917661
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-18

- Supplier endpoint: https://wmqxt-104-29-196-211.run.pinggy-free.link
- Endpoint update tx: 2059215C2A22F8768A52C617BF94F36052A240ED9255503406FCB510208AEA3D, height 917680, activation 917681
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-18

- Supplier endpoint: https://aunrj-2606-54c1-1-9ba--2c7-6b.run.pinggy-free.link
- Endpoint update tx: A27476B1BD9606E9A6055B9F66EA190BE5DFCC028828AD7A0043D228FEAA016C, height 917722, activation 917741
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-18

- Supplier endpoint: https://fnpvf-2606-54c1-1-9ba--62-106.run.pinggy-free.link
- Endpoint update tx: A820E86779539859644939F68E09A822346DF15FC716B82CE9EE6E6FCEA7765D, height 917780, activation 917781
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-18

- Supplier endpoint: https://jwpvk-2a04-4e41-8-2713--a392-2713.run.pinggy-free.link
- Endpoint update tx: E738FA5130EAA39936DFD82AF310202B1BA35534D6B611920DCDBCC5AD2FD1E6, height 917819, activation 917821
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-18

- Supplier endpoint: https://ijgdd-2a04-4e41-50-1198--b072-9198.run.pinggy-free.link
- Endpoint update tx: BA00B34184EEAADBA67912C95642DED999B0E63C4B647F5C0EBEBED8E1C0184A, height 917860, activation 917861
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-18

- Supplier endpoint: https://huxin-2a04-4e41-20-3b2e--b73c-3b2e.run.pinggy-free.link
- Endpoint update tx: B70C5D5F6A5FDA597933284FAD65660AEBF265384472F6A0E81310EAE3422A4D, height 917898, activation 917901
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-18

- Supplier endpoint: https://xuxfl-2606-54c1-1-9ba--62-103.run.pinggy-free.link
- Endpoint update tx: 3FA7043EA54C24BF1DA69C5E9F59015D5590690674FEF70C4971D93AAEB445F4, height 917940, activation 917941
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-18

- Supplier endpoint: https://vfkoq-2a04-4e41-20-4782--d0b1-4782.run.pinggy-free.link
- Endpoint update tx: 1837BB469AF399A2D1EFFF6FC3FFD3C3C0A1A7248222C9C974B768515B45CDB0, height 917950, activation 917961
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-18

- Supplier endpoint: https://lwwog-2a04-4e41-2c-65fd--7f5e-65fd.run.pinggy-free.link
- Endpoint update tx: 49A5CDE6DAF893E4FCB7353D787705200C8A340BAD412D12D8AEBD75A3F90DA1, height 917997, activation 918001
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-18

- Supplier endpoint: https://afczs-2606-54c1-1-15c--41a-37.run.pinggy-free.link
- Endpoint update tx: F3232BE0452BCFD50B05EE6E12643672990C69A7A37B315740EE4C9ACB8B85D6, height 918038, activation 918041
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-18

- Supplier endpoint: https://lgdzz-2a04-4e41-50-4a8f--e85a-ca8f.run.pinggy-free.link
- Endpoint update tx: 91E868E0A24B7AD84381C254F93B9F7874DA2485C5BC3C588114C68DA8BC18A7, height 918075, activation 918081
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-19

- Supplier endpoint: https://xzkge-87-81-230-59.run.pinggy-free.link
- Endpoint update tx: 2A85CE1DC94A8CA052B2F217AA010BE9CDA4F53BE3AF17F686D3FF08876D814F, height 918097, activation 918101
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-19

- Supplier endpoint: https://nyclg-2a04-4e41-4-4153--e3bd-c153.run.pinggy-free.link
- Endpoint update tx: 9FD8A03F1A2EF1BDE292C1741159166147C2BE0FB601B71F66408F207B9F3DDE, height 918136, activation 918141
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-19

- Supplier endpoint: https://ynvlx-2606-54c1-1-14ed--4d3-3a.run.pinggy-free.link
- Endpoint update tx: 4AD69B1D41FB91BBC13A2252ADB84EC251141B9DE439219F2D6FCC27A6C118D7, height 918178, activation 918181
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-19

- Supplier endpoint: https://aacsl-2606-54c1-1-230--417-64.run.pinggy-free.link
- Endpoint update tx: 393B8A318717DE195AD775687A1CC99A63B6CCBA798238BB0DCC308556E614C5, height 918216, activation 918221
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-19

- Supplier endpoint: https://attcn-2606-54c1-1-14ed--1fb-74.run.pinggy-free.link
- Endpoint update tx: B727A80858AF65410CAB52CAE2EC36E78F2AAB71702A1FBEEA2B54BF36A9B3A7, height 918351, activation 918361
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-19

- Supplier endpoint: https://uhfhi-2a04-4e41-0-900--2a37-8900.run.pinggy-free.link
- Endpoint update tx: 8E6C69710C9328A01C978FFE813C66A3E796C4EA470841CADBB2902C7F0201E2, height 918391, activation 918401
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-19

- Supplier endpoint: https://bohri-2606-54c1-1-230--501-5c.run.pinggy-free.link
- Endpoint update tx: 8D3755E1C15DDE5E35F314061EBD775B57D0B6E040BC1AE0046825D7C649003A, height 918431, activation 918441
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-19

- Supplier endpoint: https://jscza-2606-54c1-1-15c--419-47.run.pinggy-free.link
- Endpoint update tx: 2B505C34B46F0173326454B06E2DBFB9F6ED0F184163582895DF529F4BE4DB0C, height 918450, activation 918461
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-19

- Supplier endpoint: https://qulri-2606-54c1-1-eff--15e-109.run.pinggy-free.link
- Endpoint update tx: 4FE3F26596D768030F92BF9E33CA0F8390E70EED7DEB54C2BAE1C2CE76EAEFC0, height 918490, activation 918501
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-19

- Supplier endpoint: https://lpwcx-2a04-4e41-8-5c08--71d1-dc08.run.pinggy-free.link
- Endpoint update tx: F690E53BAAC86F3F73025D557C5095EB3B167B1A531E4B986A6FDA7DAE1B8F66, height 918529, activation 918541
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-19

- Supplier endpoint: https://zpfjp-2606-54c1-1-15c--58d-73.run.pinggy-free.link
- Endpoint update tx: EB4238956319632D5EB987C3AE0001D81B85690F0D931F436B397880BD902741, height 918568, activation 918581
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-19

- Supplier endpoint: https://epeyk-87-81-230-120.run.pinggy-free.link
- Endpoint update tx: BCA36154DB470F141BEF449011783EAA9FAEE8C1B451C621F368701FE772C3DA, height 918608, activation 918621
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-19

- Supplier endpoint: https://aqazq-2a04-4e41-34-6024--252a-e024.run.pinggy-free.link
- Endpoint update tx: 434E4C0A813FAFBBBFE722D18B9D7AB6F1D4F23D111B72C1BF7DF9563007FEED, height 918668, activation 918681
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-19

- Supplier endpoint: https://yzcjz-2a04-4e41-8-6441--6ccf-6441.run.pinggy-free.link
- Endpoint update tx: C8AF6581AEBEDA0B3CC0EA4C3C4C79E40F9F6D398210C155D8440EB15CCE1A3C, height 918707, activation 918721
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-19

- Supplier endpoint: https://frbkh-2606-54c1-1-cd8--5e1-31.run.pinggy-free.link
- Endpoint update tx: F78976E174E74EE305DB144FC92DDCB77F667AFE1F0E28A3DAE64861B5FA05F2, height 918746, activation 918761
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-19

- Supplier endpoint: https://iagdw-2a04-4e41-20-569e--540c-569e.run.pinggy-free.link
- Endpoint update tx: 56BF8FCFA36C35EFF1B67B103846F699D9E5A1E1EE8E66A8A087250E11290806, height 918786, activation 918801
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-19

- Supplier endpoint: https://lhzru-2a04-4e41-14-5606--e717-5606.run.pinggy-free.link
- Endpoint update tx: AAD3BA2342C63702DDC7C9914F51DB638BEF7CA07A0583F98D7B61AF3FB9EFA8, height 918824, activation 918841
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-19

- Supplier endpoint: https://vdztn-2a04-4e41-14-3a79--5502-ba79.run.pinggy-free.link
- Endpoint update tx: 6B8CA9C0733018CB3D8E5B6F0323F53D71C846A74B47A4B6D2E61F32F1F230D8, height 918904, activation 918921
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-19

- Supplier endpoint: https://wnebr-2a04-4e41-28-4233--7a8e-c233.run.pinggy-free.link
- Endpoint update tx: FF6A672D8BD1E10112EF68FE30236EC25DF2E984DEF18363FFBCEC927EC78C95, height 918943, activation 918961
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-19

- Supplier endpoint: https://fsczb-2a04-4e41-28-4650--40cd-4650.run.pinggy-free.link
- Endpoint update tx: 7EF6FC6B2FFEF4BDA78BF168D639DECDD3B73192EF669D1CF7CE789D8114F953, height 919080, activation 919081
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-19

- Supplier endpoint: https://vovxu-2606-54c1-1-cd8--3ce-3.run.pinggy-free.link
- Endpoint update tx: 487D6C4D134FB9935D14F915B0A0961A6A6738BE4D5967A318B607493D171BD8, height 919181, activation 919201
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-19

- Supplier endpoint: https://rnpsi-2a04-4e41-4c-1cab--c80a-9cab.run.pinggy-free.link
- Endpoint update tx: AE5F78153B6F937EA0538FE2D59EDF541EB8FC69E7DB5F80F703DB342B83460A, height 919238, activation 919241
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-19

- Supplier endpoint: https://kepbv-2a04-4e41-8-32fc--4900-32fc.run.pinggy-free.link
- Endpoint update tx: 004D21ED9A9E06CB08D18E0596AA2482C5E14A7EA4DC8C43117741202B456CD2, height 919258, activation 919261
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-19

- Supplier endpoint: https://skhgc-2a04-4e41-50-3ea4--feea-3ea4.run.pinggy-free.link
- Endpoint update tx: 339566828F1AA4EDC1FCF7996232B3D4C7C869CBE3046A7D8C9C0CD3750FE245, height 919277, activation 919281
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-19

- Supplier endpoint: https://zshxr-2a04-4e41-14-136--3cb6-136.run.pinggy-free.link
- Endpoint update tx: 239FB929DA24DF0416A4AE2C8EB4BA1A63D18FCF23616D9724B4FE8AA3CDEB1F, height 919317, activation 919321
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-19

- Supplier endpoint: https://xmmoj-2a04-4e41-4-1917--12c3-1917.run.pinggy-free.link
- Endpoint update tx: 4DB86EA79CD76D197E37FA6C46494D08C4C3990A0E274EF6F539283A431055EB, height 919357, activation 919361
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-19

- Supplier endpoint: https://cocor-2a04-4e41-c-3ae9--f26a-bae9.run.pinggy-free.link
- Endpoint update tx: AEA6AA727D471CFFF85B0082BE2A274304122C77F074B0A025ACEA444E61A924, height 919396, activation 919401
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-19

- Supplier endpoint: https://qwnry-2a04-4e41-0-3002--6fa2-b002.run.pinggy-free.link
- Endpoint update tx: 48A079C0845F0BB79D86311F434950B162E27B8DC14B9B087D8B0035110892C9, height 919416, activation 919421
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-19

- Supplier endpoint: https://fykon-2a04-4e41-4-3878--a8ce-3878.run.pinggy-free.link
- Endpoint update tx: 4CEA8122DBCD44D358AE0722B80D72F552657ECE32246B4026F1683520537C7D, height 919457, activation 919461
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-19

- Supplier endpoint: https://xddyj-2a04-4e41-24-1707--b7c2-9707.run.pinggy-free.link
- Endpoint update tx: 7CCCEF7E509E286B8BBA25BF60194586D7895BA707B938227F208A714F83CAA1, height 919592, activation 919601
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-19

- Supplier endpoint: https://tuqkk-87-81-230-78.run.pinggy-free.link
- Endpoint update tx: AC7814398376C4D05246869F874DBA35626409CA49792FA43E009E9D3CE29A3E, height 919652, activation 919661
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-19

- Supplier endpoint: https://bcstf-87-81-224-37.run.pinggy-free.link
- Endpoint update tx: FD988BABB7337E31C56982ED66BF3AB21EFBDB8FF2BAC5CD8956705A14FEA851, height 919692, activation 919701
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-19

- Supplier endpoint: https://hhzny-104-29-194-191.run.pinggy-free.link
- Endpoint update tx: B6BBB081A97FD9B3078CE91F938B6DEB559253A732435EF8C9346E47573EB5B6, height 919731, activation 919741
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-19

- Supplier endpoint: https://subon-2606-54c1-1-6f--4f9-17.run.pinggy-free.link
- Endpoint update tx: 58C578A99CB7E56A1706840124C9A344776D78697B9F0A684007501F56A376F1, height 919772, activation 919781
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-19

- Supplier endpoint: https://jtgml-2606-54c1-1-14ed--4d3-16.run.pinggy-free.link
- Endpoint update tx: 4E4AA99623ABE6123CCDB3927AEBE7C712BC39DBA91027CD84F76E478FD76E89, height 919812, activation 919821
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-19

- Supplier endpoint: https://widjw-2a04-4e41-20-6f56--f67e-6f56.run.pinggy-free.link
- Endpoint update tx: BF9981C3D80B9488739E836108277E2BE333589E637A215AB0D0887234FD8749, height 919851, activation 919861
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-19

- Supplier endpoint: https://fzkln-104-29-196-211.run.pinggy-free.link
- Endpoint update tx: B464F4E32278A9E9798B2D5020A7182A7C7D5785EEF967DDE3D3670FAC230BFF, height 919890, activation 919901
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-19

- Supplier endpoint: https://hiayz-2606-54c1-1-9ba--62-56.run.pinggy-free.link
- Endpoint update tx: CB2BEF7D4AE8292E05255623E250F009482F9A5B48FF46F46C661CD88495AFB5, height 919929, activation 919941
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-19

- Supplier endpoint: https://dlndo-87-81-231-68.run.pinggy-free.link
- Endpoint update tx: A76E09DD6569D33786313DEC101BEEF0DEC9941B24DDE9B957312B030BA374F4, height 919969, activation 919981
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-19

- Supplier endpoint: https://qpppr-87-81-235-22.run.pinggy-free.link
- Endpoint update tx: DBB05A855AF60EC15B1EDFB3BF82BE2D49EDB13738282F7134B81EEF90383EA3, height 920009, activation 920021
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-19

- Supplier endpoint: https://ejity-2606-54c1-1-eff--50d-72.run.pinggy-free.link
- Endpoint update tx: BCA289A83919D41AB4E1749D18DEDF6D1ABBBE6605C834FAD989841B22F068E7, height 920050, activation 920061
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-19

- Supplier endpoint: https://zygfu-2a04-4e41-0-69a4--2d69-e9a4.run.pinggy-free.link
- Endpoint update tx: E41198458CD127AAB52FF6430C3C13FABBB7EDC27624A8DA8D6E0DBF52027F30, height 920087, activation 920101
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-19

- Supplier endpoint: https://mzrqc-2a04-4e41-8-5e67--e734-5e67.run.pinggy-free.link
- Endpoint update tx: DA951F33F93C7D4B9F32ADC2E34EF979496D97B14839E555AD8033322DDC79DF, height 920108, activation 920121
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-19

- Supplier endpoint: https://qdsec-2a04-4e41-14-4630--307-c630.run.pinggy-free.link
- Endpoint update tx: 81ECF628988CDE2D642935A0B24789F4934E352C435F788A02C7E979CD9AEB37, height 920166, activation 920181
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-19

- Supplier endpoint: https://sbldv-104-29-194-56.run.pinggy-free.link
- Endpoint update tx: 00E709CD49F96D04FDFFCF2F06D3103E81CA4F4988191B0D0AEBA17C345B0311, height 920205, activation 920221
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-19

- Supplier endpoint: https://qaunu-87-81-228-37.run.pinggy-free.link
- Endpoint update tx: 5458BCB5DD42DBD64EA77AB52E05D44048D2635B9ED7C148A30B320A1A6060F9, height 920246, activation 920261
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-19

- Supplier endpoint: https://uokar-2606-54c1-1-6f--292-9d.run.pinggy-free.link
- Endpoint update tx: D1986CBDD2E7EA96252492B631C20741D52591C7D74A65ADC3EFA2E6CD8D8054, height 920284, activation 920301
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-19

- Supplier endpoint: https://gpsbw-104-29-194-34.run.pinggy-free.link
- Endpoint update tx: FF408A6369EA8511DF5EA0B0C8339E9CC8D16ECF4BFC5C2D195E12230456C836, height 920323, activation 920341
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-19

- Supplier endpoint: https://rcyix-2606-54c1-1-15c--28a-28.run.pinggy-free.link
- Endpoint update tx: 720CD0AD1D72F4D5A3E0D7CEA8C566B6FA3F6E95D6DB549490849ABC982FF991, height 920349, activation 920361
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-19

- Supplier endpoint: https://allur-2a04-4e41-14-7c6e--1a8-7c6e.run.pinggy-free.link
- Endpoint update tx: F3ADABE7DC8594DE082FC6C29B00F9B91202707308150F627683C0B191E19FD3, height 920384, activation 920401
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-19

- Supplier endpoint: https://ezohr-87-81-232-116.run.pinggy-free.link
- Endpoint update tx: E86C963D5E0A6D6C57A15F24A6A3699704F153CA59B42503DDD2C45AD6EC77E6, height 920482, activation 920501
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-19

- Supplier endpoint: https://zvqmz-2a04-4e41-8-dfa--2c88-8dfa.run.pinggy-free.link
- Endpoint update tx: 31C9B1FA9A51F34385DAAA23DC8AFC8376F7142CC187C462B0069561AA05CE28, height 920521, activation 920541
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-19

- Supplier endpoint: https://jiiwx-2606-54c1-1-15c--41a-48.run.pinggy-free.link
- Endpoint update tx: E385AA0BBB34EDDBF141B55AE2C14C8A809303D07532FA7F41C8D38227DBABA4, height 920562, activation 920581
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-19

- Supplier endpoint: https://cnjvz-2606-54c1-1-eff--23d-b6.run.pinggy-free.link
- Endpoint update tx: 46742A37D5890AA132F5EF8F9370855F54F46F0CAD0A240EB0A0F3B84BE31A47, height 920620, activation 920621
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-19

- Supplier endpoint: https://axznp-104-29-193-195.run.pinggy-free.link
- Endpoint update tx: 001C93F6FFC7D5D6F1D3C26052477D75ECAE24AE62F43196431BFCAF27D512FA, height 920659, activation 920661
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-19

- Supplier endpoint: https://jzlhv-2a04-4e41-4-19d8--77fc-19d8.run.pinggy-free.link
- Endpoint update tx: 9C365EE26B46CB10E08545B63E4D695B5E5DF2CB40117DE82BA6BB21900D61DF, height 920699, activation 920701
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.


## Endpoint refresh 2026-12-19

- Supplier endpoint: https://jceno-104-29-193-195.run.pinggy-free.link
- Endpoint update tx: F8C96CD8A5D1F27DFAC7559AC7A2926AE7E4F28AFEFADF2521B64E1B63A91EA2, height 920738, activation 920741
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-19

- Supplier endpoint: https://xiomp-104-29-193-196.run.pinggy-free.link
- Endpoint update tx: D33568E6C5A0D3C6B084E291C06533D6CE591F90F215015725328DAA68C337E6, height 920778, activation 920781
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-19

- Supplier endpoint: https://dkjib-87-81-233-23.run.pinggy-free.link
- Endpoint update tx: D051FF75FAE8421D8E3A3966B78797B0DE0CA0C1ED5A8B5B94AE922E7409FB04, height 920817, activation 920821
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-19

- Supplier endpoint: https://gjkbk-2606-54c1-1-6f--18e-1ac.run.pinggy-free.link
- Endpoint update tx: 656C0F5EB71B9FDC2F6269BB29C49AE6242DCA3402AFCD5A2699EE6357F385D9, height 920856, activation 920861
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.


## Endpoint refresh 2026-12-19

- Supplier endpoint: https://vwlln-87-81-232-16.run.pinggy-free.link
- Endpoint update tx: 3D1BAB44FC1BFAF893804CCF4726F1463A1EB8F440A2E9A382190269EF4B3F8D, height 920897, activation 920901
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-20

- Supplier endpoint: https://lcqki-2606-54c1-1-cd8--f-3cc.run.pinggy-free.link
- Endpoint update tx: 2DE533408266E6B786A7C563A46B32E9A2D72ED379A29E8EE1307294089AA17D, height 920936, activation 920941
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-20

- Supplier endpoint: https://mippa-87-81-231-4.run.pinggy-free.link
- Endpoint update tx: A28840794BA5CE63DB8490A4CC2B0EEDA00E71CD888D4CA072D35474D898E595, height 920974, activation 920981
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-20

- Supplier endpoint: https://jjxdq-2606-54c1-1-15c--182-d7.run.pinggy-free.link
- Endpoint update tx: 3337271D150F4EA3ED5785D2961BB379555DFBC113908CECD9CE9341ED629858, height 921014, activation 921021
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-20

- Supplier endpoint: https://fuybi-104-29-193-196.run.pinggy-free.link
- Endpoint update tx: E7B51611D9D2A00093665837FB967707967E16547C342B12B7D8274F59FC2E98, height 921053, activation 921061
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-20

- Supplier endpoint: https://xooyg-104-29-194-33.run.pinggy-free.link
- Endpoint update tx: BFA62C66CBFFC906543E44000FCF61A71A054807EAE45C4BD0F6B31FF564E581, height 921190, activation 921201
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-20

- Supplier endpoint: https://qqxvf-2a04-4e41-14-26f9--54ef-26f9.run.pinggy-free.link
- Endpoint update tx: DEA0C64722B984FB8FF1AD577DBEF93B08D171C00E7ED9C011BDB4FD783900A2, height 921320, activation 921321
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-20

- Supplier endpoint: https://ydnpn-2a04-4e41-4c-425--f31c-425.run.pinggy-free.link
- Endpoint update tx: 10D01D8D8B3E9D3166A5BC8AF8F0286103DECB144B581B0DB8BD660B05A4F6A2, height 921349, activation 921361
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-20

- Supplier endpoint: https://pbkqg-2a04-4e41-8-3d1d--338b-bd1d.run.pinggy-free.link
- Endpoint update tx: FC250115F0EE618BBE760D1D13F855E1B4D3C9684EC21C6E16F779A4022ABC4C, height 921370, activation 921381
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-20

- Supplier endpoint: https://fprfi-2606-54c1-1-516--c-3c8.run.pinggy-free.link
- Endpoint update tx: 23D690427B63CC5D47BF0A445F9DC474F64D90AA9838F341DA96D96BF20C0377, height 921410, activation 921421
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-20

- Supplier endpoint: https://nhhrz-87-81-232-100.run.pinggy-free.link
- Endpoint update tx: BA728B78138886146AFC453A0580FF764901F6BC3C0F1DD9312E52C08254A61E, height 921449, activation 921461
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-20

- Supplier endpoint: https://koexm-2a04-4e41-2c-2ba7--32f6-2ba7.run.pinggy-free.link
- Endpoint update tx: 17A3D1A21D203D0995A4FEC35D81E5E2D0F2FAB62C4BCABE5587D42CD3D6FB79, height 921527, activation 921541
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-20

- Supplier endpoint: https://acrqi-2a04-4e41-c-37bc--26e4-37bc.run.pinggy-free.link
- Endpoint update tx: EC803D7A493D1880569A95B04EE23F5F6ADD511DE9E1C8A81B8E49F1A693A923, height 921567, activation 921581
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-20

- Supplier endpoint: https://dpvxq-2a04-4e41-20-5135--79aa-d135.run.pinggy-free.link
- Endpoint update tx: C734262E783C9BC27FE45AB10014055F291D1EB430CA177AECADC6080563D0DB, height 921606, activation 921621
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-20

- Supplier endpoint: https://avisp-2a04-4e41-8-172d--dc8d-972d.run.pinggy-free.link
- Endpoint update tx: 0219A3C0DD4296FC4446374561D39B90DEC2713308597822476A802496952CA4, height 921647, activation 921661
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-20

- Supplier endpoint: https://meykg-2a04-4e41-c-5f71--c7e-df71.run.pinggy-free.link
- Endpoint update tx: 5F6D0D136FE4CCFB514C0BE8419EEBF67ADB81A76EC4C0E1C424189F480789DA, height 921686, activation 921701
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-20

- Supplier endpoint: https://iooyf-87-81-243-108.run.pinggy-free.link
- Endpoint update tx: 9698FAB5A6787AA209614FDD4B41BF2B1FDECD6787BAE2CF150747E6AADC58A0, height 921744, activation 921761
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-20

- Supplier endpoint: https://jgkow-2a04-4e41-8-1854--a15c-9854.run.pinggy-free.link
- Endpoint update tx: 28B76D31A1FAF8A8D7B1976A96CD84BEFB200EB48E875AF317FC7221B6FD9A15, height 921784, activation 921801
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-20

- Supplier endpoint: https://wezuu-2a04-4e41-4-d72--5312-d72.run.pinggy-free.link
- Endpoint update tx: AFE7F47C069482371E16C9851624D00FA35E518D5109BD7B6B2B96B47C3845EF, height 921882, activation 921901
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-20

- Supplier endpoint: https://razab-2a04-4e41-c-331e--c82f-b31e.run.pinggy-free.link
- Endpoint update tx: D146F9D451B5A55DCC699D8E07DB1D2DF669F1A684FEDDD81DA8F67435F1A2E9, height 922020, activation 922021
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-20

- Supplier endpoint: https://mawqi-2a04-4e41-4-18f5--3771-18f5.run.pinggy-free.link
- Endpoint update tx: 09586CE37AFFFBCC27979C6D664F3F532609A47646438D9546A22EC678D311C1, height 922041, activation 922061
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-20

- Supplier endpoint: https://hknuo-2a04-4e41-8-4d40--8ea9-4d40.run.pinggy-free.link
- Endpoint update tx: 89C3413D2066693E89C24AD89405E02234525866502E57AC45AA3A955F2C5DAF, height 922098, activation 922101
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-20

- Supplier endpoint: https://tsrsw-2a04-4e41-4c-51c3--f1d2-d1c3.run.pinggy-free.link
- Endpoint update tx: 8EBB5F8BB2F89AC8EC267F03D874C5626C78F8CA68FC59F4685A1A0B1CAC4A98, height 922118, activation 922121
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-20

- Supplier endpoint: https://hpdih-2a04-4e41-50-3c28--ce72-3c28.run.pinggy-free.link
- Endpoint update tx: 2A3C3794032010E84D7713DE3971E26580CEA869DFA21AA286A9D966EA77EABE, height 922138, activation 922141
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-20

- Supplier endpoint: https://umshc-2606-54c1-1-cd8--580-6b.run.pinggy-free.link
- Endpoint update tx: ECB282CC6DB4CC0048E2A4F41C173450BD7F07567D56C891BE0721968EA29C59, height 922158, activation 922161
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-20

- Supplier endpoint: https://jeyir-2a04-4e41-20-21a5--a454-21a5.run.pinggy-free.link
- Endpoint update tx: 797B8C10E1A28F409A27F11F3C4CCBA7237864BC9017B3FC6E2F3D2491AB95DC, height 922197, activation 922201
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-20

- Supplier endpoint: https://zyglq-2606-54c1-1-cd8--499-4.run.pinggy-free.link
- Endpoint update tx: 214D1B9DDE3055A88CBFE51A3CE3482A7556DE3B274CA2B406A0AD0AF0F3644A, height 922236, activation 922241
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-20

- Supplier endpoint: https://curun-2606-54c1-1-230--3d5-72.run.pinggy-free.link
- Endpoint update tx: 3F9CFE3C02CADE62C52EDA2893FFF4B5D867FCB6F2E7F7D34BBF4CD3D5AB2F5D, height 922277, activation 922281
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-20

- Supplier endpoint: https://fnddx-2606-54c1-1-6f--4f9-6c.run.pinggy-free.link
- Endpoint update tx: D3F45CE973D08568A36D4779DB6AFE660A2E7006D4340A8E0429D50826A34A66, height 922316, activation 922321
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-20

- Supplier endpoint: https://cqwmj-2a04-4e41-4-4eda--7815-ceda.run.pinggy-free.link
- Endpoint update tx: 8601A5A59E28912309FF219B712B65F15D03FC06E044792B4F300DCD7DA09BAD, height 922355, activation 922361
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-20

- Supplier endpoint: https://crjtn-2a04-4e41-4c-1b4--f77b-81b4.run.pinggy-free.link
- Endpoint update tx: 26494BBD48008848F31EBA01E98E51B3CF158F71EE3B83EBB2A6DDBA6BE4FDEE, height 922414, activation 922421
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-20

- Supplier endpoint: https://zjyaw-2a04-4e41-28-16db--c6e6-96db.run.pinggy-free.link
- Endpoint update tx: 0D9C1F18201DF9BB08E49CEBD004CEA041DB62604F693E87A1DAC8C83AF6E2FB, height 922453, activation 922461
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-20

- Supplier endpoint: https://tragw-2a04-4e41-0-7848--c797-f848.run.pinggy-free.link
- Endpoint update tx: 4C631A0C49224C3C33F4DC8EC5C9D762863DDD84B3DA7E87694691DDD6BFDFD6, height 922494, activation 922501
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-20

- Supplier endpoint: https://gqswh-104-29-192-133.run.pinggy-free.link
- Endpoint update tx: 0AA29E2AECAE5E0D2A72931E0B3DF186DB3500F738E1C9442E6782645FC5B0CA, height 922532, activation 922541
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-20

- Supplier endpoint: https://yhwax-87-81-233-81.run.pinggy-free.link
- Endpoint update tx: 980C42FA476FBFB2455E6BCBC326F67EB8FBEC7E74A2A4C47E392D8419C00E6C, height 922573, activation 922581
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-20

- Supplier endpoint: https://betmm-87-81-232-125.run.pinggy-free.link
- Endpoint update tx: BE26C3E156200689421A71CA41923335D9F07783236458BE0A9AD705E083383B, height 922612, activation 922621
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-20

- Supplier endpoint: https://zmgve-2606-54c1-1-eff--50a-94.run.pinggy-free.link
- Endpoint update tx: EABE016F58862ECF66800EFF23FDD441B2FDFF8B9E69F585269735A6C9DCAD99, height 922654, activation 922661
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-20

- Supplier endpoint: https://ndzjy-2606-54c1-1-daa--1d1-73.run.pinggy-free.link
- Endpoint update tx: 18544D0AA29A2C21D3A106A1E15C47D96C2C9C1124E99B42B8EB48D9DE1727E6, height 922690, activation 922701
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-20

- Supplier endpoint: https://fobmk-2a04-4e41-0-4e64--21cd-ce64.run.pinggy-free.link
- Endpoint update tx: 2EC33E04FCB7D5689A25EFE57F7D2A1974DAE47EDA2E9221222206922FBE993C, height 922729, activation 922741
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-20

- Supplier endpoint: https://oxtng-2a04-4e41-4-74c4--4e9f-f4c4.run.pinggy-free.link
- Endpoint update tx: 6C34B25096E8256F7E8EC11EBB8125C97F85CB70FA8408874D723CFE4FA5B5C9, height 922768, activation 922781
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-20

- Supplier endpoint: https://jerod-2606-54c1-1-15c--b-2d9.run.pinggy-free.link
- Endpoint update tx: A8740593060669F597E5AEDE307ED4954D00CB327300BE0895BE8A8A59CEDD97, height 922808, activation 922821
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-20

- Supplier endpoint: https://ienwd-2606-54c1-1-516--48c-43.run.pinggy-free.link
- Endpoint update tx: 9EFDA770F16F56E44EB92D20AB10BB1D036773778209B491A3C392C0F177D6C7, height 922830, activation 922841
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-20

- Supplier endpoint: https://jggcp-2606-54c1-1-daa--4d0-90.run.pinggy-free.link
- Endpoint update tx: 370DF3BAB41CEF59270A803C7AEB5825B6A8E16BBB261C5073859680315AE942, height 922852, activation 922861
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-20

- Supplier endpoint: https://zrjbm-87-81-231-68.run.pinggy-free.link
- Endpoint update tx: 6FB0376C1C65FA31418436EE64CC77C362FFE41A161D4DAD2B73D6C9DCE8625E, height 922948, activation 922961
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-20

- Supplier endpoint: https://rdxiy-2a04-4e41-50-5f4e--59e1-5f4e.run.pinggy-free.link
- Endpoint update tx: 34A774F2B9B694BDA99C219775778D5B33BAF97B44F9FD43BEF73ABC87EEF54F, height 922987, activation 923001
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-20

- Supplier endpoint: https://yprxh-2a04-4e41-20-1868--ff65-9868.run.pinggy-free.link
- Endpoint update tx: 8EE69F8556554A46D15F88765C3BCE1A8A37085A9D43231D003AFEA2170AEC8A, height 923125, activation 923141
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-20

- Supplier endpoint: https://vsmfv-2a04-4e41-c-47aa--5709-c7aa.run.pinggy-free.link
- Endpoint update tx: BCB9E3E6C0D2A2CC242CAEA2650ABAC9DCA7769EB112CB304E1AB5665748501E, height 923204, activation 923221
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-20

- Supplier endpoint: https://dafjf-2a04-4e41-c-4fb0--df6a-4fb0.run.pinggy-free.link
- Endpoint update tx: 71565F8952BE2703AA50A45E77D293D0F640AA0674F3A7F1CED87AFF329E774E, height 923340, activation 923341
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-20

- Supplier endpoint: https://lpago-2606-54c1-1-516--c-3b0.run.pinggy-free.link
- Endpoint update tx: 022372E2E573F09B26A1BA8C186C28048819204B2CA7BB5E20CE1DD551BB8AE0, height 923439, activation 923441
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-20

- Supplier endpoint: https://lprai-2a04-4e41-8-70a8--9703-70a8.run.pinggy-free.link
- Endpoint update tx: 268723A30C5A1B8947DF8C6E3151E3B3926D559AEB4A99100289C887A54F6D08, height 923479, activation 923481
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-20

- Supplier endpoint: https://jvfzd-2a04-4e41-28-6133--65b2-e133.run.pinggy-free.link
- Endpoint update tx: CD3DC16E3AC99AC63C98362BC6136EE253F8CE725FFB0BE71A0AD2CE7BD3888F, height 923518, activation 923521
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-20

- Supplier endpoint: https://odmim-2a04-4e41-4-7a38--cadb-fa38.run.pinggy-free.link
- Endpoint update tx: C6F94005F995ACE10042B46B3629917384ACE640A231722A00D7D66BB77898C2, height 923598, activation 923601
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-20

- Supplier endpoint: https://yagzz-2a04-4e41-50-26a6--986-a6a6.run.pinggy-free.link
- Endpoint update tx: 62AA1739EDA420F0E3D9337A26C289602FA834F0C74BE75F5281E2F469C7D9E2, height 923638, activation 923641
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-20

- Supplier endpoint: https://hcfnf-2a04-4e41-14-6fbf--982e-6fbf.run.pinggy-free.link
- Endpoint update tx: DA1D6758942283D9EB7B56245D724F24E0C2320164D8BB0870B37E63AE70CF3E, height 923717, activation 923721
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-21

- Supplier endpoint: https://yprmt-2a04-4e41-34-6531--44a2-e531.run.pinggy-free.link
- Endpoint update tx: 94489C8768EBC6C9EE9822624E3F2563810B104E5494D5B849558CC62CC40039, height 923854, activation 923861
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-21

- Supplier endpoint: https://vjcdr-87-81-230-121.run.pinggy-free.link
- Endpoint update tx: 392034106839A7F1F8AE46E0997B7D5380BC3C5A94723839F122DCB267C6E854, height 923914, activation 923921
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-21

- Supplier endpoint: https://xyufi-87-81-230-40.run.pinggy-free.link
- Endpoint update tx: 9E4A1E094BA41B0B84B7EF43033A9309DBCC95442F82D491854654A2E360798A, height 923952, activation 923961
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-21

- Supplier endpoint: https://ptazp-2606-54c1-1-15c--3ee-1b.run.pinggy-free.link
- Endpoint update tx: B898F70E249AE17A30A8E7FA8FBA0602A8248E94A20EBEF0EF9D37839AA79C71, height 924070, activation 924081
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-21

- Supplier endpoint: https://xovkn-2a04-4e41-24-686c--5cda-e86c.run.pinggy-free.link
- Endpoint update tx: 1E76118638B74B1D8307B67B6E0308ACB81C520FDEB39DF282B174A501EC8CC1, height 924110, activation 924121
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-21

- Supplier endpoint: https://ekiis-2606-54c1-1-daa--4d0-8d.run.pinggy-free.link
- Endpoint update tx: DCDF9D4CDE261DA7F8BAB9EB4A57BA46B68AD3C3E7D00EDF67BC577683132522, height 924149, activation 924161
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-21

- Supplier endpoint: https://fycbi-2a04-4e41-24-60a--20bd-860a.run.pinggy-free.link
- Endpoint update tx: 56B8FE50F6EBF6CBAACE67FFB6F2BBDFBF311DFDF49BC8BF0D119C3E001798C1, height 924267, activation 924281
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-21

- Supplier endpoint: https://mngyu-2a04-4e41-14-6d8b--ae08-6d8b.run.pinggy-free.link
- Endpoint update tx: 2CDD8D8CB94152C159D92CFEB256F3F6C202ABDA5F3BA76AADB16B620BEF2C91, height 924307, activation 924321
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-21

- Supplier endpoint: https://dnxxm-104-29-197-140.run.pinggy-free.link
- Endpoint update tx: 15FFD59AD9DE2F7593F5B40BBCACA70ED8E3BAE1CC40A5203BE8C5B9E8A7C651, height 924374, activation 924381
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-21

- Supplier endpoint: https://djjki-2606-54c1-1-cd8--4d2-5.run.pinggy-free.link
- Endpoint update tx: 0818BF4459F07156A3EDEB3DD4578666D3261C6F6CE8FBED48602E63DD4CFEA9, height 924428, activation 924441
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-21

- Supplier endpoint: https://rovlc-87-81-226-28.run.pinggy-free.link
- Endpoint update tx: F68B8564884ED9D01FDE33D70B33ADCCFC98E7BC0660CBE0DF174EB7EEE27F03, height 924485, activation 924501
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-21

- Supplier endpoint: https://ctprv-2606-54c1-1-eff--5de-42.run.pinggy-free.link
- Endpoint update tx: FECACFDE965B7268CCDD306B3A23A0A599FE32E0047E050F1AE47F95CEBDA18D, height 924544, activation 924561
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-21

- Supplier endpoint: https://iuccs-2a04-4e41-4-1673--77b1-9673.run.pinggy-free.link
- Endpoint update tx: C89BF871F3DD08EA6654DA4A833B42170A8AA3638B8786304A4E34F852639489, height 924623, activation 924641
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-21

- Supplier endpoint: https://abhxt-2a04-4e41-28-2b8e--899a-ab8e.run.pinggy-free.link
- Endpoint update tx: FB4B6039890BA886D412E01E57C3BE9CEBD06BEFC93AFEBD3C5DFD0E9CB918C0, height 924760, activation 924761
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-21

- Supplier endpoint: https://pjeay-2a04-4e41-50-2710--909-2710.run.pinggy-free.link
- Endpoint update tx: D77DE8F51D6C670F78F897948FDA1699D738015AF155A36ECDC3725FBC3D0C2D, height 924880, activation 924881
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-21

- Supplier endpoint: https://jssuu-2606-54c1-1-eff--50a-91.run.pinggy-free.link
- Endpoint update tx: DBB54CA9F4F5394A710069E8D36138042017396E71547C310D29E0AA3A249753, height 924918, activation 924921
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-21

- Supplier endpoint: https://vnjtl-2606-54c1-1-6f--4f9-41.run.pinggy-free.link
- Endpoint update tx: C38FCC2B72E3033C4B804957829325C487BEC6DD6017B632BD0EDE14010A4DE5, height 924930, activation 924941
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-21

- Supplier endpoint: https://bzcox-2606-54c1-1-230--171-2c7.run.pinggy-free.link
- Endpoint update tx: 088583B098D8175EA054768C7C851915E79797DD2FB0B9BEF5163F0B6221CCA8, height 924977, activation 924981
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-21

- Supplier endpoint: https://osega-2a04-4e41-0-1044--f191-1044.run.pinggy-free.link
- Endpoint update tx: 18CB1C92740BDD9B36FB606585830614B2FFFEA6E8A6B65C67BEA9B147FFEC99, height 925017, activation 925021
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-21

- Supplier endpoint: https://wzawt-2606-54c1-1-14ed--4c4-5d.run.pinggy-free.link
- Endpoint update tx: DE0B896CC119AC8AB96CFC91E15157573073FD7216AC2603622C9D4DFF2E9E98, height 925036, activation 925041
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-21

- Supplier endpoint: https://mqchw-2a04-4e41-28-41d5--7837-c1d5.run.pinggy-free.link
- Endpoint update tx: 66D64897E2163178A661C03659DF70620CE9694CD97AC519B1460E6255251CCC, height 925076, activation 925081
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-21

- Supplier endpoint: https://vjjno-2a04-4e41-24-1ac7--e2b8-9ac7.run.pinggy-free.link
- Endpoint update tx: 5C912353C74D9C20D3BCD7FD5D0818B8420DA64A89EC56A07F93CFEAE6970AE1, height 925116, activation 925121
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-21

- Supplier endpoint: https://cjjpz-2a04-4e41-50-410c--9fc4-c10c.run.pinggy-free.link
- Endpoint update tx: 9DA1D1E696B6AFC0C514D58FAF22E6E71D66DD4AA7590F3DF1E2F45C2223C028, height 925130, activation 925141
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-21

- Supplier endpoint: https://baozp-2a04-4e41-50-41a9--cb51-c1a9.run.pinggy-free.link
- Endpoint update tx: A7308B92922C45576692AAE1824E8013E71879FE788CB899A2F53005CF1A0796, height 925235, activation 925241
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-21

- Supplier endpoint: https://hrinl-2606-54c1-1-14ed--4d3-43.run.pinggy-free.link
- Endpoint update tx: BCDBCCF2921AA8CBB7FCDA894EA0F87A2C515E018FFDEF309C476E4B5CF1653B, height 925314, activation 925321
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-21

- Supplier endpoint: https://sjvhq-87-81-226-95.run.pinggy-free.link
- Endpoint update tx: 949D8CF081FE399BD4DC7642922320B7C5A3A4F4D3899494A64CA72D090ECCAA, height 925355, activation 925361
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-21

- Supplier endpoint: https://xwebc-104-29-194-190.run.pinggy-free.link
- Endpoint update tx: 0795C0AEA72401D2714B937601DABE5668A57185AF85332A3356208FE0FB5E5F, height 925413, activation 925421
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-21

- Supplier endpoint: https://iqdua-2a04-4e41-c-122e--174-922e.run.pinggy-free.link
- Endpoint update tx: 36618FC4343BE4F441565F7846A908DF7C9FBEA3DCD112EC55C7C28E8AC6D5E4, height 925452, activation 925461
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-21

- Supplier endpoint: https://olpif-2a04-4e41-c-1c17--70b8-9c17.run.pinggy-free.link
- Endpoint update tx: 1E37C2D77AE606D6195DEFCE6CEA5496471AB1179B22D3B1F2688398FFF1C2AC, height 925535, activation 925541
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-21

- Supplier endpoint: https://pbuvy-2a04-4e41-4-3bcc--a69c-bbcc.run.pinggy-free.link
- Endpoint update tx: 0FBC1542DD368E9508FB4546A749985246EBA3D39C16C647B75D4D9BFE3D21C8, height 925589, activation 925601
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-21

- Supplier endpoint: https://iskof-104-29-197-140.run.pinggy-free.link
- Endpoint update tx: 5DE1F231660982BF8895B7DA4B34749D410F6CC3838EAA1226CE6A8EA163969A, height 925629, activation 925641
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-21

- Supplier endpoint: https://oowbq-2a04-4e41-4-2374--4fef-2374.run.pinggy-free.link
- Endpoint update tx: DEBA1125F2FE1A24C4FC7F958FE5F05EE300B02115CFB461A966CD135222E881, height 925688, activation 925701
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-21

- Supplier endpoint: https://olojy-2606-54c1-1-eff--39d-3a.run.pinggy-free.link
- Endpoint update tx: 13B4E986FC931CBD0FD2FE16AA5F8DCE639AA7DDE802F9136AE53DDA56F5AA1D, height 925729, activation 925741
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-21

- Supplier endpoint: https://jdvfk-2606-54c1-1-516--4e8-ac.run.pinggy-free.link
- Endpoint update tx: 975AA0CF2A414B6AB314CC4D22A48032D9E86D2258F05877023946BC25B28704, height 925768, activation 925781
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-21

- Supplier endpoint: https://mejoa-2a04-4e41-4c-37e8--8c38-37e8.run.pinggy-free.link
- Endpoint update tx: F786BE7A7E0720968B5676E92497F235CC0D52E1590081068FD968F324AAFF56, height 925807, activation 925821
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-21

- Supplier endpoint: https://qukdr-2a04-4e41-14-4fa0--7245-cfa0.run.pinggy-free.link
- Endpoint update tx: A7BAA72CAD213D445861B45DF068B1DC2CD800E7F9DD2AA06DF68F8671FE508F, height 925847, activation 925861
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-21

- Supplier endpoint: https://kjiaf-2a04-4e41-8-1f9a--443d-1f9a.run.pinggy-free.link
- Endpoint update tx: F50A4FFABBFA9081DD2D5FCB487F959A5E783E958A5FDFA4D0728C03EDDDA17D, height 925885, activation 925901
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-21

- Supplier endpoint: https://ciquv-104-29-194-191.run.pinggy-free.link
- Endpoint update tx: 3D3005D5338CC0887E197DB1EC9F16C8751B5C1C602B3B463BA40269C9C255DA, height 925945, activation 925961
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-21

- Supplier endpoint: https://kwhpk-2606-54c1-1-230--3d5-37.run.pinggy-free.link
- Endpoint update tx: 9EE7D83CF919EB7ABA3B12535AC39A83BA75C24992D00A6C9023332AEB1F39A8, height 925985, activation 926001
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-21

- Supplier endpoint: https://zcycb-2a04-4e41-50-1bef--9b76-1bef.run.pinggy-free.link
- Endpoint update tx: B7AEFD2E3EA6B1D0C256F71C29350F05B8B5CC6DB32628BF37513CD454D17039, height 926023, activation 926041
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-21

- Supplier endpoint: https://dykst-2a04-4e41-20-124a--13b9-124a.run.pinggy-free.link
- Endpoint update tx: E458BC07EDBF3086A6A7E7304BBBDD03A6095BF74189FB0D089B00523C066F12, height 926053, activation 926061
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-21

- Supplier endpoint: https://krfme-2a04-4e41-28-1773--fc53-1773.run.pinggy-free.link
- Endpoint update tx: 2D9A515BF414B76AFBD116196965890B5FFED3DF3EDD3D20A8AC5890A72EBABC, height 926163, activation 926181
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-21

- Supplier endpoint: https://oteig-2a04-4e41-14-7566--37b3-f566.run.pinggy-free.link
- Endpoint update tx: 2CBAC0893A6857CAEADD1C24EB7772878C1B9F8BD67FF3DE1C91ABC79F0DC120, height 926222, activation 926241
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-21

- Supplier endpoint: https://ikhij-2a04-4e41-14-20c--e97-20c.run.pinggy-free.link
- Endpoint update tx: E93B42D3E8CE28F0FEFBDD6C55A52752F261AB6DF11B0CC2EACED56A23F4E90E, height 926260, activation 926261
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-21

- Supplier endpoint: https://aunly-2606-54c1-1-cd8--3cd-1a.run.pinggy-free.link
- Endpoint update tx: 7758A7D77265DCE5647FB9542EA1C963056FC29E08862A746F9A5D6661696A95, height 926302, activation 926321
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-21

- Supplier endpoint: https://wvlwp-2a04-4e41-24-14fd--9373-14fd.run.pinggy-free.link
- Endpoint update tx: 3EAF214F6E0288D164184DEA58E2F2165B15892AB03370F92E578B14DF9ADBF0, height 926361, activation 926381
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-21

- Supplier endpoint: https://egebi-2a04-4e41-0-4f7b--66bb-4f7b.run.pinggy-free.link
- Endpoint update tx: D0C167E2CE47FD2CA57C4822664B29E5A03CF226B317F86473EB8AA01452B9E7, height 926418, activation 926421
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-21

- Supplier endpoint: https://jmkhn-2a04-4e41-50-901--9821-8901.run.pinggy-free.link
- Endpoint update tx: 746EBA0E37DA903C6BF3A321DB976889F1434675F25EEBF42020711A444F322B, height 926459, activation 926461
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-21

- Supplier endpoint: https://gvmkt-87-81-232-67.run.pinggy-free.link
- Endpoint update tx: 4BF407C03A61D493949359EA609A16BE64C8990A6762EC9DF38245CD061E8E86, height 926497, activation 926501
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-21

- Supplier endpoint: https://jcigj-2a04-4e41-8-948--af48-948.run.pinggy-free.link
- Endpoint update tx: C99BF8AE5C3061C4A585F1326B4F420FE49D08C3124386C4AD6F123757A5B1C9, height 926540, activation 926541
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-21

- Supplier endpoint: https://xfmwz-87-81-235-11.run.pinggy-free.link
- Endpoint update tx: FB461B71C72A099ED49B4EC1E4108109ABD48262397D5D2A5402BCC74158B5F2, height 926596, activation 926601
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-22

- Supplier endpoint: https://mhubo-2a04-4e41-8-162f--a5a6-162f.run.pinggy-free.link
- Endpoint update tx: 99BCCCFF25975E6E21B143FD3E3FD6D2D6EFADDE0AFFA5E2AF65E1D52BE45D52, height 926634, activation 926641
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-22

- Supplier endpoint: https://gbbfw-2606-54c1-1-eff--5de-5d.run.pinggy-free.link
- Endpoint update tx: 8CE12B17391767AC40C71FA6CDBCC7C4597716D03EA9E986352631AD4E904D32, height 926694, activation 926701
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-22

- Supplier endpoint: https://tfnjl-2606-54c1-1-516--57f-aa.run.pinggy-free.link
- Endpoint update tx: 893136171FF1077C7AC2F637DBCEA5745704945B0A8EE8D69BB5918472B75A77, height 926832, activation 926841
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-22

- Supplier endpoint: https://okgct-2a04-4e41-4-5002--8e6-d002.run.pinggy-free.link
- Endpoint update tx: CFBD440677AE92C14BCF53EC7C7C917E8D66579C1471A015D243EDD4939D9222, height 926872, activation 926881
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-22

- Supplier endpoint: https://ayxnc-104-29-194-56.run.pinggy-free.link
- Endpoint update tx: C52C138ED82CE070B83B6B6DC88AD1AE454D55ACEDB687B44F47E771CB34387A, height 926912, activation 926921
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-22

- Supplier endpoint: https://nfdoy-2a04-4e41-c-7057--5d05-7057.run.pinggy-free.link
- Endpoint update tx: ED8BAA44476D1BE8DF3AD328B0CBC68EDC498A80AC59FBFCF061140DA349B2F4, height 926971, activation 926981
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-22

- Supplier endpoint: https://gkods-2a04-4e41-0-1884--6484-1884.run.pinggy-free.link
- Endpoint update tx: F87106EFE5783C12D4CB4F7B4C9C42CE766F7C8FF961AF43F55664089EA640DF, height 927012, activation 927021
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-22

- Supplier endpoint: https://kfsjs-2a04-4e41-14-39f--6cfb-39f.run.pinggy-free.link
- Endpoint update tx: 00E27519D13B8F938BE331AEB0B468ABB08D3F1CFC4294BE77441311BDA5AB74, height 927049, activation 927061
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-22

- Supplier endpoint: https://mallc-2a04-4e41-20-60d5--c721-60d5.run.pinggy-free.link
- Endpoint update tx: 94A885510886C422EBD54A7947CD7C2B7DC99C4A76C3874DC1951918AE9A3D9D, height 927068, activation 927081
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-22

- Supplier endpoint: https://ablpw-2606-54c1-1-230--501-7.run.pinggy-free.link
- Endpoint update tx: BC5ABD4E9448F161C548B5A3EEFEA4434B881F506A1CB07D320690E5AFF9DDD5, height 927109, activation 927121
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-22

- Supplier endpoint: https://tmyft-87-81-226-65.run.pinggy-free.link
- Endpoint update tx: 2AC161AEF95BA47E9E9740544E401942CD4863093CAA6BED5022F891B8EEDA37, height 927149, activation 927161
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-22

- Supplier endpoint: https://nkuxf-2a04-4e41-14-37d4--a3f3-b7d4.run.pinggy-free.link
- Endpoint update tx: A1AC018C4D6483B88528111D5EB5CC69147ABC6BF72495409A3CD18F77EC4A80, height 927246, activation 927261
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-22

- Supplier endpoint: https://ldzdv-2a04-4e41-4-46eb--92d3-c6eb.run.pinggy-free.link
- Endpoint update tx: 0FAFBD3E1FCD7C524599D8518173D0BCB713356BB3F38B457D24B622E90BF52F, height 927304, activation 927321
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-22

- Supplier endpoint: https://bkltg-2606-54c1-1-230--501-8.run.pinggy-free.link
- Endpoint update tx: 5DA5BFF0205F9FAE728C4268F274111801C663E0934C940BBDF417D9AC19A912, height 927344, activation 927361
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-22

- Supplier endpoint: https://bxobw-2a04-4e41-24-2a6a--85d6-aa6a.run.pinggy-free.link
- Endpoint update tx: 5BF40A2EFFAA34EA2CDBDDBB826BAC5B6209AEC64D571662DFD63E1CD57E6991, height 927385, activation 927401
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-22

- Supplier endpoint: https://aioby-2a04-4e41-28-3084--cc24-b084.run.pinggy-free.link
- Endpoint update tx: 75134EC153EC03E180A8EE8639AEA6F71D5FE2F73C5A22BFC2FD3FE1229B2B4C, height 927424, activation 927441
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-22

- Supplier endpoint: https://ifdqg-2a04-4e41-28-564e--15b6-d64e.run.pinggy-free.link
- Endpoint update tx: 43057C556DE64F8F697BA9AEAF20A579FEDCA42275EF73EB80A3489F60FB01B3, height 927449, activation 927461
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-22

- Supplier endpoint: https://wnsws-2a04-4e41-4-1574--662c-9574.run.pinggy-free.link
- Endpoint update tx: 87F590DD33067E00ECDB78378BD2B8DEA15A7D40C4CAD47A42C5ECABF5541D25, height 927506, activation 927521
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-22

- Supplier endpoint: https://zcdjd-2a04-4e41-8-7033--fadb-f033.run.pinggy-free.link
- Endpoint update tx: 02B5D4848BF44163751041CA4231E711A165BBC5D3A761C7CFC4D798852DF238, height 927547, activation 927561
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-22

- Supplier endpoint: https://dduyl-87-81-235-62.run.pinggy-free.link
- Endpoint update tx: 15FBA4E5D6BEABCFD8DE18E7E1DFDA7FB6B8BF12C3EA4D7B5655DA5A644FBB84, height 927685, activation 927701
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-22

- Supplier endpoint: https://objmo-87-81-228-107.run.pinggy-free.link
- Endpoint update tx: 1D32AC356F3F6F5A0FF51EA2FC407B3C31008D7E5315E1CDCA77BA01793458FF, height 927740, activation 927741
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-22

- Supplier endpoint: https://jrxyr-87-81-228-69.run.pinggy-free.link
- Endpoint update tx: A437E22D3FC15A2EFF0F5863C45B0417EA093BB36A82A972D0909D61744FE25A, height 927778, activation 927781
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-22

- Supplier endpoint: https://ufrsv-87-81-226-86.run.pinggy-free.link
- Endpoint update tx: 2477987E82BAD4A063452866A4F92C328E6C30FAA72B98906B65446CFC704768, height 927838, activation 927841
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-22

- Supplier endpoint: https://khewu-2a04-4e41-28-7ef8--24be-7ef8.run.pinggy-free.link
- Endpoint update tx: 5F1E7B5F9B2238057D7299E60083DD62D4C83BC250EED5448BF9282F247A1CF8, height 927848, activation 927861
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-22

- Supplier endpoint: https://jujiw-87-81-226-60.run.pinggy-free.link
- Endpoint update tx: 08632A5595A025DDECF59EAC28D33716A02B861A59AAB2B278A2671F196B7DFC, height 927976, activation 927981
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-22

- Supplier endpoint: https://yzzec-87-81-235-54.run.pinggy-free.link
- Endpoint update tx: BE75A45AFBC70EFF46E86E7F072F57F03B5AC87BFEE924B9EE1B308FEC738F1D, height 928094, activation 928101
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-22

- Supplier endpoint: https://vgpzx-2a04-4e41-c-2a7b--1d73-2a7b.run.pinggy-free.link
- Endpoint update tx: A0285F68FA5E1B41C67343562FBA6FF7FD6F4E949034AFDF32C4EC784CD6DCDD, height 928115, activation 928121
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-22

- Supplier endpoint: https://drqrw-87-81-235-65.run.pinggy-free.link
- Endpoint update tx: DEA14902F16E1D81EFDA7F0F09661F792024927CC11E5408D6696FD582F2648E, height 928213, activation 928221
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-22

- Supplier endpoint: https://tqrep-87-81-244-35.run.pinggy-free.link
- Endpoint update tx: F1C1AF83527D90BEB7EF5F331F5558E7BB759898FDC1CF408ECF12DE8C3BC62A, height 928252, activation 928261
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-22

- Supplier endpoint: https://jzzel-2a04-4e41-8-13f--f80b-813f.run.pinggy-free.link
- Endpoint update tx: 74690FC2563FCC1DDDAB15050C87A8406E8EEFD12F5388D50706A7E3D6244F40, height 928293, activation 928301
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-22

- Supplier endpoint: https://cgobk-2a04-4e41-8-a2--2d06-a2.run.pinggy-free.link
- Endpoint update tx: 607CBD24BE270E9A171F4CCFD2C706BCA47560AFA58953A7FD5FCC837B83C344, height 928428, activation 928441
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-22

- Supplier endpoint: https://gncwi-104-29-194-190.run.pinggy-free.link
- Endpoint update tx: C65DC7FC4FDE6B4F5D4E4CA5765FA003740780CA24755C1BE07B0C003C36C8BC, height 928511, activation 928521
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-22

- Supplier endpoint: https://jcnno-2a04-4e41-24-745a--b12a-745a.run.pinggy-free.link
- Endpoint update tx: F0FF7C16E03F22CFC1D2B59E553175259BA6799A6D40C54E38C03870EE632A5D, height 928627, activation 928641
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-22

- Supplier endpoint: https://dtsfd-2a04-4e41-20-2387--9838-a387.run.pinggy-free.link
- Endpoint update tx: 600D5F52E0E902BAC12A3FF87AD606078095E9F31F0C47B8477928D52F771FCF, height 928649, activation 928661
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-22

- Supplier endpoint: https://hptwn-2606-54c1-1-cd8--4d2-2c.run.pinggy-free.link
- Endpoint update tx: 9C69F916AD7A6572AE3879F142E908949E174E5BEE0D751708E6DE938990E20A, height 928687, activation 928701
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-22

- Supplier endpoint: https://rslsk-2a04-4e41-14-7777--e2cd-f777.run.pinggy-free.link
- Endpoint update tx: BEB188DDCF7000BDC15DE9AD2DEAE7ED45D3F6343F67BF6DE71F9DCD6640F619, height 928747, activation 928761
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-22

- Supplier endpoint: https://pdcwy-2a04-4e41-2c-55ab--28d2-d5ab.run.pinggy-free.link
- Endpoint update tx: 18564A867A3C0070FC86B1747FCD9A367374056DDC6622C6E4139F609C152DE8, height 928825, activation 928841
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-22

- Supplier endpoint: https://twfum-2a04-4e41-14-2ff--93bb-2ff.run.pinggy-free.link
- Endpoint update tx: 372ED9B815110B0FC14AF6A6827241AD8944A8608AEE4D17D32F29EB5FC83A8E, height 928904, activation 928921
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-22

- Supplier endpoint: https://shbvu-2a04-4e41-0-7c34--6236-7c34.run.pinggy-free.link
- Endpoint update tx: 4C98B5C269143E06DC0F15A58F60AA2522E7C16554010370522E0482B9FE9736, height 928982, activation 929001
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-22

- Supplier endpoint: https://geoob-104-29-194-55.run.pinggy-free.link
- Endpoint update tx: C449BBD5C88F6DEAEB3F3C5E5B2F24F763BB2A0FAD9B563F75CB5DC0001BD4FD, height 929100, activation 929101
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-22

- Supplier endpoint: https://yvswq-104-29-193-196.run.pinggy-free.link
- Endpoint update tx: 77D2E9C2F75388F560808F0E26276273153EEFD4FA3945DEF79A46AA0A7503C5, height 929119, activation 929121
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-22

- Supplier endpoint: https://eppzg-2606-54c1-1-9ba--62-10f.run.pinggy-free.link
- Endpoint update tx: 2C364C1FC6CD01851BEA21EF501FE8BDBDD4DCDB9A37A0C4DEED34463A60E201, height 929199, activation 929201
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-22

- Supplier endpoint: https://liabu-2a04-4e41-c-6acb--3c47-6acb.run.pinggy-free.link
- Endpoint update tx: 5A8E49215A727C340F8191DFDCCDEEF5210FC2E80E5A74AC4B3261F0D850279F, height 929297, activation 929301
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-22

- Supplier endpoint: https://webdi-2a04-4e41-8-1d07--a2ff-1d07.run.pinggy-free.link
- Endpoint update tx: 70A6E02FF868EB37C49896F9D41A2FE1095E59039E0519501F3F67E9687F43C9, height 929308, activation 929321
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-22

- Supplier endpoint: https://pobyf-2a04-4e41-0-7e--3332-7e.run.pinggy-free.link
- Endpoint update tx: C1919909734758A8DC553ECC1E5EB33BB5D7A4A273ACB086A4850C2614698CE6, height 929376, activation 929381
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-23

- Supplier endpoint: https://uwsoy-2606-54c1-1-230--171-13c.run.pinggy-free.link
- Endpoint update tx: E1E087867E48C2BB7A04ADCD3DFB6E387684F8B4F6F0894C1C13D0F2CF11E632, height 929515, activation 929521
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-23

- Supplier endpoint: https://dlhfl-87-81-226-40.run.pinggy-free.link
- Endpoint update tx: 497484FF042B8A342F26EF4D66325CA1F714692AD8E05AAA43787B245630133B, height 929553, activation 929561
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-23

- Supplier endpoint: https://aancg-2a04-4e41-34-100a--c997-100a.run.pinggy-free.link
- Endpoint update tx: CD6C18F7F135C8CEEF323B3E837724DCBF08123B72071F13E2C168C05CA203A5, height 929632, activation 929641
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-23

- Supplier endpoint: https://oluqw-2a04-4e41-50-64--e9d-64.run.pinggy-free.link
- Endpoint update tx: 8D8D8B03E359308381DDDB4361BECFB0CF054242D99945438504259577E1F08D, height 929712, activation 929721
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-23

- Supplier endpoint: https://ogndj-2a04-4e41-4-2d39--bed3-ad39.run.pinggy-free.link
- Endpoint update tx: 06F8D40A816DC2D5892245FAE19935D4F96F764B23465CD3B93D43F3F6BB9925, height 929811, activation 929821
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-23

- Supplier endpoint: https://jvibl-2606-54c1-1-daa--4cf-7f.run.pinggy-free.link
- Endpoint update tx: F811BB5DD395FD2C5259FA96B2E6B6559011EFF90CB7DD689DED8C58739C705C, height 929909, activation 929921
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-23

- Supplier endpoint: https://rwiir-2606-54c1-1-230--417-40.run.pinggy-free.link
- Endpoint update tx: AAD7293F0DA85D24918E9B69871B5FDD6CF27BD2AC6DA5BCAF7A62C67EA9189C, height 929949, activation 929961
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-23

- Supplier endpoint: https://axfxi-87-81-233-99.run.pinggy-free.link
- Endpoint update tx: 5F5F0C4CD0A8BF25FB1FDFE20CC0536B7738711871A8210C08B6A2E537307037, height 929992, activation 930001
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-23

- Supplier endpoint: https://bbqdb-87-81-224-90.run.pinggy-free.link
- Endpoint update tx: 540DEE600C708F922F5333F39D389E3BADF7CA07430B7431597364B46F2FAA1D, height 930125, activation 930141
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-23

- Supplier endpoint: https://jmehy-2a04-4e41-0-3774--9aa4-b774.run.pinggy-free.link
- Endpoint update tx: 63C38A18EDC6CAC8B2589F92B62C97A10FBF1D6B3E1CDE37625FAE6B9844FCFB, height 930243, activation 930261
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-23

- Supplier endpoint: https://fpjij-2a04-4e41-0-73bf--64e9-f3bf.run.pinggy-free.link
- Endpoint update tx: DD88B8EE0AF8ED46E5F79885368D54CD4B4794B1A546336321B5FE16D0ED1B8E, height 930285, activation 930301
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-23

- Supplier endpoint: https://trgmt-2a04-4e41-24-7bef--5f36-fbef.run.pinggy-free.link
- Endpoint update tx: B672B5A8FDE97EEDEEA5E919E923D5780B1730E4D4D55DE7E482B5E4F1813395, height 930323, activation 930341
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-23

- Supplier endpoint: https://kbaza-2a04-4e41-50-531c--7a-531c.run.pinggy-free.link
- Endpoint update tx: 090FBFB5D21A4A37CEBA01D0736862EA56B8EA725AE82DD2A2E2AF2CFB8AD4BB, height 930463, activation 930481
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-23

- Supplier endpoint: https://cuhts-2a04-4e41-50-2993--26a7-2993.run.pinggy-free.link
- Endpoint update tx: BD421E9268629662E71E97E4E751B788CE2CB22F2E5BF648EE1D8AAEC0040CA7, height 930520, activation 930521
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-23

- Supplier endpoint: https://mgydh-87-81-228-11.run.pinggy-free.link
- Endpoint update tx: 00610AE3DA5CF76411DAD95004CD2B605CE4ACD3309FB4114287842338CD9ECB, height 930540, activation 930541
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-23

- Supplier endpoint: https://vksbs-2a04-4e41-4c-1f7d--c30-9f7d.run.pinggy-free.link
- Endpoint update tx: 9CF79C21E7290B98BC7666F3B911F5E480F01C330CD2E0E65FCE4FD6A573E4A2, height 930578, activation 930581
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-23

- Supplier endpoint: https://ctgip-2606-54c1-1-daa--4d0-53.run.pinggy-free.link
- Endpoint update tx: 6A91CA86397FBA3949500AB0B659AD3963E00A5F42CA4F78E31821E288A44D5D, height 930599, activation 930601
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-23

- Supplier endpoint: https://uxymc-2606-54c1-1-eff--10-4fa.run.pinggy-free.link
- Endpoint update tx: A95879E01371B7F1A7089AE01BEB542790D6693C6488A98016EBE331FDB2212C, height 930637, activation 930641
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-23

- Supplier endpoint: https://llkvj-2606-54c1-1-14ed--286-29.run.pinggy-free.link
- Endpoint update tx: 4118FF333D629867B4D4B4A70CFCFA7FECAD15603245260F4C362312A6D31EC8, height 930645, activation 930661
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-23

- Supplier endpoint: https://ndoid-87-81-233-71.run.pinggy-free.link
- Endpoint update tx: 9A54541D4C2FB4D3F02714CA083829BF6216BC04DD572E80DD2FD1FDA011D4E6, height 930678, activation 930681
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-23

- Supplier endpoint: https://qmrlk-2606-54c1-1-15c--58e-3e.run.pinggy-free.link
- Endpoint update tx: AF9AD80B3EFD609CA0C5026A543D43B68EBD70284024CC19B8B2E505B31645D8, height 930697, activation 930701
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-23

- Supplier endpoint: https://rzoyo-2a04-4e41-8-38af--d3ec-b8af.run.pinggy-free.link
- Endpoint update tx: 59C9C331E8DA5458B1D7230EBEC504C7391B8F09ED7AB2FEB2584DFEDCE84980, height 930756, activation 930761
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-23

- Supplier endpoint: https://ayjug-2a04-4e41-8-247d--7e4a-247d.run.pinggy-free.link
- Endpoint update tx: E9755CBA0E40D84DEEDF3CE9D564C82BBF4DE9F914FF5EE33852525F2A0DE1F7, height 930815, activation 930821
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-23

- Supplier endpoint: https://nqogz-2a04-4e41-4-6b91--6b3-6b91.run.pinggy-free.link
- Endpoint update tx: 15104F9D65E0A5874AC1E5947A4870862D5C3F623EDCE8B84E397773837DE6E3, height 930827, activation 930841
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.

## Endpoint refresh 2026-12-23

- Supplier endpoint: https://rssjp-2a04-4e41-8-13c0--dc04-93c0.run.pinggy-free.link
- Endpoint update tx: D0ED6C2C3457CC94BABCA2930115364F7BCC30F8669F27A7D69852B0834C19F7, height 930952, activation 930961
- Relay round trip exact through SAGE: identity 200, namespace 201, write 201, read 200 exact, health 200.
