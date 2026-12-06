#!/usr/bin/env bash
# Serves a small open model with Ollama for free plumbing runs (../ple/docs/local-models.md); not for scores.
# Listens on the Docker bridge only: task containers reach it as host.docker.internal, the LAN cannot.
# Usage: scripts/local_model.sh            (first time: ollama pull granite4:micro against the same OLLAMA_HOST)
set -euo pipefail
export OLLAMA_HOST=${OLLAMA_HOST:-172.17.0.1:11434}
export OLLAMA_CONTEXT_LENGTH=${OLLAMA_CONTEXT_LENGTH:-32768}  # per slot; granite4:micro + q4 KV, two slots: 3.5 GB, all on a 6 GB GPU
export OLLAMA_NUM_PARALLEL=${OLLAMA_NUM_PARALLEL:-2}  # two tasks at once: one KV cache each
export OLLAMA_FLASH_ATTENTION=1 OLLAMA_KV_CACHE_TYPE=q4_0 OLLAMA_KEEP_ALIVE=-1
exec ollama serve
