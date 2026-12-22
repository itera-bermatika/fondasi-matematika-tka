#!/bin/sh
cd "$(dirname "$0")" || exit 1
echo "Buka http://localhost:8765/catalog.html"
python3 -m http.server 8765 --bind 127.0.0.1
