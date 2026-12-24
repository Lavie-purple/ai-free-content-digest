# -*- coding: utf-8 -*-
import io, re, sys
WS = r"C:/Users/lavie/WorkBuddy/automation-2026-09-14-00-49-15"
issue = sys.argv[1] if len(sys.argv) > 1 else "108"
md = io.open(WS + "/AI免费内容与权益速递-第%s期-2026-12-%s.md" % (issue, "23" if issue == "108" else "24"), encoding="utf-8").read().replace("\r\n", "\n")
lines = md.split("\n")

def cells(l):
    return [c.strip() for c in l.strip().strip("|").split("|")]

keys = sys.argv[2:] if len(sys.argv) > 2 else None
for l in lines:
    if not l.startswith("|"):
        continue
    c = cells(l)
    if len(c) < 3:
        continue
    if keys and not any(k in c[0] for k in keys):
        continue
    ns = len("".join(re.sub(r"\[[^\]]*\]\([^)]*\)", "", c[2]).split()))
    print("### %s | %d" % (c[0][:60], ns))
    print(c[2][:600])
    print()
