# -*- coding: utf-8 -*-
"""088 期总账同步：4.2 的 60 行回写《常驻权益总账》（无补入、无改名），页头复核日改 12-04。

本期与 087 的差别：
  · 改名 0 行 —— `OpenRouter` 行名 `468/15/12` 与 `Ling` 行名都没动，脚本仍保留“先改名、后同步”的骨架，
    RENAME 里只放一条自校验（新旧名相同），防止有人把改名漏掉；
  · 4.2 里 `Qwen4-Max` 的截止列改成了「见状态列」，同步时整行照抄，总账随之改口径（这是预期内的变化）。

纪律（077/080/083/084/085 沿用）：
  ① 先改总账行名、再按 key() 同步（否则 CSV 多出同名两版）；
  ② 4.2 与总账是同源副本，状态列逐字一致；
  ③ 条目数 202 不变（无补入）；
  ④ 页头「最后全量复核」必须替换成当期日期（漏了 check_views 必红）。
"""
import io
import re

WS = "C:/Users/lavie/WorkBuddy/automation-2026-09-14-00-49-15/"
LED = WS + "常驻权益总账.md"
MD = WS + "AI免费内容与权益速递-第088期-2026-12-04.md"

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
assert len(led_rows) == 202, len(led_rows)

# ---- 改名（本期 0 处；留一条自校验，确认两边行名逐字相同）
# ⚠️ 匹配用「去反引号」的纯中文/英文前缀 —— 总账里 `OpenRouter` 那一行名不带反引号（080 起统一去掉了），
#    带反引号去匹配会 hits=0（本期现场：第一次跑就撞上，assert 报 ('`OpenRouter` 免费档', 0)）。
RENAME = [
    ("OpenRouter 免费档（", "OpenRouter 免费档（"),
    ("inclusionAI Ling 家族", "`inclusionAI` `Ling` 家族"),
]
for prefix, tag in RENAME:
    hits = [k for k, r in enumerate(led_rows) if prefix in cells(r)[0].replace("`", "")]
    assert len(hits) == 1, (tag, len(hits))
    newhits = [r for r in r42 if tag.replace("`", "") in cells(r)[0].replace("`", "")]
    assert len(newhits) == 1, (tag, "4.2", len(newhits))
    new_name = cells(newhits[0])[0]
    k = hits[0]
    c = cells(led_rows[k])
    if c[0] != new_name:
        led_rows[k] = "|" + "|".join([new_name, c[1], c[2]]) + "|"
        print("改名：", tag, "→", new_name[:44])
    else:
        print("行名一致：", tag)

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
assert added == 0, added
assert len(led_rows) == 202, len(led_rows)

NEWLED = led.replace("\n".join(rows_of(led, "## 一、全量表")), "\n".join(led_rows), 1)
assert NEWLED != led

NEWLED = NEWLED.replace("**最后全量复核**：2026-12-03（第 087 期）　**条目数**：202",
                        "**最后全量复核**：2026-12-04（第 088 期）　**条目数**：202")
assert "2026-12-04（第 088 期）" in NEWLED
assert "条目数**：202" in NEWLED
NEWLED = NEWLED.replace("## 一、全量表（202 条", "## 一、全量表（202 条")
assert "全量表（202 条" in NEWLED
NEWLED = NEWLED.replace("这 202 条里本期真正发生变化的只有 60 条，其余 142 条",
                        "这 202 条里本期真正发生变化的只有 60 条，其余 142 条")
assert "这 202 条里" in NEWLED

io.open(LED, "w", encoding="utf-8", newline="\n").write(NEWLED)

back = io.open(LED, encoding="utf-8").read()
rb = rows_of(back, "## 一、全量表")
assert len(rb) == 202, len(rb)
assert "2026-12-04（第 088 期）" in back
assert "2026-12-03（第 087 期）" not in back
assert "`468/15/12`" in back
assert "`¥773`" in back and "卡册 `67` 张" in back
# 4.2 与总账逐行一致（同源副本）
led_map = {key(cells(r)[0]): cells(r) for r in rb}
bad = [c[0][:30] for c in (cells(r) for r in r42)
       if key(c[0]) not in led_map or led_map[key(c[0])][2] != c[2]]
assert not bad, bad[:3]
print("OK 总账 = 202 条，4.2 的 60 行逐字一致，字节 =", len(back.encode("utf-8")))
