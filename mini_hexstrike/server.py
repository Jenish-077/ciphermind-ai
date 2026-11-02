"""Allowlisted Flask worker for the portfolio clone (Day 14)."""
from __future__ import annotations

import os
import shutil
import subprocess
import sys
from typing import Any

from flask import Flask, jsonify, request

app = Flask(__name__)

API_TOKEN = os.environ.get("MINI_HEXSTRIKE_TOKEN", "")
ALLOWED = {
    "hello": [sys.executable, "-c", "print('mini-hexstrike-ok')"],
    "python_version": [sys.executable, "--version"],
}

if shutil.which("nmap"):
    ALLOWED["nmap_version"] = ["nmap", "--version"]


def _unauthorized() -> Any:
    if not API_TOKEN:
        return None
    if request.headers.get("X-API-Token") != API_TOKEN:
        return jsonify({"success": False, "error": "unauthorized"}), 401
    return None


@app.get("/health")
def health() -> Any:
    tools = {name: True for name in ALLOWED}
    return jsonify(
        {
            "status": "healthy",
            "version": "0.1.0",
            "tools": tools,
            "auth_required": bool(API_TOKEN),
        }
    )


@app.post("/run")
def run_allowlisted() -> Any:
    denied = _unauthorized()
    if denied:
        return denied
    body = request.get_json(silent=True) or {}
    name = body.get("tool")
    if name not in ALLOWED:
        return jsonify({"success": False, "error": "tool not allowlisted", "allowed": list(ALLOWED)}), 400
    argv = list(ALLOWED[name])
    extra = body.get("args") or []
    if extra:
        return jsonify({"success": False, "error": "extra args not allowed"}), 400
    try:
        completed = subprocess.run(
            argv,
            capture_output=True,
            text=True,
            timeout=15,
            shell=False,
            check=False,
        )
    except FileNotFoundError:
        return jsonify({"success": False, "error": "binary missing from PATH"}), 500
    except subprocess.TimeoutExpired:
        return jsonify({"success": False, "error": "timeout"}), 504
    return jsonify(
        {
            "success": completed.returncode == 0,
            "tool": name,
            "returncode": completed.returncode,
            "stdout": (completed.stdout or "")[:4000],
            "stderr": (completed.stderr or "")[:1000],
        }
    )


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=int(os.environ.get("PORT", "8899")), debug=False)
