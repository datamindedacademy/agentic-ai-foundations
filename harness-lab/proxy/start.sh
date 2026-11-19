#!/usr/bin/env bash
# Start the proxy in front of OpenRouter, with the live call viewer on :8082.
# Usage: proxy/start.sh                                 (from anywhere)
#        UPSTREAM=https://api.anthropic.com proxy/start.sh   (e.g. for Claude Code on your own login)
set -euo pipefail
cd "$(dirname "$0")"
exec uv run mitmweb --mode "reverse:${UPSTREAM:-https://openrouter.ai}" -p 8080 \
  --set web_open_browser=false \
  --set store_streamed_bodies=true --set stream_large_bodies=0 --set http2=false \
  -s viewer.py -s sse_clean.py "$@"
