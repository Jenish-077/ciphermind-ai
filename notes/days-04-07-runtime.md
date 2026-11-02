# Days 4–7 — MCP client, executor, processes, one typed tool

## Day 4 — `HexStrikeClient` ([hexstrike_mcp.py](../hexstrike_mcp.py))

Defaults: `http://127.0.0.1:8888`, timeout **300s**, **3** connect retries to `/health`.

- `safe_get` / `safe_post` — never throw into the MCP layer; return `{"error", "success": False}`
- `execute_command` → `POST api/command` with `{"command", "use_cache"}` (dangerous)
- `check_health` → `GET health`
- `main()`: still **starts MCP** if Flask is down (tools will fail later)

**Q:** Client vs server; why tools die if Flask is down; why 300s; why swallow HTTP errors into JSON.

## Day 5 — `EnhancedCommandExecutor` (~line 6784)

`subprocess.Popen(..., shell=True)`, threads read stdout/stderr, `wait(timeout)`, register PID with `ProcessManager`.

**Cyber:** You did not rewrite nmap. You asked the OS to run it. **stdout is the agent observation.** `shell=True` + string concat is injection risk if `target` is attacker-controlled.

**Q:** Why not reimplement scanners? Why timeout? Why stream stdout?

## Day 6 — `ProcessManager` (~5576) vs `EnhancedProcessManager` (~5208)

Simple registry: `active_processes[pid]`, terminate/kill, list, dashboard routes `/api/processes/*`.

Enhanced: process pool, `AdvancedCache`, `ResourceMonitor`, auto-scale thresholds.

**Q:** MCP reconnect vs still-running nmap. PID. Why Flask owns jobs.

## Day 7 — Config + `nmap_scan`

[hexstrike-ai-mcp.json](../hexstrike-ai-mcp.json): `command` + `args` including `--server http://IP:8888`, `timeout: 300`, `alwaysAllow: []`.

MCP:

```
nmap_scan(target, scan_type="-sV", ports, additional_args)
→ POST api/tools/nmap
```

Flask `nmap()` (~10327): `command = f"nmap {scan_type} -p {ports} {additional_args} {target}"` then `execute_command_with_recovery` or `execute_command`.

**Cyber:** target = IP or hostname; ports = doors; `-sV` = version/service on the open door.

**Q:** Typed JSON vs `/api/command`. Adding a tool = MCP wrapper + Flask route + health `which`. Schema = types + docstring. `alwaysAllow` = no HITL.
