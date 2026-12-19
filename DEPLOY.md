# Ciphermind deployment guide

Complete steps to run Ciphermind locally, in Docker, and with Cursor / Claude MCP.

## Prerequisites

- Python 3.8+ (3.11 recommended)
- Security CLI tools you plan to invoke (nmap, nuclei, etc.) on `PATH`
- An MCP-capable client (Cursor, Claude Desktop, etc.)

## 1. Quick install (Windows)

```powershell
cd C:\path\to\ciphermind-ai
powershell -ExecutionPolicy Bypass -File scripts\install-ciphermind.ps1
```

## 2. Quick install (Linux / macOS)

```bash
cd /path/to/ciphermind-ai
chmod +x scripts/*.sh
./scripts/install-ciphermind.sh
```

## 3. Start the API worker

**Windows:**

```powershell
.\scripts\start-ciphermind.ps1
```

**Linux / macOS:**

```bash
./scripts/start-ciphermind.sh
```

**Direct:**

```bash
python ciphermind_server.py --port 8888
```

## 4. Landing page & health

| URL | Purpose |
|-----|---------|
| http://127.0.0.1:8888/ | Marketing / deploy landing page |
| http://127.0.0.1:8888/health | JSON health + tool detection |
| http://127.0.0.1:8888/api/telemetry | Runtime stats |

## 5. MCP client (Cursor)

1. Copy [`ciphermind-ai-mcp.json`](ciphermind-ai-mcp.json) settings into `.cursor/mcp.json` (merge `mcpServers`).
2. Set `command` to your venv Python and `args` to the full path of [`ciphermind_mcp.py`](ciphermind_mcp.py).
3. Reload MCP in Cursor. Server id must be **`ciphermind-ai`**.

Example (Windows):

```json
{
  "mcpServers": {
    "ciphermind-ai": {
      "command": "C:\\path\\ciphermind-env\\Scripts\\python.exe",
      "args": [
        "C:\\path\\ciphermind-ai\\ciphermind_mcp.py",
        "--server",
        "http://127.0.0.1:8888"
      ],
      "timeout": 300
    }
  }
}
```

## 6. Docker

```bash
docker compose up --build
```

Open http://localhost:8888/ for the landing page.

> Note: The image installs core Python deps and `nmap`. Mount a Kali-style host or extend the Dockerfile for full 150+ tool coverage.

## 7. Environment variables

See [`.env.example`](.env.example).

| Variable | Default | Description |
|----------|---------|-------------|
| `CIPHERMIND_HOST` | `127.0.0.1` | Bind address |
| `CIPHERMIND_PORT` | `8888` | HTTP port |
| `CIPHERMIND_AUTO_TOOL_FALLBACK` | `0` | Auto-run mapped fallback tools on failure |
| `CIPHERMIND_MAX_TOOL_OUTPUT_BYTES` | `65536` | Max stdout+stderr in JSON responses |


## 8. File map

| File | Role |
|------|------|
| `ciphermind_server.py` | Flask API server |
| `ciphermind_mcp.py` | FastMCP client |
| `ciphermind-ai-mcp.json` | MCP configuration template |
| `ciphermind.log` | Runtime log file |

## 9. Production notes

- Bind to `127.0.0.1` unless you trust the network; add auth in front of the API for shared hosts.
- Run MCP and API on the same machine or ensure firewall rules for port 8888.
- Use `use_cache: false` on scans when you need fresh results for retests.

## 10. Troubleshooting

| Symptom | Fix |
|---------|-----|
| MCP tools fail | Confirm `curl http://127.0.0.1:8888/health` |
| Landing page 404 JSON | Ensure `website/index.html` exists in repo |
| Missing CLI tool | Install tool; check `/health` `tools_status` |
| MCP server name | Use `ciphermind-ai` |
