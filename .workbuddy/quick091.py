# -*- coding: utf-8 -*-
"""091 期：速查表（quick_items.csv）增量同步。只改本期真的变了的行，逐条对原文。

 1. OpenRouter     464（14/11/15/90/4）；ERNIE :free 下架；glm 0.0356/0.0815
 2. OpenCode       111,113（+445）、12 个 id
 3. Antigravity    182,873 / 1 个模型（第 6 期读数）
 4. MiniMax 4K     第 19 天，页 313,054（= 088 同值）
 5. AutoClaw M11W4 已过 8 天、连续缺席（11/30–12/6）
 6. Hy4 flash 权重 27,889（+858）/ 644（+2）
 7. Ternary        1,163,594（+62,987）/ 1,372
 8. Xing4.1        18,861（+237）/ 1,335
 9. Unlimited-SVG  25,432 / 2,613
10. Ergo           四仓 32,083（+3,073）/ 2,853
11. ERNIE Preview  18,368（+854）/ 496；:free 下架
12. 电信星辰        T+8
13. 微信小程序      hy4-preview 已下线 19 小时 38 分；hy3 12/30
14. Qwen4          102,783（+39,166）/ 6,126；FP8 62,978 / 611
15. MiniCPM5       11,332（+5,084）/ 934；GGUF 98,504 / 195
16. Qwen4 GGUF     11,246,009（+3,822,948）/ 约 2,230；≥ 100 个变体

⚠️ 字段里有千分位逗号必须整格加双引号（087 踩坑）。
⚠️ set_row 只按「名称」精确定位；名称必须逐字一致。
"""
import csv
import io
import os

WS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(WS, ".workbuddy", "data", "quick_items.csv")


rows = list(csv.reader(open(P, encoding="utf-8-sig")))
assert rows[0][0].lstrip("\ufeff") == "分组"
before = len(rows)
assert before == 124, before

