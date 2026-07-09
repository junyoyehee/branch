#!/usr/bin/env bash
# Quick curl example for the VESSL OpenAI-compatible LLM API.
# Usage: ./chat.sh "안녕"   |   MODEL=stagemapa-raw-1300 ./chat.sh "요약해줘"
set -euo pipefail

BASE_URL="${LLM_BASE_URL:-https://llmapi-wsp-i18uriep5viz.betelgeuse.cloud.vessl.ai/v1}"
API_KEY="${LLM_API_KEY:-sk-console}"
MODEL="${MODEL:-gemma4-31b}"
PROMPT="${1:-안녕}"

curl -sS "$BASE_URL/chat/completions" \
  -H "Authorization: Bearer $API_KEY" \
  -H "Content-Type: application/json" \
  -d "$(printf '{"model":"%s","messages":[{"role":"user","content":%s}],"max_tokens":512}' \
        "$MODEL" "$(printf '%s' "$PROMPT" | python3 -c 'import json,sys; print(json.dumps(sys.stdin.read()))')")"
echo
