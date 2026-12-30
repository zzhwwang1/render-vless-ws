FROM debian:bookworm-slim

RUN apt-get update && apt-get install -y --no-install-recommends \
      curl unzip ca-certificates python3 \
    && rm -rf /var/lib/apt/lists/*

ARG XRAY_VERSION=v25.9.11
RUN curl -sL -o /tmp/xray.zip \
      "https://github.com/XTLS/Xray-core/releases/download/${XRAY_VERSION}/Xray-linux-64.zip" \
    && unzip -o /tmp/xray.zip xray -d /usr/local/bin/ \
    && chmod +x /usr/local/bin/xray \
    && rm /tmp/xray.zip \
    && /usr/local/bin/xray version

WORKDIR /app
COPY config.template.json entrypoint.py ./

ENV PORT=10000 WS_PATH=/ws

CMD ["python3", "entrypoint.py"]
