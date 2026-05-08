#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/../.." && pwd)"
TRAIN_FILE="${TRAIN_FILE:-$REPO_ROOT/data/detector/HC3.jsonl}"
DATA_NAME="${DATA_NAME:-HC3}"

pushd "$SCRIPT_DIR" >/dev/null
python ml.py train --data_name "$DATA_NAME" --train_file "$TRAIN_FILE"
popd >/dev/null
