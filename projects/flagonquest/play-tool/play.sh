#!/bin/bash
# play.sh <name> "action" ["action" ...]
python3 -c '
import json, sys, urllib.request
r = urllib.request.Request("http://localhost:8130/", json.dumps({"name": sys.argv[1], "actions": sys.argv[2:]}).encode())
print(urllib.request.build_opener(urllib.request.ProxyHandler({})).open(r, timeout=110).read().decode())' "$@"
