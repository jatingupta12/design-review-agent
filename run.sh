#!/usr/bin/env bash
#
# Start the AI Design Review Agent.
#
# Usage:
#   ./run.sh                                  # uses default diagram
#   ./run.sh --diagram diagrams/foo.mmd       # custom diagram
#   ./run.sh --skip-pi                         # skip the pi.dev rewrite step
#
# Any arguments passed to this script are forwarded to src/main.py.

set -euo pipefail

# Resolve the directory this script lives in so it works from anywhere.
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

VENV_PYTHON="$SCRIPT_DIR/.venv/bin/python"

if [[ ! -x "$VENV_PYTHON" ]]; then
  echo "Error: virtualenv not found at .venv/" >&2
  echo "Create it and install deps first:" >&2
  echo "  python3 -m venv .venv" >&2
  echo "  .venv/bin/pip install -r requirements.txt" >&2
  exit 1
fi

exec "$VENV_PYTHON" -m src.main "$@"
