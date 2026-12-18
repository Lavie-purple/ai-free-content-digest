# -*- coding: utf-8 -*-
"""103 期总账同步：4.2 的 71 行回写《常驻权益总账》。
  - 补入 2 处：Mistral 5 Nano/Flash 开放权重、EmbeddingGemma for Biomedicine 开放权重
  - 同时同步「OpenRouter 免费档 472/16/13 → 473/16/13」的行名（改名不新增）
  - 条目数 211 → 213；并修正正文旧数（「这 211 条 / 69 条」→ 213 / 71、全量表标题 211 → 213）
"""
import io
import re

WS = "C:/Users/lavie/WorkBuddy/automation-2026-09-14-00-49-15/"
LED = WS + "常驻权益总账.md"
MD = WS + "AI免费内容与权益速递-第103期-2026-12-18.md"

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
assert len(r42) == 71, len(r42)

led_rows = rows_of(led, "## 一、全量表")
print("总账行数 =", len(led_rows))
assert len(led_rows) == 211, len(led_rows)

synced = added = renamed = 0
missed = []
for r in r42:
    c = cells(r)
    kk = key(c[0])
    hits = [k for k, lr in enumerate(led_rows) if key(cells(lr)[0]) == kk]
    if len(hits) == 0:
        hits = [k for k, lr in enumerate(led_rows) if key(cells(lr)[0])[:24] == kk[:24]]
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
assert added == 2, added
assert len(led_rows) == 213, len(led_rows)

NEWLED = led.replace("\n".join(rows_of(led, "## 一、全量表")), "\n".join(led_rows), 1)
assert NEWLED != led

NEWLED = re.sub(r"\*\*最后全量复核\*\*：2026-12-1[0-8]（第 10[0-3] 期）",
                "**最后全量复核**：2026-12-18（第 103 期）", NEWLED)
assert "2026-12-18（第 103 期）" in NEWLED
NEWLED = NEWLED.replace("条目数**：211", "条目数**：213")
assert "条目数**：213" in NEWLED

# 修正正文旧数（102 期遗留：头部改了、正文两处没改）
old_body = "这 211 条里本期真正发生变化的只有 69 条，其余 142 条"
new_body = "这 213 条里本期真正发生变化的只有 71 条，其余 142 条"
assert old_body in NEWLED
NEWLED = NEWLED.replace(old_body, new_body)
old_title = "## 一、全量表（211 条 · 按原文顺序）"
new_title = "## 一、全量表（213 条 · 按原文顺序）"
assert old_title in NEWLED
NEWLED = NEWLED.replace(old_title, new_title)

old_note = ("> ⚠️ **第 `102` 期补入 `2` 行**（`Perplexity` `Hydra 1 Flash` 开放权重、`Google` `Gemini Live 1`（GA）与 `Gemini Live Duplex 1` 免费层可用），并把 `4.2` 的改写逐行回写；"
            "本册**其余条目仍按各条自报的核实期**，未逐条重取。")
assert old_note in NEWLED
new_note = ("> ⚠️ **第 `103` 期补入 `2` 行**（`Mistral 5 Nano` / `Flash` 开放权重、`EmbeddingGemma for Biomedicine` 开放权重），并把 `4.2` 的改写逐行回写；"
            "本册**其余条目仍按各条自报的核实期**，未逐条重取。")
NEWLED = NEWLED.replace(old_note, new_note)

io.open(LED, "w", encoding="utf-8", newline="\n").write(NEWLED)

back = io.open(LED, encoding="utf-8").read()
rb = rows_of(back, "## 一、全量表")
assert len(rb) == 213, len(rb)
assert "2026-12-18（第 103 期）" in back
assert "条目数**：213" in back
assert "这 213 条里本期真正发生变化的只有 71 条" in back
assert "## 一、全量表（213 条 · 按原文顺序）" in back

led_map = {key(cells(r)[0]): cells(r) for r in rb}
bad = [c[0][:30] for c in (cells(r) for r in r42)
       if key(c[0]) not in led_map or led_map[key(c[0])][2] != c[2]]
assert not bad, bad[:3]
print("OK 总账 = 213 条，4.2 的 71 行逐字一致，字节 =", len(back.encode("utf-8")))
