#!/usr/bin/env python3
"""Ciphermind MCP client entrypoint (runs hexstrike_mcp)."""
if __name__ == "__main__":
    import runpy
    runpy.run_path("hexstrike_mcp.py", run_name="__main__")
