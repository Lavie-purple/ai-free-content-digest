# -*- coding: utf-8 -*-
"""094 期总账同步：4.2 的 61 行回写《常驻权益总账》。
  - 改名 2 处：OpenRouter（470/14/11 → 475/14/12）、OpenCode（11 条 → 12 条）
  - 补入 1 处：Cognition Devin SWE-2.1 付费档长期免费
  - 条目数 202 → 203
"""
import io
import re

WS = "C:/Users/lavie/WorkBuddy/automation-2026-09-14-00-49-15/"
LED = WS + "常驻权益总账.md"
MD = WS + "AI免费内容与权益速递-第094期-2026-12-09.md"

md = io.open(MD, encoding="utf-8").read().replace("\r\n", "\n")
led = io.open(LED, encoding="utf-8").read().replace("\r\n", "\n")

KEEP = re.compile(r"[^0-9A-Za-z\u4e00-\u9fff]+")


def key(s):
    return KEEP.sub("", s.replace("**", "").replace("`", "")).lower()[:40]


def rows_of(text, start, end=None):
    i = text.rindex(start)
    j = text.rindex(end) if end else len(text)
    return [l for l in text[i:j].split("\n")
            if l.startswith("|") and not l.startswith("| 活动 |") and not l.startswith("| --- |")]


def cells(r):
    return [c.strip() for c in r.strip().strip("|").split("|")]


r42 = rows_of(md, "### 4.2 常驻权益本期变更", "### ④ 本期第四章脚注")
assert len(r42) == 61, len(r42)

led_rows = rows_of(led, "## 一、全量表")
print("总账行数 =", len(led_rows))
assert len(led_rows) in (202, 203), len(led_rows)

# ---- 改名：用 4.2 新行名覆盖总账里「同一条」的旧行名 ----
RENAME = [
    ("OpenRouter 免费档（", "OpenRouter 免费档（"),
    ("`OpenCode` 免费模型清单", "`OpenCode` 免费模型清单"),
]
for prefix, tag in RENAME:
    hits = [k for k, r in enumerate(led_rows) if prefix in cells(r)[0].replace("`", "") or prefix in cells(r)[0]]
    assert len(hits) == 1, (tag, len(hits))
    newhits = [r for r in r42 if tag.replace("`", "") in cells(r)[0].replace("`", "") or tag in cells(r)[0]]
    assert len(newhits) == 1, (tag, "4.2", len(newhits))
    new_name = cells(newhits[0])[0]
    k = hits[0]
    c = cells(led_rows[k])
    if c[0] != new_name:
        led_rows[k] = "|" + "|".join([new_name, c[1], c[2]]) + "|"
        print("改名：", tag, "→", new_name[:52])

# ---- 同步 ----
synced = added = 0
missed = []
for r in r42:
    c = cells(r)
    kk = key(c[0])
    hits = [k for k, lr in enumerate(led_rows) if key(cells(lr)[0]) == kk]
    if len(hits) == 0:
        led_rows.append(r)
        added += 1
        print("补入：", c[0][:44])
        continue
    if len(hits) > 1:
        missed.append((c[0][:40], len(hits)))
        continue
    k = hits[0]
    old = cells(led_rows[k])
    led_rows[k] = "|" + "|".join([c[0], c[1], c[2]]) + "|"
    if old[2] != c[2]:
        synced += 1

print("同步（状态列有变化）= %d｜补入 = %d｜未匹配冲突 = %d" % (synced, added, len(missed)))
for m in missed:
    print("   MISS", m)
assert not missed, missed
assert added in (0, 1), added
assert len(led_rows) == 203, len(led_rows)

NEWLED = led.replace("\n".join(rows_of(led, "## 一、全量表")), "\n".join(led_rows), 1)
assert NEWLED != led

NEWLED = NEWLED.replace("**最后全量复核**：2026-12-08（第 093 期）",
                        "**最后全量复核**：2026-12-09（第 094 期）")
if "2026-12-09（第 094 期）" not in NEWLED:
    NEWLED = re.sub(r"\*\*最后全量复核\*\*：2026-12-0[89]（第 09[23] 期）",
                    "**最后全量复核**：2026-12-09（第 094 期）", NEWLED)
assert "2026-12-09（第 094 期）" in NEWLED
assert ("条目数**：202" in NEWLED) or ("条目数**：203" in NEWLED)
NEWLED = NEWLED.replace("条目数**：202", "条目数**：203")
assert "条目数**：203" in NEWLED
assert "条目数**：203" in NEWLED

io.open(LED, "w", encoding="utf-8", newline="\n").write(NEWLED)

back = io.open(LED, encoding="utf-8").read()
rb = rows_of(back, "## 一、全量表")
assert len(rb) == 203, len(rb)
assert "`475/14/12`" in back
assert "`470/14/11`" not in back
assert "2026-12-09（第 094 期）" in back
assert "条目数**：203" in back

led_map = {key(cells(r)[0]): cells(r) for r in rb}
bad = [c[0][:30] for c in (cells(r) for r in r42)
       if key(c[0]) not in led_map or led_map[key(c[0])][2] != c[2]]
assert not bad, bad[:3]
print("OK 总账 = 203 条，4.2 的 61 行逐字一致，字节 =", len(back.encode("utf-8")))
