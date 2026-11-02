# Mini HexStrike (portfolio)

Tiny clone of the HexStrike **shape**: FastMCP tool → HTTP → subprocess.

Differences from the real repo (say this in interviews):

- Allowlist only (`hello`, `python --version`, optional `nmap --version`)
- `shell=False`, no extra args, 15s timeout, stdout cap
- Optional `X-API-Token`
- Bound to `127.0.0.1:8899` so it does not collide with HexStrike's 8888
- No `/api/command`

## Run locally

```bash
# terminal 1 — worker (must be up before MCP tools work)
hexstrike-env\Scripts\python.exe mini_hexstrike\server.py

# terminal 2 — smoke test
curl http://127.0.0.1:8899/health
curl -X POST http://127.0.0.1:8899/run -H "Content-Type: application/json" -d "{\"tool\":\"hello\"}"
```

## Cursor (custom MCP)

Project file `.cursor/mcp.json` registers **`mini-hexstrike`**, which runs `mini_hexstrike/mcp_server.py`.

MCP tools exposed to the AI:

| Tool | What it does |
|------|----------------|
| `mini_health` | GET `/health` |
| `mini_hello` | allowlisted smoke test |
| `mini_python_version` | `python --version` |
| `mini_nmap_version` | `nmap --version` if installed |

Reload MCP in Cursor after edits. Worker must listen on **8899** (does not conflict with full HexStrike on **8888**).
