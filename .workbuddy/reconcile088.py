# -*- coding: utf-8 -*-
"""088 期脚注计数对账：把「改写 N 行」从正文里挪出来，改成实算。

背景：foot088.py 手写的口径是「4.1 改写 11 行 + 4.2 改写 20 行 = 31 行，另 53 行只推进天数」，
      但按 087→088 两期 md 逐行 diff 实算，三桶是 27 / 67 / 34（合计 128 = 4.1 的 68 + 4.2 的 60）。
      差异原因：foot088 的「改写」把「只推进期数/天数」的行也算进去了（如 `腾讯老混元` 64→65 天），
      同时漏掉了只改了文字没进清单的 `智谱 AutoClaw 国内站`。

判据（可复现，写进脚本口径）：
  · 实质改写 = 两列的「数字归一化」后仍有文字差异（归一化：把 [0-9]+ 换成 `#`）
  · 只推进数字 = 两列数字归一化后逐字相同
  · 未动     = 两列逐字相同
"""
import io
import re

WS = "C:/Users/lavie/WorkBuddy/automation-2026-09-14-00-49-15/"
P87 = WS + "AI免费内容与权益速递-第087期-2026-12-03.md"
P88 = WS + "AI免费内容与权益速递-第088期-2026-12-04.md"

KEEP = re.compile(r"[^0-9A-Za-z\u4e00-\u9fff]+")
NUM = re.compile(r"[0-9]+")


def key(s):
    return KEEP.sub("", s.replace("**", "").replace("`", "")).lower()[:40]


def cells(r):
    return [c.strip() for c in r.strip().strip("|").split("|")]


def rows_of(text, start, end):
    i = text.rindex(start)
    j = text.rindex(end)
    return [l for l in text[i:j].split("\n")
            if l.startswith("|") and not l.startswith("| 活动 |") and not l.startswith("| --- |")]


def norm(s):
    return NUM.sub("#", s)


def buckets(a, b):
    sub, num, same = [], [], []
    for k in b:
        if a[k][1] == b[k][1] and a[k][2] == b[k][2]:
            same.append(k)
        elif norm(a[k][1]) == norm(b[k][1]) and norm(a[k][2]) == norm(b[k][2]):
            num.append(k)
        else:
            sub.append(k)
    return sub, num, same


t87 = io.open(P87, encoding="utf-8").read().replace("\r\n", "\n")
t88 = io.open(P88, encoding="utf-8").read().replace("\r\n", "\n")

SEC = {
    "4.1": ("### 4.1 限时动作", "### 4.2 常驻权益本期变更"),
    "4.2": ("### 4.2 常驻权益本期变更", "### ④ 本期第四章脚注"),
}

stat = {}
for name, (a_, b_) in SEC.items():
    a = {key(cells(r)[0]): cells(r) for r in rows_of(t87, a_, b_)}
    b = {key(cells(r)[0]): cells(r) for r in rows_of(t88, a_, b_)}
    assert len(a) == len(b), (name, len(a), len(b))
    sub, num, same = buckets(a, b)
    stat[name] = (len(sub), len(num), len(same), len(b))
    print("%s  实质改写 %d / 只推进数字 %d / 未动 %d  合计 %d"
          % ((name,) + stat[name]))

S41, N41, Z41, T41 = stat["4.1"]
S42, N42, Z42, T42 = stat["4.2"]
S = S41 + S42
N = N41 + N42
Z = Z41 + Z42
T = T41 + T42
assert (T41, T42, T) == (68, 60, 128), (T41, T42, T)
assert S + N + Z == T, (S, N, Z, T)
print("TOTAL 实质改写 %d / 只推进数字 %d / 未动 %d = %d" % (S, N, Z, T))

REPL = []

