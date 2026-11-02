# HexStrike — 15-day beginner path (AI / agent interview)

**Who this is for:** You are applying for an **AI-centric / agentic** role. You do **not** need to become a pentester. You need to explain HexStrike as an **agent tool-runtime**.

**Rule:** ~60–90 minutes a day. One idea. Then say it out loud.

**Honesty in interviews:** You studied the public repo and can walk the design. You did not author HexStrike. Your original artifact (later) is a **tiny allowlisted clone**.

**Safety:** Never scan random websites. Labs you own only, and only when a day says to run something.

---

## The only picture you need (memorize this)

```
You → Cursor/Claude (the LLM = planner)
        → hexstrike_mcp.py  (MCP: publishes tools, talks JSON-RPC over stdio)
        → HTTP POST JSON
        → hexstrike_server.py  (Flask on localhost:8888 = worker)
        → starts a program (nmap, nuclei, …)
        → text/JSON comes back to the LLM
```

- **LLM** decides *which tool* and *with which args*.
- **MCP file** is the plug: `@mcp.tool()` functions.
- **Flask file** actually runs the command, tracks PIDs, cache, “decision” helpers.

README “12+ AI agents” = **Python classes** (workflows + scores), not 12 ChatGPTs.

---

## Day 1 — Story (today)

Files: [README.md](../README.md) architecture + “How it Works” only. Skip the 150-tool list.

Say out loud:

1. HexStrike lets an LLM call security CLIs through MCP.
2. Two processes: MCP plug + Flask worker on 8888.
3. The 150 tools are **other people’s programs**, wrapped in Python.
4. FastMCP turns Python functions into tools the model can see.
5. The LLM is the agent brain; HexStrike is the hands.
6. I would not expose 8888 to the internet.

Checkpoint: write those 6 lines without looking.

---

## Day 2 — Folder map

Files: `requirements.txt`, `hexstrike-ai-mcp.json`, two `.py` files (names only).

Learn: venv; Flask / requests / FastMCP / psutil; scanners are usually **not** pip packages.

Checkpoint: name every file in the repo and what it does in one sentence.

---

## Day 3 — Flask is a tiny website

Open bottom of `hexstrike_server.py` (`app.run`, port 8888) and `/health`.

Learn: route = URL; GET; localhost; JSON.

Do: venv + install **core** deps (flask, requests, psutil, fastmcp) if full `requirements.txt` is too heavy. Run server. Open `http://localhost:8888/health`.

Interview: *The long-running process is Flask on 8888.*

---

## Day 4 — Health = “can the agent use this machine?”

Read `/health`. Compare `where nmap` (Windows).

Learn: PATH; missing tool ≠ server crash.

Interview: *Health tells the agent which skills are actually installed.*

---

## Day 5 — How the plug phones the worker

Open `HexStrikeClient` in `hexstrike_mcp.py`: `safe_get`, `safe_post`, `execute_command` → `api/command`.

Learn: HTTP POST JSON; timeout; retries; client vs server.

Draw: MCP → POST → Flask.

---

## Day 6 — Tools are subprocesses

Open `EnhancedCommandExecutor` in `hexstrike_server.py`.

Learn: Python starts a program; stdout is the “observation” the agent sees.

Interview: *We don’t reimplement nmap. We exec it and return text.*

---

## Day 7 — Why two processes (agent systems design)

Open `ProcessManager` / `EnhancedProcessManager` and `/api/processes/*`.

Learn: PID; scan can outlive an MCP reconnect; pause/kill.

Interview: *MCP is stdio and chat-tied; Flask owns long jobs.*

---

## Day 8 — MCP config (this is the job skill)

Open `hexstrike-ai-mcp.json`. Map to Cursor/Claude `mcpServers`.

Learn: `command` + `args`; `--server http://localhost:8888`; `timeout: 300`; `alwaysAllow` is dangerous (agent runs tools without asking).

Checkpoint: explain MCP config vs Flask runtime.

---

## Day 9 — One tool end-to-end (the interview gold)

Follow `nmap_scan` in `setup_mcp_server()` (`@mcp.tool()`) into Flask.

Learn: types + docstring = tool schema for the LLM.

Notebook: MCP args | JSON body | command that would run. **Do not scan the internet.**

Interview: *How I add a tool: wrapper + POST + executor + health check.*

---

## Day 10 — Wire Cursor (proof)

Flask up. MCP pointed at this folder. See tools list.

If it fails, that’s still the lesson: Flask down, bad path, timeout.

---

## Day 11 — “Agents” vs the real planner (deflate marketing)

Skim class names: `IntelligentDecisionEngine`, `BugBountyWorkflowManager`, `CTFWorkflowManager`, `CVEIntelligenceManager`, `ParameterOptimizer`.

Two columns: **LLM does** vs **Flask class does**.

Interview: *Decision engine is heuristic scores, not a neural net. Nuclei templates are Nuclei’s.*

---

## Day 12 — Guardrails (AI job interview loves this)

Read `/api/command`, README security notes.

List: isolate VM, don’t expose 8888, allowlist binaries, auth token, cap timeout/output, human-in-the-loop, no `alwaysAllow`.

Interview: *This product is root-equivalent on the host. I would not ship it as-is.*

---

## Day 13 — Cache, errors, huge output

`HexStrikeCache`, telemetry, `IntelligentErrorHandler`, `GracefulDegradation`.

Learn: stale cache; agent context overflow if stdout is huge; timeout vs hang.

---

## Day 14 — Mini clone (what you *built*)

Tiny Flask `/health` + `/run` with allowlist of 2–3 safe commands. One `@mcp.tool` that POSTs. Optional API token.

This is the portfolio piece. HexStrike is the case study.

---

## Day 15 — Spoken mock (AI-centric questions only)

- What is HexStrike in 45 seconds?
- Where is the agent vs the tools?
- Why MCP not a ChatGPT plugin?
- How do you add a tool?
- Is the decision engine AI?
- What fails (PATH, timeout, Flask down, huge stdout)?
- How do you harden tool-use?
- Graft vs HexStrike (if asked): Graft = context/retrieval for coding agents; HexStrike = long-running privileged CLI tools.

---

## Cyber you need (tiny, on the side)

Only names, for when they ask “what do the tools do?”

1. nmap — ports/services
2. subfinder — subdomains
3. gobuster/ffuf — find URLs/files
4. nuclei — known-issue templates
5. trivy — container/image vulns (if they mention cloud)

Do **not** spend days on CTF, exploits, or 150 binaries.

---

## After each day

Reply in this chat: “Day N done” + your checkpoint sentences. We start the next day together.
