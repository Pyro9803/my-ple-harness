#!/usr/bin/env bash
# Starts the local Vertex AI LiteLLM proxy with gemini-2.5-flash-lite enabled,
# reusing ../ple/local.env and ../ple/kit/model_proxy callbacks.
set -euo pipefail
here=$(cd "$(dirname "$0")/.." && pwd)
ple=${PLE_DIR:-$here/../ple}
if [ -f "$ple/local.env" ]; then
  set -a; . "$ple/local.env"; set +a
fi
: "${VERTEXAI_PROJECT:?set VERTEXAI_PROJECT in $ple/local.env}"
: "${MODEL_PROXY_KEY:?set MODEL_PROXY_KEY in $ple/local.env}"
export PYTHONPATH="$ple/kit/model_proxy${PYTHONPATH:+:$PYTHONPATH}"
exec uv run --no-project --python 3.11 --with 'litellm[proxy,google]==1.90.0' litellm \
  --config "$here/scripts/proxy_dev.yaml" \
  --host "${MODEL_PROXY_HOST:-0.0.0.0}" \
  --port "${MODEL_PROXY_PORT:-4000}"
