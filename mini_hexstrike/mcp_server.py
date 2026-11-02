"""Custom portfolio MCP: typed tools → HTTP → allowlisted Flask worker (port 8899)."""
from __future__ import annotations

import argparse
import logging
import sys
from typing import Any

import requests
from mcp.server.fastmcp import FastMCP

logger = logging.getLogger("mini_hexstrike_mcp")
_handler = logging.StreamHandler(sys.stderr)
_handler.setFormatter(logging.Formatter("%(levelname)s %(name)s: %(message)s"))
logger.addHandler(_handler)
logger.setLevel(logging.INFO)

mcp = FastMCP("mini-hexstrike")

WORKER = "http://127.0.0.1:8899"
TOKEN = ""
HTTP_TIMEOUT = 20


def _headers() -> dict[str, str]:
    if TOKEN:
        return {"X-API-Token": TOKEN}
    return {}


def _get(path: str) -> dict[str, Any]:
    try:
        response = requests.get(f"{WORKER}{path}", headers=_headers(), timeout=HTTP_TIMEOUT)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as exc:
        return {"success": False, "error": str(exc)}


def _run_tool(name: str) -> dict[str, Any]:
    try:
        response = requests.post(
            f"{WORKER}/run",
            json={"tool": name},
            headers=_headers(),
            timeout=HTTP_TIMEOUT,
        )
        try:
            body = response.json()
        except Exception:
            body = {"success": False, "error": response.text, "status_code": response.status_code}
        if not response.ok and "error" not in body:
            body["error"] = f"HTTP {response.status_code}"
        return body
    except requests.RequestException as exc:
        return {"success": False, "error": str(exc), "tool": name}


@mcp.tool()
def mini_health() -> dict[str, Any]:
    """Check the mini-hexstrike worker (/health): status, version, allowlisted tools."""
    return _get("/health")


@mcp.tool()
def mini_hello() -> dict[str, Any]:
    """Run allowlisted hello probe (prints mini-hexstrike-ok). Safe smoke test."""
    return _run_tool("hello")


@mcp.tool()
def mini_python_version() -> dict[str, Any]:
    """Run allowlisted python --version on the worker machine."""
    return _run_tool("python_version")


@mcp.tool()
def mini_nmap_version() -> dict[str, Any]:
    """Run allowlisted nmap --version if nmap is on the worker PATH; otherwise worker returns an error."""
    return _run_tool("nmap_version")


def main() -> None:
    global WORKER, TOKEN
    parser = argparse.ArgumentParser(description="Mini HexStrike MCP (portfolio custom server)")
    parser.add_argument("--server", default=WORKER, help="Flask worker base URL")
    parser.add_argument("--token", default="", help="Optional X-API-Token if MINI_HEXSTRIKE_TOKEN is set on worker")
    parser.add_argument("--debug", action="store_true")
    args = parser.parse_args()
    if args.debug:
        logger.setLevel(logging.DEBUG)

    WORKER = args.server.rstrip("/")
    TOKEN = args.token

    logger.info("Connecting to mini-hexstrike worker at %s", WORKER)
    health = _get("/health")
    if health.get("status") != "healthy":
        logger.warning("Worker not healthy or unreachable: %s", health.get("error", health))
        logger.warning("MCP will start; tool calls may fail until you run: python mini_hexstrike/server.py")
    else:
        tools = list((health.get("tools") or {}).keys())
        logger.info("Worker healthy; allowlisted tools: %s", ", ".join(tools) or "(none)")

    logger.info("Starting mini-hexstrike MCP (stdio)")
    mcp.run()


if __name__ == "__main__":
    main()
