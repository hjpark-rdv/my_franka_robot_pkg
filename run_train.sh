#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/../.." && pwd)"

export PYTHONPATH="$SCRIPT_DIR/src:${PYTHONPATH:-}"

cd "$REPO_ROOT"
./isaaclab.sh -p "$SCRIPT_DIR/train_my_franka.py" --task My-Franka-Lift-Cube-v0 "$@"
