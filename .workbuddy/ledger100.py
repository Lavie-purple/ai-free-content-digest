# -*- coding: utf-8 -*-
"""100 期总账同步：4.2 的 65 行回写《常驻权益总账》。
  - 补入 1 处：DeepSeek V4.1-Flash-1214 开放权重
  - 条目数 206 → 207
"""
import io
import re

WS = "C:/Users/lavie/WorkBuddy/automation-2026-09-14-00-49-15/"
LED = WS + "常驻权益总账.md"
MD = WS + "AI免费内容与权益速递-第100期-2026-12-15.md"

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
assert len(r42) == 65, len(r42)

led_rows = rows_of(led, "## 一、全量表")
print("总账行数 =", len(led_rows))
assert len(led_rows) in (206, 207), len(led_rows)

synced = added = renamed = 0
missed = []
for r in r42:
    c = cells(r)
    kk = key(c[0])
    hits = [k for k, lr in enumerate(led_rows) if key(cells(lr)[0]) == kk]
    if len(hits) == 0:
        # 099 挂账回写时只换了状态列、没改名 → 前 12 个归一化字符唯一命中即视为同一行
        hits = [k for k, lr in enumerate(led_rows) if key(cells(lr)[0])[:18] == kk[:18]]
        if len(hits) == 1 and cells(led_rows[hits[0]])[0] != c[0]:
            print("改名：", cells(led_rows[hits[0]])[0][:40], "→", c[0][:40])
            renamed += 1
        elif len(hits) == 0:
            led_rows.append("|" + "|".join([c[0], c[1], c[2]]) + "|")
            added += 1
            print("补入：", c[0][:60])
            continue
    if len(hits) > 1:
        missed.append((c[0][:40], len(hits)))
        continue
    k = hits[0]
    old = cells(led_rows[k])
    led_rows[k] = "|" + "|".join([c[0], c[1], c[2]]) + "|"
    if old[2] != c[2]:
        synced += 1

print("同步（状态列有变化）= %d｜改名 = %d｜补入 = %d｜未匹配冲突 = %d" % (synced, renamed, added, len(missed)))
for m in missed:
    print("   MISS", m)
assert not missed, missed
assert added in (0, 1), added
assert len(led_rows) == 207, len(led_rows)

NEWLED = led.replace("\n".join(rows_of(led, "## 一、全量表")), "\n".join(led_rows), 1)
assert NEWLED != led

NEWLED = re.sub(r"\*\*最后全量复核\*\*：2026-12-1[0-5]（第 09[5-9] 期）",
                "**最后全量复核**：2026-12-15（第 100 期）", NEWLED)
assert "2026-12-15（第 100 期）" in NEWLED
NEWLED = NEWLED.replace("条目数**：206", "条目数**：207")
assert "条目数**：207" in NEWLED

old_note = ("> ⚠️ **第 `099` 期已把 `098` 挂账的 `7` 行回写**（`OpenRouter` / `OpenCode` / `AIHOT` / `Antigravity` / "
            "`GPT-6.3 Astra` / `Inkling-2-Mini` / `AutoClaw 小红书`）；本册**其余条目仍按各条自报的核实期**，未逐条重取。")
assert old_note in NEWLED
new_note = ("> ⚠️ **第 `100` 期补入 `1` 行**（`DeepSeek V4.1-Flash-1214` 开放权重），并把 `4.2` 的 `14` 行实质改写逐行回写；"
            "本册**其余条目仍按各条自报的核实期**，未逐条重取。")
NEWLED = NEWLED.replace(old_note, new_note)

io.open(LED, "w", encoding="utf-8", newline="\n").write(NEWLED)

back = io.open(LED, encoding="utf-8").read()
rb = rows_of(back, "## 一、全量表")
assert len(rb) == 207, len(rb)
assert "2026-12-15（第 100 期）" in back
assert "条目数**：207" in back

led_map = {key(cells(r)[0]): cells(r) for r in rb}
bad = [c[0][:30] for c in (cells(r) for r in r42)
       if key(c[0]) not in led_map or led_map[key(c[0])][2] != c[2]]
assert not bad, bad[:3]
print("OK 总账 = 207 条，4.2 的 65 行逐字一致，字节 =", len(back.encode("utf-8")))
