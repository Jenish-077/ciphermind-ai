# syntax=docker/dockerfile:1
FROM python:3.11-bookworm

LABEL org.opencontainers.image.title="Ciphermind API"
LABEL org.opencontainers.image.description="Ciphermind MCP security automation worker"

WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends \
    nmap \
    curl \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY hexstrike_server.py hexstrike_mcp.py ciphermind_server.py ciphermind_mcp.py ./
COPY website ./website
COPY assets ./assets

ENV CIPHERMIND_HOST=0.0.0.0
ENV CIPHERMIND_PORT=8888

EXPOSE 8888

HEALTHCHECK --interval=30s --timeout=10s --start-period=40s --retries=3 \
  CMD curl -f http://127.0.0.1:8888/health || exit 1

CMD ["python", "ciphermind_server.py", "--port", "8888"]
