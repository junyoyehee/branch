#!/usr/bin/env python3
"""Minimal client for the VESSL OpenAI-compatible LLM API.

Zero third-party dependencies (uses only the standard library), so it runs
anywhere without `pip install`. Configure via environment variables or flags.

Environment variables:
  LLM_BASE_URL   default: https://llmapi-wsp-i18uriep5viz.betelgeuse.cloud.vessl.ai/v1
  LLM_API_KEY    default: sk-console
  LLM_MODEL      default: gemma4-31b

Examples:
  # send a prompt
  python3 llm_client.py "안녕"

  # pick a model
  python3 llm_client.py -m stagemapa-raw-1300 "요약해줘: ..."

  # list servable models
  python3 llm_client.py --list
"""
import argparse
import json
import os
import sys
import urllib.error
import urllib.request

DEFAULT_BASE_URL = "https://llmapi-wsp-i18uriep5viz.betelgeuse.cloud.vessl.ai/v1"
DEFAULT_API_KEY = "sk-console"
DEFAULT_MODEL = "gemma4-31b"


def _request(base_url, api_key, path, payload=None):
    url = base_url.rstrip("/") + path
    headers = {"Authorization": f"Bearer {api_key}"}
    data = None
    if payload is not None:
        data = json.dumps(payload).encode("utf-8")
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            return json.load(resp)
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", "replace")
        raise SystemExit(f"HTTP {e.code} from {url}\n{body}")
    except urllib.error.URLError as e:
        raise SystemExit(f"Connection failed to {url}: {e.reason}")


def list_models(base_url, api_key):
    data = _request(base_url, api_key, "/models")
    return [m.get("id") for m in data.get("data", [])]


def chat(base_url, api_key, model, prompt, max_tokens):
    payload = {
        "model": model,
        "messages": [{"role": "user", "content": prompt}],
        "max_tokens": max_tokens,
    }
    data = _request(base_url, api_key, "/chat/completions", payload)
    return data["choices"][0]["message"]["content"]


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("prompt", nargs="*", help="prompt text")
    parser.add_argument("-m", "--model", default=os.environ.get("LLM_MODEL", DEFAULT_MODEL))
    parser.add_argument("--max-tokens", type=int, default=512)
    parser.add_argument("--list", action="store_true", help="list servable models and exit")
    parser.add_argument("--base-url", default=os.environ.get("LLM_BASE_URL", DEFAULT_BASE_URL))
    parser.add_argument("--api-key", default=os.environ.get("LLM_API_KEY", DEFAULT_API_KEY))
    args = parser.parse_args()

    if args.list:
        for name in list_models(args.base_url, args.api_key):
            print(name)
        return

    prompt = " ".join(args.prompt).strip()
    if not prompt:
        prompt = sys.stdin.read().strip()
    if not prompt:
        parser.error("no prompt given (pass as arguments, via stdin, or use --list)")

    print(chat(args.base_url, args.api_key, args.model, prompt, args.max_tokens))


if __name__ == "__main__":
    main()