IDX = {r[1]: i for i, r in enumerate(rows) if i}
EDITS = {
    "OpenRouter 免费档": (2, "464 个模型（:free 11 条、零价计量 14、:batch 90、:tee 4）｜464 → 464；"
                       "max_price=0 / :free / prompt=0 三条各 −1（ERNIE 5.5 Flash Preview 的 :free 下架，基座转 $0.28/$1.13）；"
                       "glm-5.3-flash 零售 $0.225/$0.75 → $0.0356/$0.0815（第 3 次调价）"),
    "OpenCode 免费模型清单": (2, "12 个 id（2026-12-07 实读）｜页 111,113 字节（+445）；beam-free 第 6 期未回；"
                        "三个 alpha 在列（seaglass / tidepool / tinsel）"),
    "Google Antigravity 个人免费档": (2, "$0/month · 免费档 1 个模型（Gemini 4 Hydrogen）· 第 6 期读数（182,873 字节、"
                                "无 </html> 收尾）；090 的「未复核」本期收口"),
    "MiniMax H3-Image 4K 五折（官方页）": (2, "第二版第 19 天仍在架：页 313,054（与 088 同值，090 的 293,684 是截断），"
                                  "促销文案与六档折后价一字未改；文案无任何日期"),
    "腾讯混元 Hy4 flash 开放权重": (2, "220.25B 实测 · 激活 11.3B + 0.43B · 1M · Tencent Hy License｜"
                             "三仓 21,879 / 4,132 / 1,878（合计 27,889，+858）/ 644 likes（+2）"),
    "prism-ml Ternary-Bonsai 2.5 27B（三分值 GGUF）": (2, "27B 基座（Qwen3.8-27B 派生）· 2-bit ternary · Apache-2.0 · 不 gated｜"
                                              "1,163,594 下载（+62,987）/ 1,372 likes"),
    "中国电信 Xing4.1-Preview 开放权重": (2, "286.5B 全 BF16 · 285B 总参 / 17B 激活 · 1M 上下文 · Apache-2.0 · 59 个文件｜"
                                  "主仓 18,861（+237）/ 1,335 likes"),
    "百度文心 Unlimited-SVG 开放权重": (2, "约 0.5B 激活 · 图片转可编辑 SVG · MIT · 单分片 · 19 文件｜"
                                "25,432 下载（+1,416）/ 2,613 likes（+563）"),
    "亚马逊 Ergo 开放权重（1.1T / 55B 激活）": (2, "1.1T 总参 / 55B 激活 / 1M 上下文 · MXFP4 626 GB 起 · 自有许可可商用（年营收超 2000 万美元做 MaaS 须另签）｜"
                                    "四仓 22,534 / 3,757 / 2,021 / 3,771（合计 32,083，+3,073）/ 2,853 likes（+202）"),
    "百度 ERNIE 5.5 Flash Preview 开放权重": (2, "280B 总参 / 14B 激活 · 1M 上下文 · Apache-2.0 · 143 个文件｜"
                                    "三仓 13,439 / 2,062 / 2,867（合计 18,368，+854）/ 496 likes（+6）；"
                                    "OpenRouter 的 :free 端点本期下架、基座转 $0.28/$1.13"),
    "电信星辰 MaaS 领 10 亿 Token": (4, "12/15 截止（聚合层逐字「到 12月15日」· 核实日 12/2；T+8）；硅基流动第二渠道同一日期"),
    "微信小程序云开发送 10 亿 Token": (4, "活动到 12/31；hy4-preview 已在 12/7 00:00 下线（已过 19 小时 38 分），"
                                "hy3 于 12/30 00:00 下线（核实日 11/30）"),
    "阿里 Qwen4-35B-A3B 开放权重（35B 总参 / 3B 激活 / 1M 上下文）": (2, "Apache-2.0 · 55 个文件 · 33 分片 · 权重当天可下｜"
                                                       "详情 102,783 下载（+39,166）/ 6,126 likes（+837）；同门 -FP8 62,978 / 611"),
    "面壁 MiniCPM5-15B-A2.5B 开放权重（端侧 MoE）": (2, "15B 总参 / 2.5B 激活 · Apache-2.0 · 16 个文件 · 手机与 PC 本地跑｜"
                                          "11,332 下载（+5,084）/ 934 likes（+154）；官方 GGUF 仓 98,504 / 195"),
    "Qwen4-35B-A3B 的 GGUF 量化版（unsloth 等）": (2, "4-bit 量化、单文件可跑 · 社区仓 ≥ 100 个变体（limit=100 打满）｜"
                                     "unsloth 11,246,009 下载（+3,822,948）/ 约 2,230 likes，是官方仓的 109.4 倍"),
    "智谱 AutoClaw 国内站 M11W4 每周福利（100M Tokens）": (4, "11/29 23:59 已收口（已过 8 天）；M11W5 第 16 期仍 404，"
                                                "上周（11/30–12/6）整周 0 期、已确认「连续缺席」；本周 12/7 首日无 M11W6"),
    "智谱 AutoClaw 小红书分享活动": (2, "10M Tokens（1,000 积分）· 第 8 天；每人限一次、笔记须保持公开；同站 M11W5 第 16 期 404"),
}

for name, (col, val) in EDITS.items():
    assert name in IDX, ("行名不存在", name)
    i = IDX[name]
    assert len(rows[i]) == 7, (name, len(rows[i]))
    rows[i][col] = val

# 名称里带千分位的行名也要保 7 列
out = io.StringIO()
w = csv.writer(out, lineterminator="\r\n")
for r in rows:
    assert len(r) == 7, (r[1], len(r))
    w.writerow(r)
io.open(P, "w", encoding="utf-8-sig", newline="").write(out.getvalue())

back = list(csv.reader(open(P, encoding="utf-8-sig")))
assert len(back) == before, (len(back), before)
assert all(len(r) == 7 for r in back)
assert back[IDX["OpenRouter 免费档"]][2].startswith("464")
assert "11,246,009" in back[IDX["Qwen4-35B-A3B 的 GGUF 量化版（unsloth 等）"]][2]
assert "313,054" in back[IDX["MiniMax H3-Image 4K 五折（官方页）"]][2]
print("quick_items OK：%d 行（含表头），改 %d 行" % (len(back), len(EDITS)))
