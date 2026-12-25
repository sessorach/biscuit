#!/bin/bash
# start.sh <site copy> <games folder> <name> [name...]: (re)starts the tool. Saves carry over. CALLS=60 sets the limit.
[ -f "$2/pid" ] && kill "$(cat "$2/pid")" 2>/dev/null && sleep 2
mkdir -p "$2"; cd "$(dirname "$0")"; : > "$2/server.log"
setsid nohup node server.cjs "$@" >> "$2/server.log" 2>&1 & echo $! > "$2/pid"
for i in $(seq 40); do grep -q ready "$2/server.log" && echo ready && exit; sleep 1; done; cat "$2/server.log"; exit 1
