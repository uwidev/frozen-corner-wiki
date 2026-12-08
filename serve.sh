#!/bin/sh
# Serve the built site at http://127.0.0.1:8099
cd "$(dirname "$0")" || exit 1
[ -d site ] || python3 build.py
exec python3 -m http.server 8099 -d site
