# -*- coding: utf-8 -*-
"""091 期行级对账：算「实质改写 / 只推进数字 / 一字未动」，不手写。

方法（088 立）：把两期同一行的状态列做**数字归一化**（`[0-9]+ → #`），
归一化后仍不同 = 实质改写；只有数字不同 = 只推进数字；完全相同 = 一字未动。
另按行名对齐（行名本期只改了 `OpenRouter` 一条）。
"""
import io
import re

WS = "C:/Users/lavie/WorkBuddy/automation-2026-09-14-00-49-15/"
A = WS + "AI免费内容与权益速递-第091期-2026-12-07.md"
B = WS + "AI免费内容与权益速递-第092期-2026-12-08.md"

NUM = re.compile(r"[0-9]+")


def rows_of(text, start, end):
    i = text.rindex(start)
    j = text.rindex(end)
    return [l for l in text[i:j].split("\n")
            if l.startswith("|") and not l.startswith("| 活动 |") and not l.startswith("| --- |")]


def cells(r):
    return [c.strip() for c in r.strip().strip("|").split("|")]


def norm(s):
    return NUM.sub("#", s)


a = io.open(A, encoding="utf-8").read().replace("\r\n", "\n")
b = io.open(B, encoding="utf-8").read().replace("\r\n", "\n")

for tag, s1, s2 in (("4.1", "### 4.1 限时动作", "### 4.2 常驻权益本期变更"),
                    ("4.2", "### 4.2 常驻权益本期变更", "### ④ 本期第四章脚注")):
    ra = rows_of(a, s1, s2)
    rb = rows_of(b, s1, s2)
    assert len(ra) == len(rb), (tag, len(ra), len(rb))
    rewritten = numeric = same = 0
    rewritten_names = []
    for x, y in zip(ra, rb):
        ca, cb = cells(x), cells(y)
        if norm(ca[2]) != norm(cb[2]):
            rewritten += 1
            rewritten_names.append(cb[0][:22])
        elif ca[2] != cb[2]:
            numeric += 1
        elif ca[1] != cb[1]:
            numeric += 1
        else:
            same += 1
    print("%s: 实质改写 %d ｜ 只推进数字 %d ｜ 一字未动 %d ｜ 合计 %d"
          % (tag, rewritten, numeric, same, len(ra)))
    print("    改写行：", "、".join(rewritten_names))
