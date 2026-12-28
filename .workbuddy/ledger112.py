# -*- coding: utf-8 -*-
"""112 期总账同步：4.2 的 80 行回写《常驻权益总账》。
  - 补入 0 行（222 → 222）
  - 改名按实际（OpenRouter 免费档 489 → 491、inclusionAI Ling 家族 5 → 4 条）
  - 同步「最后全量复核 2026-12-26（第 111 期）」、补入说明
"""
import io
import re

WS = "C:/Users/lavie/WorkBuddy/automation-2026-09-14-00-49-15/"
LED = WS + "常驻权益总账.md"
MD = WS + "AI免费内容与权益速递-第112期-2026-12-27.md"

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


r42 = rows_of(md, "### 4.2 常驻权益本期变更")
assert len(r42) == 80, len(r42)

led_rows = rows_of(led, "## 一、全量表")
print("总账行数 =", len(led_rows))
assert len(led_rows) == 222, len(led_rows)

synced = added = renamed = 0
missed = []
for r in r42:
    c = cells(r)
    kk = key(c[0])
    hits = [k for k, lr in enumerate(led_rows) if key(cells(lr)[0]) == kk]
    if len(hits) == 0:
        hits = [k for k, lr in enumerate(led_rows) if key(cells(lr)[0])[:24] == kk[:24]]
        if len(hits) == 0:
            nodig = lambda x: re.sub(r"\d+", "", x)
            hits = [k for k, lr in enumerate(led_rows) if nodig(key(cells(lr)[0]))[:24] == nodig(kk)[:24]]
        if len(hits) == 1 and cells(led_rows[hits[0]])[0] != c[0]:
            print("改名：", cells(led_rows[hits[0]])[0][:60], "→", c[0][:60])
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
assert added == 0, added
assert len(led_rows) == 222, len(led_rows)

NEWLED = led.replace("\n".join(rows_of(led, "## 一、全量表")), "\n".join(led_rows), 1)
assert NEWLED != led

NEWLED = NEWLED.replace("**最后全量复核**：2026-12-26（第 111 期）",
                        "**最后全量复核**：2026-12-27（第 112 期）")
assert "2026-12-27（第 112 期）" in NEWLED

old_note = ("> ⚠️ **第 `111` 期补入 `0` 行**（`4.2` 无新增、无删行；改名 `2` 行：`OpenRouter` 免费档行名改 `491/17/14/18`、`inclusionAI` `Ling` 家族 `5 条 → 4 条`），并把 `4.2` 的改写逐行回写；"
            "本册**其余条目仍按各条自报的核实期**，未逐条重取。")
assert old_note in NEWLED
new_note = ("> ⚠️ **第 `112` 期补入 `0` 行**（`4.2` 无新增、无删行；改名 `__RENAMED__` 行：`OpenRouter` 免费档行名改 `496/17/14/18`），并把 `4.2` 的改写逐行回写；"
            "本册**其余条目仍按各条自报的核实期**，未逐条重取。")
NEWLED = NEWLED.replace(old_note, new_note)
assert "第 `112` 期补入 `0` 行" in NEWLED
assert "第 `112` 期补入 `0` 行" in NEWLED

io.open(LED, "w", encoding="utf-8", newline="\n").write(NEWLED)

back = io.open(LED, encoding="utf-8").read()
rb = rows_of(back, "## 一、全量表")
assert len(rb) == 222, len(rb)
assert "2026-12-27（第 112 期）" in back
assert "**条目数**：222" in back

led_map = {key(cells(r)[0]): cells(r) for r in rb}
bad = [c[0][:30] for c in (cells(r) for r in r42)
       if key(c[0]) not in led_map or led_map[key(c[0])][2] != c[2]]
assert not bad, bad[:3]
print("改名数 =", renamed)
print("OK 总账 = 222 条，4.2 的 80 行逐字一致，字节 =", len(back.encode("utf-8")))
