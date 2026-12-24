# -*- coding: utf-8 -*-
import io, re, sys
WS = r"C:/Users/lavie/WorkBuddy/automation-2026-09-14-00-49-15"
issue = sys.argv[1]
date = sys.argv[2]
md = io.open(WS + "/AI免费内容与权益速递-第%s期-2026-12-%s.md" % (issue, date), encoding="utf-8").read().replace("\r\n", "\n")
keys = sys.argv[3:]
for l in md.split("\n"):
    if not l.startswith("|"):
        continue
    c = [x.strip() for x in l.strip().strip("|").split("|")]
    if len(c) < 3:
        continue
    if keys and not any(k in c[0] for k in keys):
        continue
    print("### NAME:", c[0][:80])
    print("  DUE:", c[1][:200])
    print("  ST :", c[2][:700])
    print()
