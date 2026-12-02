# -*- coding: utf-8 -*-
"""086 期总账同步：4.2 的 60 行回写《常驻权益总账》（含 4 条补入、2 处改名），页头复核日改 12-02。

纪律（077/080/083/084/085 沿用）：
  ① 先改总账行名、再按 key() 同步（否则 CSV 多出同名两版）；
  ② 4.2 与总账是同源副本，状态列逐字一致；
  ③ 条目数 198 → 202（补入 Ergo / CellGemma / DR Tulu 2 / Debian 门户）；
  ④ 页头「最后全量复核」必须替换成当期日期（漏了 check_views 必红）。
"""
import io
import re

WS = "C:/Users/lavie/WorkBuddy/automation-2026-09-14-00-49-15/"
LED = WS + "常驻权益总账.md"
MD = WS + "AI免费内容与权益速递-第086期-2026-12-02.md"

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
assert len(r42) == 60, len(r42)

led_rows = rows_of(led, "## 一、全量表")
print("总账行数 =", len(led_rows))
assert len(led_rows) == 198, len(led_rows)

# ---- 改名（先改名，后同步）
RENAME = [
    ("`inclusionAI` `Ling` 家族", "`inclusionAI` `Ling` 家族"),
    ("OpenRouter 免费档（**官方 API 目录口径", "OpenRouter 免费档（**官方 API 目录口径"),
]
for old_prefix, tag in RENAME:
    hits = [k for k, r in enumerate(led_rows) if old_prefix in cells(r)[0]]
    assert len(hits) == 1, (tag, len(hits), old_prefix)
    newhits = [r for r in r42 if tag in cells(r)[0]]
    assert len(newhits) == 1, (tag, "4.2", len(newhits))
    new_name = cells(newhits[0])[0]
    k = hits[0]
    c = cells(led_rows[k])
    if c[0] != new_name:
        led_rows[k] = "|" + "|".join([new_name, c[1], c[2]]) + "|"
        print("改名：", tag, "→", new_name[:44])

# ---- 同步
synced = 0
added = 0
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
assert added == 4, added
assert len(led_rows) == 202, len(led_rows)

NEWLED = led.replace("\n".join(rows_of(led, "## 一、全量表")), "\n".join(led_rows), 1)
assert NEWLED != led

NEWLED = NEWLED.replace("**最后全量复核**：2026-12-01（第 085 期）　**条目数**：198",
                        "**最后全量复核**：2026-12-02（第 086 期）　**条目数**：202")
assert "2026-12-02（第 086 期）" in NEWLED
assert "条目数**：202" in NEWLED
NEWLED = NEWLED.replace("## 一、全量表（198 条", "## 一、全量表（202 条")
assert "全量表（202 条" in NEWLED
NEWLED = NEWLED.replace("这 198 条里本期真正发生变化的只有 56 条，其余 142 条",
                        "这 202 条里本期真正发生变化的只有 60 条，其余 142 条")
assert "这 202 条里" in NEWLED

io.open(LED, "w", encoding="utf-8", newline="\n").write(NEWLED)

back = io.open(LED, encoding="utf-8").read()
rb = rows_of(back, "## 一、全量表")
assert len(rb) == 202, len(rb)
assert "2026-12-02（第 086 期）" in back
assert "`465/13/10`" in back and "`472/13/10`" not in back
assert "`¥774`" in back and "卡册 `62` 张" in back
assert "Amazon-FMR" not in back
assert "`Ergo`" in back and "`CellGemma`" in back and "`DR Tulu 2`" in back and "Debian 推理门户" in back
assert "`Ling` 家族退出" not in back
print("OK 总账 = 202 条，字节 =", len(back.encode("utf-8")))
