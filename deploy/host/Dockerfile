FROM debian:bookworm-slim
RUN apt-get update && apt-get install -y --no-install-recommends ca-certificates curl python3 && rm -rf /var/lib/apt/lists/*
ARG RELAYMINER_VERSION=v0.1.6
RUN curl -fsSL -o /tmp/rm.tar.gz "https://github.com/pokt-network/pocket-relay-miner/releases/download/${RELAYMINER_VERSION}/pocket-relay-miner_${RELAYMINER_VERSION}_linux_amd64.tar.gz" \
 && tar -xzf /tmp/rm.tar.gz -C /usr/local/bin pocket-relay-miner \
 && chmod +x /usr/local/bin/pocket-relay-miner && rm /tmp/rm.tar.gz
COPY entrypoint.py /app/entrypoint.py
WORKDIR /app
CMD ["python3", "/app/entrypoint.py"]
