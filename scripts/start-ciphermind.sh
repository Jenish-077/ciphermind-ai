#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
PY="$ROOT/ciphermind-env/bin/python"
PORT="${CIPHERMIND_PORT:-8888}"

if [[ ! -x "$PY" ]]; then
  echo "Run ./scripts/install-ciphermind.sh first."
  exit 1
fi
cd "$ROOT"
echo "Starting Ciphermind on http://127.0.0.1:${PORT}/"
exec "$PY" "$ROOT/ciphermind_server.py" --port "$PORT"