# ① ② 里那句「4.1 改写 11 行、4.2 改写 20 行」
REPL.append((
    "本期 `4.1` 改写 `11` 行、`4.2` 改写 `20` 行，**但没有一行换了色标**",
    "本期 `4.1` 实质改写 `%d` 行、`4.2` 实质改写 `%d` 行（另有 `%d` 行只推进期数与天数），"
    "**但没有一行换了色标**" % (S41, S42, N),
))

# ③ 抬头
REPL.append((
    "**③ 逐行 diff（本期改写 `31` 行状态列 ＋ 改名 `0` 行 ＋ 补入 `0` 行 ＋ 归档 `0` 行 ＋ 改期 `0` 行；"
    "另 `53` 行只推进天数）**：",
    "**③ 逐行 diff（本期实质改写 `%d` 行状态列 ＋ 改名 `0` 行 ＋ 补入 `0` 行 ＋ 归档 `0` 行 ＋ 改期 `0` 行；"
    "另 `%d` 行只推进数字、`%d` 行一字未动 —— `%d + %d + %d = %d` ＝ `4.1` 的 `%d` ＋ `4.2` 的 `%d`）**："
    " ⚠️ **口径：实质改写 ＝ 两列把数字归一化后仍有文字差异；只推进数字 ＝ 归一化后逐字相同。"
    "下面两段列的是逐条核过的条目，其中含只推进数字的行，不是「改写行数」的明细。**"
    % (S, N, Z, S, N, Z, T, T41, T42),
))

# 4.1 / 4.2 两条 bullet 的抬头
REPL.append((
    "- **`4.1` 改写 `11` 行**：",
    "- **`4.1` 实算：实质改写 `%d` 行 / 只推进数字 `%d` 行 / 未动 `%d` 行**：" % (S41, N41, Z41),
))
REPL.append((
    "- **`4.2` 改写 `20` 行**：",
    "- **`4.2` 实算：实质改写 `%d` 行 / 只推进数字 `%d` 行 / 未动 `%d` 行**：" % (S42, N42, Z42),
))

# 「天数推进 53 行」
REPL.append((
    "- **天数推进 `53` 行，其中 `4` 行带小时**：",
    "- **只推进数字 `%d` 行，其中 `4` 行带小时**（`4.1` `%d` 行 ＋ `4.2` `%d` 行）：" % (N, N41, N42),
))

# 4.2 后的 blockquote
REPL.append((
    "**`4.2` 收录 `60` 条在跟踪的常驻权益，其中本期改写 `19` 条、补入 `0` 条、其余 `41` 条沿用上期读数**",
    "**`4.2` 收录 `60` 条在跟踪的常驻权益，其中本期实质改写 `%d` 条、补入 `0` 条，"
    "其余 `%d` 条沿用上期读数（`%d` 条只推进了天数与期数、`%d` 条一字未动）**"
    % (S42, N42 + Z42, N42, Z42),
))

for old, new in REPL:
    n = t88.count(old)
    assert n == 1, (n, old[:50])
    t88 = t88.replace(old, new)

# 写回后回读校验（053：断言不是充分条件）
io.open(P88, "w", encoding="utf-8", newline="\n").write(t88)
back = io.open(P88, encoding="utf-8").read()

CHECKS = [
    "实质改写 `%d` 行" % S,
    "`%d + %d + %d = %d`" % (S, N, Z, T),
    "实质改写 `%d` 行 / 只推进数字 `%d` 行 / 未动 `%d` 行" % (S41, N41, Z41),
    "实质改写 `%d` 行 / 只推进数字 `%d` 行 / 未动 `%d` 行" % (S42, N42, Z42),
    "只推进数字 `%d` 行" % N,
    "本期实质改写 `%d` 条" % S42,
]
for c in CHECKS:
    assert c in back, c

# 旧数字必须一处不剩
for bad in ("改写 `31` 行", "天数推进 `53` 行", "改写 `11` 行", "改写 `20` 行"):
    assert bad not in back, bad

print("OK 脚注计数已对齐，md 字节 =", len(back.encode("utf-8")))
