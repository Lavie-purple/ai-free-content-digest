# -*- coding: utf-8 -*-
"""096 期总账同步：4.2 的 63 行回写《常驻权益总账》。
  - 改名：OpenRouter（474/13/11 说明）、OpenCode（12 条清单说明）
  - 补入 1 处：TouchWAM 触觉灵巧操作模型全栈开源
  - 条目数 204 → 205
"""
import io
import re

WS = "C:/Users/lavie/WorkBuddy/automation-2026-09-14-00-49-15/"
LED = WS + "常驻权益总账.md"
MD = WS + "AI免费内容与权益速递-第096期-2026-12-11.md"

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
assert len(r42) == 63, len(r42)

led_rows = rows_of(led, "## 一、全量表")
print("总账行数 =", len(led_rows))
assert len(led_rows) in (204, 205), len(led_rows)

# 1) 先把两条会改名的行按「4.2 新名字」定位替换（用旧名字的前缀找）
RENAME = [
    ("openrouter免费档", "OpenRouter 免费档"),
    ("opencode免费模型清单", "OpenCode 免费模型清单"),
]
for prefix, tag in RENAME:
    hits = [k for k, r in enumerate(led_rows) if key(cells(r)[0]).startswith(prefix)]
    assert len(hits) == 1, (tag, len(hits))
    newhits = [r for r in r42 if key(cells(r)[0]).startswith(prefix)]
    assert len(newhits) == 1, (tag, "4.2", len(newhits))
    new_name = cells(newhits[0])[0]
    k = hits[0]
    c = cells(led_rows[k])
    if c[0] != new_name:
        led_rows[k] = "|" + "|".join([new_name, c[1], c[2]]) + "|"
        print("改名：", tag, "→", new_name[:60])

synced = added = 0
missed = []
for r in r42:
    c = cells(r)
    kk = key(c[0])
    hits = [k for k, lr in enumerate(led_rows) if key(cells(lr)[0]) == kk]
    if len(hits) == 0:
        led_rows.append(r)
        added += 1
        print("补入：", c[0][:50])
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
assert added == 1, added
assert len(led_rows) == 205, len(led_rows)

NEWLED = led.replace("\n".join(rows_of(led, "## 一、全量表")), "\n".join(led_rows), 1)
assert NEWLED != led

NEWLED = NEWLED.replace("**最后全量复核**：2026-12-10（第 095 期）",
                        "**最后全量复核**：2026-12-11（第 096 期）")
if "2026-12-11（第 096 期）" not in NEWLED:
    NEWLED = re.sub(r"\*\*最后全量复核\*\*：2026-12-1[01]（第 09[56] 期）",
                    "**最后全量复核**：2026-12-11（第 096 期）", NEWLED)
assert "2026-12-11（第 096 期）" in NEWLED
NEWLED = NEWLED.replace("条目数**：204", "条目数**：205")
assert "条目数**：205" in NEWLED

io.open(LED, "w", encoding="utf-8", newline="\n").write(NEWLED)

back = io.open(LED, encoding="utf-8").read()
rb = rows_of(back, "## 一、全量表")
assert len(rb) == 205, len(rb)
assert "`474/13/11`" in back
assert "2026-12-11（第 096 期）" in back
assert "条目数**：205" in back

led_map = {key(cells(r)[0]): cells(r) for r in rb}
bad = [c[0][:30] for c in (cells(r) for r in r42)
       if key(c[0]) not in led_map or led_map[key(c[0])][2] != c[2]]
assert not bad, bad[:3]
print("OK 总账 = 205 条，4.2 的 63 行逐字一致，字节 =", len(back.encode("utf-8")))
