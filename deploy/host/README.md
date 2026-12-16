# Stable public RelayMiner host

Runs the HA RelayMiner standalone binary in a container, backend is the
public HTTPS API. The supplier private key is a host secret only, set as
SUPPLIER_PRIVATE_KEY in the host dashboard, never in this repository.

## Render, free plan, no card

1. Sign in at render.com with GitHub.
2. New, Blueprint, select Jayanng/pocket-agent-memory-store. render.yaml
   defines the free Docker web service.
3. When prompted, paste SUPPLIER_PRIVATE_KEY from the local keys file.
4. Deploy. Public URL is https://pocket-agent-memory-relayminer.onrender.com
   unless Render assigns a suffix, use the URL the dashboard shows.
5. Free services sleep after 15 idle minutes and wake on request.

## Koyeb, free Hobby instance

1. Sign in at koyeb.com with GitHub.
2. Create service from this GitHub repo, Dockerfile path
   deploy/host/Dockerfile, port 18080, free instance, Frankfurt or
   Washington DC.
3. Add secret env SUPPLIER_PRIVATE_KEY. Deploy, use the .koyeb.app URL.

After the URL answers externally, update the supplier
publicly_exposed_url on Beta and verify by on-chain query.
