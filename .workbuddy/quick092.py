# -*- coding: utf-8 -*-
"""092 期：速查表（quick_items.csv）增量同步。只改本期真的变了的行，逐条对原文。

 1. OpenRouter     470（14/11/15/90/9）；:tee 4→9；glm 0.0399/0.0784
 2. OpenCode       111,569（+456）、12 个 id
 3. Antigravity    182,873（与上期同值）/ 1 个模型（第 7 期读数）
 4. MiniMax 4K     第 20 天，页 313,054
 5. AutoClaw M11W4 已过 9 天；M11W5 第 17 期；本周第 2 天无 M11W6
 6. Hy4 flash 权重 28,788（+899）/ 648（+4）
 7. Ternary        1,205,913（+42,319）/ 1,407
 8. Xing4.1        19,112 / 1,337；12/7 生态大会「正式发布」
 9. Unlimited-SVG  28,491（+3,059）/ 2,724（+111）
10. Ergo           四仓 37,666（+5,583）/ 2,929
11. ERNIE Preview  19,237（+869）/ 497；:free 连续 2 期缺席
12. ERNIE Base     10,799（−86）/ 371
13. 电信星辰        T+7；Xing4.1 发布补报
14. 微信小程序      hy4-preview「转 hy4」；hy3 12/30 转 hy4-flash
15. Qwen4          133,411（+30,628）/ 6,476；FP8 91,155 / 666
16. MiniCPM5       16,940（+5,608）/ 984；GGUF 122,223 / 226
17. Qwen4 GGUF     14,430,809（+3,184,800）；limit=200 打满 → ≥ 200
18. AutoClaw 小红书 第 9 天

⚠️ 字段里有千分位逗号必须整格加双引号（087 踩坑）。
⚠️ set_row 只按「名称」精确定位；名称必须逐字一致。
⚠️ 读写一律 utf-8-sig，读后 lstrip 清 BOM（090 踩坑）。
"""
import csv
import io
import os

WS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(WS, ".workbuddy", "data", "quick_items.csv")

rows = list(csv.reader(open(P, encoding="utf-8-sig")))
rows[0][0] = rows[0][0].lstrip("\ufeff")
assert rows[0][0] == "分组", rows[0][:2]
before = len(rows)
assert before == 124, before

