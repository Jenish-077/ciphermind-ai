#!/usr/bin/env python3
"""Ciphermind API server entrypoint (runs hexstrike_server)."""
if __name__ == "__main__":
    import runpy
    runpy.run_path("hexstrike_server.py", run_name="__main__")
