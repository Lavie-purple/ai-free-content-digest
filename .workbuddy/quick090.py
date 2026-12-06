# -*- coding: utf-8 -*-
"""090 期：速查表（quick_items.csv）增量同步。只改本期真的变了的行，逐条对原文。

 1. OpenRouter     472 → 464；glm-5.3-flash 零售 +50%
 2. Antigravity 个人档  本期 /pricing 两次 000，标「未复核」
 3. Hy4 flash 权重  27,031（0）/ 642（+3）
 4. MiniMax 4K     第 18 天，页 293,684（−19,370）
 5. AutoClaw M11W4 M11W5 第 15 期 404，整周空窗
 6. Inkling Mini   335,645（0）/ 4,116（+150）
 7. Ternary        1,100,607（0）/ 1,307
 8. Unlimited-SVG  24,016（0）/ 2,050（+184）
 9. Ergo           四仓 29,010（+1,049）/ 2,651（+93）
10. 电信星辰        T+9
11. 微信小程序      hy4-preview 剩 11 小时 20 分
12. Qwen4          63,617（0）/ 5,289（+508）
13. Qwen4 GGUF     7,423,061（+3,844,688）/ 1,816；≥ 40 个变体

⚠️ 字段里有千分位逗号必须整格加双引号（087 踩坑）。
⚠️ set_row 只按「名称」精确定位；名称必须逐字一致。
"""
import csv
import io
import os

WS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(WS, ".workbuddy", "data", "quick_items.csv")


def q(s):
    if any(c in s for c in (",", '"', "\r", "\n")):
        return '"' + s.replace('"', '""') + '"'
    return s


rows = list(csv.reader(open(P, encoding="utf-8")))
assert rows[0][0].lstrip("\ufeff") == "分组"
before = len(rows)
assert before == 124, before

IDX = {r[1]: i for i, r in enumerate(rows) if i}
EDITS = {
    "OpenRouter 免费档": (2, "464 个模型（:free 12 条、零价计量 15、:batch 90、:tee 4）｜472 → 464（−8）；"
                       "glm-5.3-flash 零售 $0.15/$0.50 → $0.225/$0.75（+50%），:batch 未动"),
    "Google Antigravity 个人免费档": (2, "$0/month · 免费档 1 个模型（Gemini 4 Hydrogen）· 最后有效读数 089（182,081 字节）；"
                                "本期 /pricing 两次 000、未复核"),
    "腾讯混元 Hy4 flash 开放权重": (2, "220.25B 实测 · 激活 11.3B + 0.43B · 1M · Tencent Hy License｜"
                             "三仓 21,105 / 4,077 / 1,849（合计 27,031，0）/ 642 likes（+3）"),
    "MiniMax H3-Image 4K 五折（官方页）": (2, "第二版第 18 天仍在架：页 293,684（−19,370 字节），促销文案与六档折后价一字未改；文案无任何日期"),
    "Thinking Machines Inkling 2 Mini 开放权重": (2, "26.4B 总参 / 3.4B 激活（循环层跑 3 次）· 权重约 20GB｜"
                                          "335,645 下载（0）/ 4,116 likes（+150）"),
    "prism-ml Ternary-Bonsai 2.5 27B（三分值 GGUF）": (2, "27B 基座（Qwen3.8-27B 派生）· 2-bit ternary · Apache-2.0 · 不 gated｜"
                                              "1,100,607 下载（0）/ 1,307 likes"),
    "百度文心 Unlimited-SVG 开放权重": (2, "约 0.5B 激活 · 图片转可编辑 SVG · MIT · 单分片 · 19 文件｜"
                                "24,016 下载（0）/ 2,050 likes（+184）"),
    "亚马逊 Ergo 开放权重（1.1T / 55B 激活）": (2, "1.1T 总参 / 55B 激活 / 1M 上下文 · MXFP4 626 GB 起 · 自有许可可商用（年营收超 2000 万美元做 MaaS 须另签）｜"
                                    "四仓 20,274 / 3,414 / 1,853 / 3,469（合计 29,010，+1,049）/ 2,651 likes（+93）"),
    "电信星辰 MaaS 领 10 亿 Token": (4, "12/15 截止（聚合层逐字「到 12月15日」· 核实日 12/2；T+9）；硅基流动第二渠道同一日期"),
    "微信小程序云开发送 10 亿 Token": (4, "活动到 12/31；hy4-preview 12/7 00:00 下线（剩 11 小时 20 分），换模型要在那之前（核实日 11/30）"),
    "阿里 Qwen4-35B-A3B 开放权重（35B 总参 / 3B 激活 / 1M 上下文）": (2, "Apache-2.0 · 55 个文件 · 33 分片 · 权重当天可下｜"
                                                       "详情 63,617 下载（0）/ 5,289 likes（+508）；同门 -FP8 36,015 / 516"),
    "Qwen4-35B-A3B 的 GGUF 量化版（unsloth 等）": (2, "4-bit 量化、单文件可跑 · 社区仓 ≥ 40 个变体｜"
                                     "unsloth 7,423,061 下载（+3,844,688，一天翻倍）/ 1,816 likes，是官方仓的 116.7 倍"),
    "智谱 AutoClaw 国内站 M11W4 每周福利（100M Tokens）": (4, "11/29 23:59 已收口（已过 7 天）；M11W5 第 15 期仍 404，"
                                                "本周（11/30–12/6）整周空窗、12/6 23:59 结束"),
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

back = list(csv.reader(open(P, encoding="utf-8")))
assert len(back) == before, (len(back), before)
assert all(len(r) == 7 for r in back)
assert back[IDX["OpenRouter 免费档"]][2].startswith("464")
assert "7,423,061" in back[IDX["Qwen4-35B-A3B 的 GGUF 量化版（unsloth 等）"]][2]
print("quick_items OK：%d 行（含表头），改 %d 行" % (len(back), len(EDITS)))
