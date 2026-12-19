#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
VENV="$ROOT/ciphermind-env"
PY="$VENV/bin/python"

echo "Ciphermind install -> $ROOT"
if [[ ! -x "$PY" ]]; then
  python3 -m venv "$VENV"
fi
"$PY" -m pip install --upgrade pip
"$PY" -m pip install -r "$ROOT/requirements.txt"
echo "Done. Run: ./scripts/start-ciphermind.sh"
