# HexStrike interview bank (AI-centric)

Say this is a **case study** of a public repo. Original work is `mini_hexstrike/`.

## Architecture

**What is it?** MCP tool-runtime: the LLM plans; Flask on 8888 executes CLIs; stdout comes back as observations.

**Why two processes?** MCP is stdio and tied to the chat client. Scans last minutes. Flask keeps PIDs if MCP restarts.

**Where is the agent?** Cursor/Claude. HexStrike “agents” are Python classes.

**Walk nmap_scan.** MCP packs JSON → `POST /api/tools/nmap` → `nmap … target` via subprocess → JSON.

**How do you add a tool?** Install binary, Flask route, matching `@mcp.tool()` POST, health check.

**Why FastMCP?** Function types + docstring become the tool schema.

**Health?** Tells the model which binaries exist (`which` on Linux; on Windows this is broken).

**psutil?** Inspect/kill long jobs.

**timeout 300?** Client wait for slow CLIs; still need server-side timeout.

**alwaysAllow?** Agent fires tools with no click — leave empty.

**Flask vs subprocess in MCP?** Dashboard, cache, many jobs, survive reconnect.

## Traps

- Not 12 LLMs.
- Not 4000 HexStrike templates (Nuclei).
- Decision engine is score dicts + fingerprints, not a neural net.
- You did not publish github.com/0x4m4/hexstrike-ai.

## Product security

`/api/command` is arbitrary execution. Don’t bind 8888 to the internet. Allowlist, auth, cap output, HITL. `shell=True` + unsanitized target is injection.

## Agent loop

Observe stdout → choose next MCP tool. Prefer nmap/httpx before gobuster; nuclei after you have URLs.

## Failures

PATH missing; Flask down; MCP timeout; huge stdout; stale cache; `which` on Windows.

## Graft vs HexStrike

Graft = context/retrieval for coding agents. HexStrike = long-running privileged CLI tools + process control.

## Cyber one-liners

- IP = machine; port = numbered service; DNS = name→IP; HTTP = how websites talk.
- nmap ≠ nuclei. Open ports vs known-issue templates.
- 200/403/404 = page exists / forbidden / missing (fuzzing signal).
