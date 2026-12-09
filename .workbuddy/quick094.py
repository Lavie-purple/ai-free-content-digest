# -*- coding: utf-8 -*-
"""094 期：速查表更新。
  ① 改 `OpenRouter 免费档`（470/… → 475/…）
  ② 改 `Cognition Devin SWE-2.1 限免`（免费范围改成「付费档无截止 / 试用档已到期」）
  ③ 追加 `Meta Muse Ember 1.1 免费档`（本期唯一新增）
读写一律 utf-8-sig + lstrip BOM（090 踩坑）。
"""
import csv, io, os

WS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(WS, ".workbuddy", "data", "quick_items.csv")

rows = list(csv.reader(io.open(P, encoding="utf-8-sig")))
rows[0][0] = rows[0][0].lstrip("\ufeff")
assert rows[0][0] == "分组", rows[0][:2]
before = len(rows)
assert before == 127, before

# ① OpenRouter
hits = [r for r in rows[1:] if r[1] == "OpenRouter 免费档"]
assert len(hits) == 1
hits[0][2] = ("475 个模型（:free 12 条、零价计量 14、:batch 92、:tee 13）｜470 → 475（+5）｜"
              "零价计量 14 是「一进一出」：muse-ember-1.1:free 进、tinsel-alpha 出；"
              "glm-5.3-flash 零售 $0.042/$0.184（第 5 次调价，输出 +134.7%）")

# ② Devin
hits = [r for r in rows[1:] if r[1] == "Cognition Devin SWE-2.1 限免"]
assert len(hits) == 1
h = hits[0]
h[2] = ("付费档（Pro/Max/Teams）Devin Desktop / Devin CLI 免费且无截止日；试用档仅免费至 12/8 23:59 PT"
        "（＝北京 12/9 15:59），其后至 2027/1/30 按 $0.50/$2.50/$0.05 每百万计价")
h[3] = ""
h[4] = "付费档无截止日（官方逐字 free with no end date）；试用档北京 12/9 15:59 转收费"
h[5] = "live"
h[6] = "Ultrafast 与 cloud 会话不参与；093 曾把试用档条款当成整条活动，本期已更正"

# ③ 追加
NEW = ["api", "Meta Muse Ember 1.1 免费档（OpenRouter / OpenCode）",
       "meta/muse-ember-1.1:free：$0/$0、1,048,576 上下文、text+image+file+audio+video → text｜"
       "OpenCode Zen 同日上 muse-ember-1.1-free；付费基座 meta/muse-ember 仍为 $0.10/$0.50",
       "",
       "目录未给结束日（tinsel-alpha 同日下架，属轮换而非到期）",
       "live",
       "免费的是 1.1 的 :free 变体，不是基座改价；权重是否开放未核"]
assert NEW[1] not in {r[1] for r in rows[1:]}
rows.append(NEW)

assert len(rows) == before + 1
with io.open(P, "w", encoding="utf-8-sig", newline="") as f:
    csv.writer(f, quoting=csv.QUOTE_MINIMAL).writerows(rows)

back = list(csv.reader(io.open(P, encoding="utf-8-sig")))
assert back[0][0].lstrip("\ufeff") == "分组", repr(back[0][0])
assert len(back) == before + 1, (len(back), before)
assert all(len(r) == 7 for r in back), [len(r) for r in back if len(r) != 7]
print("quick_items OK | %d 行（含表头）| 改 2 行、追加 1 行" % len(back))
