# Day 2 — Folder, libraries, and the cyber HexStrike actually needs

## Repo (what you would have created)

| Item | Why it exists |
| README.md | Pitch + install + MCP client config |
| requirements.txt | Python libs only; 150 CLIs are comments |
| hexstrike-ai-mcp.json | How Cursor/Claude starts the MCP process |
| hexstrike_mcp.py | FastMCP tools → HTTP to Flask |
| hexstrike_server.py | Flask worker, executors, “intelligence” classes |
| LICENSE | MIT |

If you “built” this, you’d keep MCP thin and put execution in a long-running API so scans survive chat reconnects.

## Four pip packages (interview)

- **Flask** — HTTP API on 8888
- **requests** — MCP process calls that API
- **FastMCP** — `@mcp.tool()` → tool schemas for the LLM
- **psutil** — PIDs, CPU/RAM of running scans

Everything else (Selenium, angr, pwntools) is optional/heavy. Scanners are **system binaries**, not pip.

## Evidence you designed for security *domains* (not 150 tools)

`TargetType`: web_application, network_host, api_endpoint, cloud_service, mobile_app, binary_file.

`TechnologyStack`: nginx, php, wordpress, … so later scoring can pick WPScan vs generic nuclei.

MCP `nmap_scan` POSTs to `api/tools/nmap` with target, scan_type, ports — a **typed tool**, not a raw shell string (unlike `/api/command`).