IDX = {r[1]: i for i, r in enumerate(rows) if i}
EDITS = {
    "OpenRouter 免费档": (2, "470 个模型（:free 11 条、零价计量 14、:batch 90、:tee 9）｜464 → 470（+6）；"
                       "六条净增里五条对得上 :tee（TEE 隔离执行环境，不是免费）；免费池三条口径第 2 期不动；"
                       "glm-5.3-flash 零售 $0.0399/$0.0784（第 4 次调价，首次一涨一跌）"),
    "OpenCode 免费模型清单": (2, "12 个 id（2026-12-08 实读）｜页 111,569 字节（+456）；beam-free 第 7 期未回；"
                        "三个 alpha 在列（seaglass / tidepool / tinsel）"),
    "Google Antigravity 个人免费档": (2, "$0/month · 免费档 1 个模型（Gemini 4 Hydrogen）· 第 7 期读数（182,873 字节、"
                                "与上期逐字相同、无 </html> 收尾）；首页本期恢复 200"),
    "MiniMax H3-Image 4K 五折（官方页）": (2, "第二版第 20 天仍在架：页 313,054（与 088 / 091 同值），"
                                  "促销文案与六档折后价一字未改；文案无任何日期"),
    "腾讯混元 Hy4 flash 开放权重": (2, "220.25B 实测 · 激活 11.3B + 0.43B · 1M · Tencent Hy License｜"
                             "三仓 22,655 / 4,201 / 1,932（合计 28,788，+899）/ 648 likes（+4）"),
    "prism-ml Ternary-Bonsai 2.5 27B（三分值 GGUF）": (2, "27B 基座（Qwen3.8-27B 派生）· 2-bit ternary · Apache-2.0 · 不 gated｜"
                                              "1,205,913 下载（+42,319）/ 1,407 likes"),
    "中国电信 Xing4.1-Preview 开放权重": (2, "285B 总参 / 17B 激活 · 1M 上下文 · Apache-2.0 · 59 个文件｜"
                                  "19,112 下载 / 1,337 likes；12/7 电信生态大会「正式发布」，权重 11/25 已开"),
    "百度文心 Unlimited-SVG 开放权重": (2, "约 0.5B 激活 · 图片转可编辑 SVG · MIT · 单分片 · 19 文件｜"
                                "28,491 下载（+3,059）/ 2,724 likes（+111，本报记录以来最低）"),
    "亚马逊 Ergo 开放权重（1.1T / 55B 激活）": (2, "1.1T 总参 / 55B 激活 / 1M 上下文 · MXFP4 626 GB 起 · 自有许可可商用（年营收超 2000 万美元做 MaaS 须另签）｜"
                                    "四仓 27,306 / 4,143 / 2,193 / 4,024（合计 37,666，+5,583）/ 2,929 likes"),
    "百度 ERNIE 5.5 Flash Preview 开放权重": (2, "280B 总参 / 14B 激活 · 1M 上下文 · Apache-2.0 · 143 个文件｜"
                                    "Preview 三仓 14,052 / 2,138 / 3,047（合计 19,237，+869）/ 497 likes；"
                                    "同门 Base 两仓 7,464 / 3,335（合计 10,799，−86，主仓连降 2 期、BF16 反向 +61）；"
                                    "OpenRouter 的 :free 端点连续第 2 期缺席"),
    "电信星辰 MaaS 领 10 亿 Token": (4, "12/15 截止（聚合层逐字「到 12月15日」· 核实日 12/2；T+7）；硅基流动第二渠道同一日期；"
                               "Xing4.1-Preview 本期在电信生态大会「正式发布」"),
    "微信小程序云开发送 10 亿 Token": (4, "活动到 12/31；卡片核实日更新为 12/7：hy4-preview 12/7 零点「转 hy4」、"
                                "hy3 12/30 零点「转 hy4-flash」—— 是换模型，不是关活动"),
    "阿里 Qwen4-35B-A3B 开放权重（35B 总参 / 3B 激活 / 1M 上下文）": (2, "Apache-2.0 · 55 个文件 · 33 分片 · 权重当天可下｜"
                                                       "详情 133,411 下载（+30,628）/ 6,476 likes（+350）；同门 -FP8 91,155 / 666"),
    "面壁 MiniCPM5-15B-A2.5B 开放权重（端侧 MoE）": (2, "15B 总参 / 2.5B 激活 · Apache-2.0 · 16 个文件 · 手机与 PC 本地跑｜"
                                          "16,940 下载（+5,608）/ 984 likes（+50）；官方 GGUF 仓 122,223 / 226"),
    "Qwen4-35B-A3B 的 GGUF 量化版（unsloth 等）": (2, "4-bit 量化、单文件可跑 · 社区仓 ≥ 200 个变体（limit=200 打满，40/100/200 三档全打满）｜"
                                     "unsloth 14,430,809 下载（+3,184,800）/ 2,466 likes，是官方仓的 108.2 倍"),
    "智谱 AutoClaw 国内站 M11W4 每周福利（100M Tokens）": (4, "11/29 23:59 已收口（已过 9 天）；M11W5 第 17 期仍 404，"
                                                "上周（11/30–12/6）整周 0 期已确认；本周 12/8 第 2 天仍无 M11W6"),
    "智谱 AutoClaw 小红书分享活动": (2, "10M Tokens（1,000 积分）· 第 9 天；每人限一次、笔记须保持公开；同站 M11W5 第 17 期 404"),
}

for name, (col, val) in EDITS.items():
    assert name in IDX, ("行名不存在", name)
    i = IDX[name]
    assert len(rows[i]) == 7, (name, len(rows[i]))
    rows[i][col] = val

assert len(rows) == before
with io.open(P, "w", encoding="utf-8-sig", newline="") as f:
    csv.writer(f, quoting=csv.QUOTE_MINIMAL).writerows(rows)

back = list(csv.reader(open(P, encoding="utf-8-sig")))
assert back[0][0].lstrip("\ufeff") == "分组", repr(back[0][0])
assert len(back) == before, (len(back), before)
assert all(len(r) == 7 for r in back), [len(r) for r in back if len(r) != 7]
print("quick_items OK | %d 行（含表头）| 更新 %d 行" % (len(back), len(EDITS)))
