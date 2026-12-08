# -*- coding: utf-8 -*-
"""093 期：速查表（quick_items.csv）追加本期新增的 3 条产品内免费额度。

追加（不修改任何既有行）：Qoder×M4 / fal×HappyWan / Devin×SWE-2.1。
⚠️ 读写一律 utf-8-sig + lstrip BOM（090 踩坑）；含千分位逗号的字段由 csv 模块自动加引号。
"""
import csv, io, os

WS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(WS, ".workbuddy", "data", "quick_items.csv")

NEW = [
    ["token", "Qoder 国际版 / 国内版 MiniMax M4 每日限免",
     "2.74T 参数 / 原生多模态 / 1M 上下文｜每日专属额度内 0× 计费（不消耗 Credits），超额 0.16×（8 折）续用；12/8 01:00–12/12 24:00",
     "2026-12-12",
     "12/12 24:00（北京，官方逐字「至 2026 年 12 月 12 日 24:00」）；每日 00:00（UTC+8）重置、不结转",
     "live",
     "仅新注册与个人版付费老用户（国内版含会员卡）；体验版/团队/企业档继续 8 折；自动生效、无需领取；同账号多端共享一份"],
    ["token", "fal 上线阿里 HappyWan（登录送 2 段）",
     "免费 2 段 480p（launch week 起 12/7，仅 fal Agent 内）｜付费计划 12/14 前入：Starter 5 / Standard 15 / Pro 100 / Max 250 段 720p，用至 1/31",
     "2026-12-14",
     "12/14 领额度截止（官方逐字 by December 14，未给时刻）；领到后 1/31 前用完",
     "live",
     "必须登录；只有 480p；首 7 天 5 折是限时价、不是免费；额度不结转"],
    ["token", "Cognition Devin SWE-2.1 限免",
     "Devin Desktop / Devin CLI 自助付费档｜免费至 12/8 23:59 PT（＝北京 12/9 15:59）；此后至 2027/1/30 按 $0.50/$2.50/$0.05 每百万计价",
     "2026-12-09",
     "北京 12/9 15:59（＝太平洋时间 12/8 23:59，官方逐字 through December 8, 2026 (Pacific time)）",
     "live",
     "Ultrafast 与 cloud 会话不参与；SWE-2（11/30 止）、SWE-2 Flash（12/4 18:00 UTC 止）已过期"],
]

rows = list(csv.reader(io.open(P, encoding="utf-8-sig")))
rows[0][0] = rows[0][0].lstrip("\ufeff")
assert rows[0][0] == "分组", rows[0][:2]
before = len(rows)
assert before == 124, before

names = {r[1] for r in rows[1:]}
for r in NEW:
    assert r[1] not in names, ("行名已存在", r[1])
    rows.append(r)

assert len(rows) == before + 3
with io.open(P, "w", encoding="utf-8-sig", newline="") as f:
    csv.writer(f, quoting=csv.QUOTE_MINIMAL).writerows(rows)

back = list(csv.reader(io.open(P, encoding="utf-8-sig")))
assert back[0][0].lstrip("\ufeff") == "分组", repr(back[0][0])
assert len(back) == before + 3, (len(back), before)
assert all(len(r) == 7 for r in back), [len(r) for r in back if len(r) != 7]
print("quick_items OK | %d 行（含表头）| 追加 %d 行" % (len(back), len(NEW)))
