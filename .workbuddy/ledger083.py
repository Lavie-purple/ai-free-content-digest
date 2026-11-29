# -*- coding: utf-8 -*-
"""083 期总账同步：把 4.2 的 54 行原样回写《常驻权益总账》，并更新页头复核日。

纪律（077/078/080/081/082 沿用）：
  ① 先改总账行名、再按 key() 同步（否则 CSV 多出一条同名两版）；
  ② 4.2 与总账是同源副本，状态列必须逐字一致；
  ③ 条目数仍 196，行数不变；
  ④ 页头「最后全量复核」必须替换成当期日期（漏了 check_views 会红）。
"""
import io
import re

WS = "C:/Users/lavie/WorkBuddy/automation-2026-09-14-00-49-15/"
LED = WS + "常驻权益总账.md"
MD = WS + "AI免费内容与权益速递-第083期-2026-11-29.md"
PTR = " [附录 083](details.html) |"

md = io.open(MD, encoding="utf-8").read().replace("\r\n", "\n")
led = io.open(LED, encoding="utf-8").read().replace("\r\n", "\n")

KEEP = re.compile(r"[^0-9A-Za-z\u4e00-\u9fff]+")


def key(s):
    return KEEP.sub("", s.replace("**", "").replace("`", "")).lower()[:40]


def rows_of(text, start, end=None):
    i = text.index(start)
    j = text.index(end) if end else len(text)
    return [l for l in text[i:j].split("\n")
            if l.startswith("|") and not l.startswith("| 活动 |") and not l.startswith("| --- |")]


def cells(r):
    return [c.strip() for c in r.strip().strip("|").split("|")]


r42 = rows_of(md, "### 4.2 常驻权益本期变更", "### ④ 本期第四章脚注")
assert len(r42) == 54, len(r42)

led_rows = rows_of(led, "## 一、全量表")
print("总账行数 =", len(led_rows))
assert len(led_rows) == 196

idx = {}
for k, r in enumerate(led_rows):
    kk = key(cells(r)[0])
    idx.setdefault(kk, []).append(k)

# 本期唯一改名：Ling 3.2 Flash（4.2 行名带「第 2 期」）
old_name_key = key("🟠 **`inclusionAI` `Ling 3.2 Flash` 退出 `OpenRouter` 免费区（**`:free` 摘除 · 改按 `$0.30 / $0.90` 计费 · 权重仓 `Ling-3.2-air` `MIT`**）**")
new_row = [r for r in r42 if "Ling 3.2 Flash" in cells(r)[0]]
assert len(new_row) == 1
new_name = cells(new_row[0])[0]
if old_name_key in idx:
    k = idx[old_name_key][0]
    nm = cells(led_rows[k])[0]
    if nm != new_name:
        c = cells(led_rows[k])
        led_rows[k] = "|" + "|".join([new_name, c[1], c[2]]) + "|"
        print("改名：Ling 3.2 Flash → 带「第 2 期」")

synced = 0
missed = []
for r in r42:
    c = cells(r)
    kk = key(c[0])
    hits = [k for k, lr in enumerate(led_rows) if key(cells(lr)[0]) == kk]
    if len(hits) != 1:
        missed.append((c[0][:40], len(hits)))
        continue
    k = hits[0]
    old = cells(led_rows[k])
    led_rows[k] = "|" + "|".join([c[0], c[1], c[2]]) + "|"
    if old[2] != c[2]:
        synced += 1

print("同步（状态列有变化）= %d｜未匹配 = %d" % (synced, len(missed)))
for m in missed:
    print("   MISS", m)

assert not missed, missed

NEWLED = led.replace("\n".join(rows_of(led, "## 一、全量表")), "\n".join(led_rows), 1)
assert NEWLED != led

old_head = "**最后全量复核**：2026-11-28（第 082 期）"
new_head = "**最后全量复核**：2026-11-29（第 083 期）"
if old_head in NEWLED:
    NEWLED = NEWLED.replace(old_head, new_head)
assert new_head in NEWLED, "页头日期行未找到"

io.open(LED, "w", encoding="utf-8", newline="\n").write(NEWLED)

back = io.open(LED, encoding="utf-8").read()
rb = rows_of(back, "## 一、全量表")
assert len(rb) == 196, len(rb)
assert "2026-11-29（第 083 期）" in back
assert "`70` 张" in back and "`67` 张" not in back
assert "`475 → 475`" in back
print("OK 总账 = 196 条，字节 =", len(back.encode("utf-8")))
