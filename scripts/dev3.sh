#!/usr/bin/env bash
# Runs the 3-task dev round and appends its scores and cost to EXPERIMENTS.md.
# Usage: scripts/dev3.sh "<label>"   (needs ../ple with local.env and the model proxy up)
set -euo pipefail
here=$(cd "$(dirname "$0")/.." && pwd)
ple=${PLE_DIR:-$here/../ple}
tasks=${TASKS:-wind-diaphragm-shear,lv-cable-sizing,fire-solve-convergence}
out=$ple/runs/pleh-$(date +%Y%m%d-%H%M%S)
cd "$ple"
set -a; . ./local.env; set +a
extra=()
if grep -q '^model_api:[[:space:]]*openai-compatible/' "$here/submission.yaml"; then
  export MODEL_API_KEY="${MODEL_API_KEY:-$MODEL_PROXY_KEY}"
  extra+=(--model-base-url "${MODEL_PROXY_URL%/}/v1")
fi
uv run python eval/run.py "$here" --tasks "$tasks" --env-file local.env "${extra[@]}" --out "$out" || true
python3 "$here/scripts/summarize.py" "$out" "${1:-$(git -C "$here" rev-parse --short HEAD)}" | tee -a "$here/EXPERIMENTS.md"
