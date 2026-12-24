"""What some agents used, from their chat logs.

  python3 tools/usage.py <folder or .jsonl> [hours]     only the last so many hours, if you say

"Reread" is the part of the chat sent again on each call, and it's nearly always the biggest number.
"""
import datetime as dt, glob, json, os, sys

if len(sys.argv) < 2: sys.exit(__doc__)
where, since = sys.argv[1], None
if len(sys.argv) > 2: since = dt.datetime.now(dt.timezone.utc) - dt.timedelta(hours=float(sys.argv[2]))
files = [where] if os.path.isfile(where) else sorted(glob.glob(where + '/**/*.jsonl', recursive=True))
total = [0, 0, 0, 0]
print(f"{'chat':34}{'calls':>6}{'new':>10}{'reread':>10}{'written':>9}{'per call':>10}")
for f in files:
    calls = {}
    for line in open(f):
        try: o = json.loads(line)
        except ValueError: continue
        m = o.get('message'); u = m.get('usage') if isinstance(m, dict) else None
        if not u or not o.get('timestamp'): continue
        if since and dt.datetime.fromisoformat(o['timestamp'].replace('Z', '+00:00')) < since: continue
        calls[m.get('id')] = (u.get('input_tokens') or 0) + (u.get('cache_creation_input_tokens') or 0), u.get('cache_read_input_tokens') or 0, u.get('output_tokens') or 0
    if not calls: continue
    n = len(calls); new, again, out = (sum(c[i] for c in calls.values()) for i in range(3))
    total = [a + b for a, b in zip(total, (n, new, again, out))]
    print(f"{os.path.basename(f)[:32]:34}{n:>6}{new/1e6:>9.2f}M{again/1e6:>9.2f}M{out/1e6:>8.2f}M{(new+again)//n//1000:>9}k")
print(f"{'all of them':34}{total[0]:>6}{total[1]/1e6:>9.2f}M{total[2]/1e6:>9.2f}M{total[3]/1e6:>8.2f}M")
