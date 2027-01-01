#!/bin/bash
set -eu
cd "$(dirname "$0")"
if /usr/bin/python3 -c 'import http.server, webbrowser' 2>/dev/null; then py=/usr/bin/python3; else py=python3; fi
"$py" lab.py
exec "$py" serve.py
