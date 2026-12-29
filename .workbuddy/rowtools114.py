# -*- coding: utf-8 -*-
import io, re
WS = "C:/Users/lavie/WorkBuddy/automation-2026-09-14-00-49-15/"
MD = WS + "AI免费内容与权益速递-第113期-2026-12-28.md"

def load_rows():
    md = io.open(MD, encoding="utf-8").read()
    i = md.index("### 4.1 限时动作"); j = md.index("### 4.2 常驻权益本期变更"); k = md.index("### ④ 本期第四章脚注")
    r41 = [l for l in md[i:j].split("\n") if l.startswith("|") and not l.startswith("| 活动") and not l.startswith("| ---")]
    r42 = [l for l in md[j:k].split("\n") if l.startswith("|") and not l.startswith("| 活动") and not l.startswith("| ---")]
    assert len(r41) == 76 and len(r42) == 80, (len(r41), len(r42))
    return r41, r42

def bump(s):
    store = {}
    def hold_over(m):
        k = "@@O%d@@" % len(store)
        store[k] = "已过 `%d` 天%s" % (int(m.group(1)) + 1, m.group(2))
        return k
    s = re.sub(r"已过 `(\d+)` 天((?: `\d+` 小时(?: `\d+` 分)?)?)", hold_over, s)
    def hold_left(m):
        k = "@@L%d@@" % len(store)
        store[k] = "距今 `%d` 天%s" % (max(int(m.group(1)) - 1, 0), m.group(2))
        return k
    s = re.sub(r"距今 `(\d+)` 天((?: `\d+` 小时(?: `\d+` 分)?)?)", hold_left, s)
    s = re.sub(r"已过 `(\d+)` 天", lambda m: "已过 `%d` 天" % (int(m.group(1)) + 1), s)
    s = re.sub(r"距今 `(\d+)` 天", lambda m: "距今 `%d` 天" % max(int(m.group(1)) - 1, 0), s)
    s = re.sub(r"(第 )`(\d+)` (天|期|次复核)", lambda m: "%s`%d` %s" % (m.group(1), int(m.group(2)) + 1, m.group(3)), s)
    for k, v in store.items():
        s = s.replace(k, v)
    return s
