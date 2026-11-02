# Days 8–12 — Cursor, “agents”, scores, guardrails, cache

## Day 8 — Wire Cursor

Local config: [cursor-mcp.example.json](cursor-mcp.example.json).

Debug order: (1) Flask on 8888 (2) Python path is the venv (3) `hexstrike_mcp.py` path (4) `--server http://127.0.0.1:8888` (5) timeout. MCP may start even if health fails (`main()` warning).

## Day 9 — LLM vs Python classes

| LLM (planner) | Flask class |
| Chooses tools from MCP schemas | `IntelligentDecisionEngine` score tables |
| Reads scan text, picks next step | `BugBountyWorkflowManager` canned workflows |
| | `TechnologyDetector` header/string fingerprints |
| | `ParameterOptimizer` timeout/thread tweaks |
| | `CVEIntelligenceManager` CVE lookup helpers |

Trap: “12 AI agents” are not 12 models. Nuclei’s thousands of templates are Nuclei’s.

## Day 10 — Decision engine + pipeline

`TargetType`: web_application, network_host, api_endpoint, cloud_service, …  
`TechnologyStack`: nginx, wordpress, php, …  
Web app scores: nuclei 0.95, gobuster 0.9, nmap 0.8. Network host: nmap 0.95.

`POST /api/intelligence/analyze-target` → `decision_engine.analyze_target`  
`POST /api/intelligence/select-tools` → `select_optimal_tools(profile, objective)`

**Live:** `{"target":"127.0.0.1","objective":"quick"}` → `target_type: network_host`, tools `nmap-advanced`, `nmap`, `autorecon`. That is table lookup, not a model.

Pipeline: nmap/httpx → gobuster/ffuf → nuclei. WordPress → WPScan. Don’t gobuster if 80/443 are closed.

Heuristics, not deep learning.

## Day 11 — Guardrails

`POST /api/command` runs any string. File create/modify/delete routes. No auth on 8888.

Ship: VM; bind localhost only; allowlist binaries; API token; cap timeout and stdout; HITL; empty `alwaysAllow`; drop generic command in production.

If the agent is compromised, the **host** is.

## Day 12 — Cache and errors

`HexStrikeCache`: MD5(command+params), LRU, TTL 3600s. Stale nuclei is a false sense of security.

`IntelligentErrorHandler`: regex → timeout / permission / network; tool alternatives.

`GracefulDegradation`: fallback chains e.g. nmap → rustscan → masscan.

Huge stdout fills the LLM context — truncate or write a file and return a path.
