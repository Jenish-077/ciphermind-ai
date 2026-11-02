# Day 3 — Flask worker and `/health`

## What you ran

- venv: `hexstrike-env`
- Core Python: Flask, requests, psutil, FastMCP
- Extra **because this file imports them at the top**: beautifulsoup4, selenium, aiohttp, mitmproxy
- HexStrike assumes Linux paths: `PythonEnvironmentManager` uses `/tmp/hexstrike_envs` (on Windows that is `C:\tmp\hexstrike_envs`). Create that folder or the process dies before `app.run`.
- Console encoding: set `PYTHONUTF8=1` or logs crash on emoji.

Port: `HEXSTRIKE_PORT` or `--port`, default **8888** (`API_PORT` in `hexstrike_server.py`).

`GET /health` (`health_check`, ~line 9023): loops a huge tool list and runs `which <tool>` via `execute_command`. On Windows `which` is not a thing, so almost every tool is `false`. Server still returns `"status": "healthy"`.

`all_essential_tools_available` is true only if nmap, gobuster, dirb, nikto, sqlmap, hydra, john, hashcat are all found.

**Live run on this Windows machine:** `GET http://127.0.0.1:8888/health` → `status: healthy`, `version: 6.0.0`, `all_essential_tools_available: false`, `0 / 127` tools. Flask still works. `API_HOST` defaults to `127.0.0.1` (good bind; still no auth).

## Cyber / agent meaning

**PATH** = folders the OS searches for binaries. Health is how the agent knows which **skills** exist on this host. Missing nmap ≠ dead API.

## Interview (5)

1. Why health for an LLM? So the planner does not call `nmap_scan` when nmap is absent.
2. Why can the server be healthy with zero scanners? Flask is up; tools are optional OS packages.
3. Why is health slow? It shells out per tool name (100+).
4. Why Windows vs Kali? This product is Kali-shaped (`which`, `/tmp`, `/usr/share/wordlists`).
5. What I would ship: `shutil.which` (cross-platform), cache health, don’t block the request on 100 subprocesses.
