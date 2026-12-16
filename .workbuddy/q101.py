# -*- coding: utf-8 -*-
"""101 期：quick_items.csv 定点点改 + 追加 2 行 + headlines.json 追加 "101"。"""
import csv
import io
import json

WS = "C:/Users/lavie/WorkBuddy/automation-2026-09-14-00-49-15/"
QP = WS + ".workbuddy/data/quick_items.csv"
HP = WS + ".workbuddy/data/headlines.json"

rows = list(csv.DictReader(io.open(QP, encoding="utf-8-sig")))
fields = ["分组", "名称", "量", "截止日", "截止说明", "状态", "门槛"]

UPD = {
    "OpenRouter 免费档": {
        "量": "17 个零价档（:free 14 条、零价 token 17、prompt=0 18、:batch 89、:tee 13）｜473 条全量：进 5 / 出 1 / 留 468",
        "截止说明": "无截止日（动态目录；本期进 5 出 1，免费三口径零出、分别 +2 / +1 / +2）",
        "门槛": "max_price=0 不等于免费（lyria-4 按次 $0.10）；:free 14；scaledown/toolcall-fast:free 进池；1214 回官方价 $0.15/$0.60 + 6 段 overrides",
    },
    "OpenCode 免费模型清单": {
        "量": "11 个唯一 id（2026-12-16 实读）｜页 117,033 字节（+1,121）",
        "截止说明": "无截止日；11 个 -free id 不变，新增的是付费 -fast / -ultra-fast（temporary / limited time）",
        "门槛": "免费段没有变；页字节增长来自付费条目；deepseek-v4.1-flash 60% off 是付费档",
    },
    "Google Antigravity 个人免费档": {
        "量": "$0/month · 免费档 1 个模型（Gemini 4 Hydrogen）· 第 11 期读数（/pricing 205,495、ag_home 229,428 均 200）",
        "截止说明": "无结束日；页头横幅 Gemini 4 Neon and Orchestrator now in Google Antigravity；付费档新增 Neon / Carbon / Orchestrator / Claude 5.5，免费档仍 1",
        "门槛": "Baseline agent quota 仍无数字（第 23 期）；首页恢复 200 但不替代定价页",
    },
    "中国电信 Xing4.1-Preview 开放权重": {
        "量": "285B 总参 / 17B 激活 · 1M 上下文 · Apache-2.0 · 59 个文件｜19,910 下载（+106）/ 1,297 likes（0）；12/15 三张卡期满 AIHOT 已撤卡",
        "门槛": "BF16 约 573GB；官方 MaaS 页仍未核到（第 4 期缺口）；权重 Apache-2.0 不随活动收回",
    },
    "电信星辰 MaaS 领 10 亿 Token": {
        "截止说明": "12/15 23:59 期满已结束（已过 1 天）；AIHOT 12/16 页已撤卡（55 项 / ¥808）、卡册 55",
        "状态": "over",
        "门槛": "同批撤下：扣子 120 积分 / 硅基流动 Xing4.1；官方 MaaS 页仍未核到（第 4 期缺口）",
    },
    "fal 上线阿里 HappyWan（登录送 2 段）": {
        "量": "免费 2 段 480p（launch week 起 12/7，仅 fal Agent 内）｜付费计划 12/14 前入：Starter 5 / Standard 15 / Pro 100 / Max 250 段 720p，用至 1/31｜第 9 次复核仍在、页 521,410 字节（+693）仍写将来时",
        "截止说明": "12/14 领额度截止已过 2 天；2 段仍在（第 9 次复核）；250 段按文案已过 2 天、页未改",
        "门槛": "必须登录；只有 480p；首 7 天 5 折是限时价、不是免费；文案没改 ≠ 领取口还开",
    },
    "Qoder 国际版 / 国内版 MiniMax M4 每日限免": {
        "截止说明": "12/12 24:00（北京）已结束，过 3 天 12 小时 7 分；两版活动页 863,297 / 618,751 字节（第 4 期未摘）",
        "门槛": "每日额度 00:00 重置、不结转、过期不能补领；权重仍未开；活动页已降为季度复核",
    },
    "智谱 AutoClaw 国内站 M11W4 每周福利（100M Tokens）": {
        "截止说明": "11/29 23:59 已收口（已过 17 天）；M11W8 第 2 天 404；索引 72,494 字节五期同值",
        "门槛": "锁客户端、导不出 API；连续三周缺席成立；M11W5 第 25 期仍 404",
    },
    "智谱 AutoClaw 小红书分享活动": {
        "量": "10M Tokens（1,000 积分）· 每人限一次、笔记须保持公开；M11W8 第 2 天 404、索引 72,494 字节五期同值",
    },
    "Cognition Devin SWE-2.1 限免": {
        "截止说明": "付费档无截止日（官方逐字 free with no end date）；试用档北京 12/9 15:59 转收费；页 742,674 字节（−94）、through December 8 仍 2 处；pricing 404 第 6 期",
    },
    "微信小程序云开发送 10 亿 Token": {
        "截止说明": "活动到 12/31；核实日 12/16：hy4-preview 转 hy4、hy3 12/30 转 hy4-flash —— 是换模型，不是关活动",
    },
    "MiniMax H3-Image 4K 五折（官方页）": {
        "量": "第二版第 28 天仍在架：页 333,027（1660 2 处、2026-11-18 0 命中）；4K 14 处、5 折 4 / 5折 12；文案无任何日期",
    },
    "腾讯混元 Hy4 flash 开放权重": {
        "量": "220.25B 实测 · 激活 11.3B + 0.43B · 1M · Tencent Hy License｜三仓 30,883 / 5,132 / 3,886（合计 39,901，+1,164）/ likes 673（+3）",
    },
    "腾讯混元 Hy4（770B）开放权重": {
        "量": "770B 总参 / 激活 49B + 视觉 1.23B · 1M 上下文 · 78 层｜两仓 13,070 / 2,481（合计 15,551，+696）/ likes 212（+1）",
    },
    "阿里 Qwen4-35B-A3B 开放权重（35B 总参 / 3B 激活 / 1M 上下文）": {
        "量": "Apache-2.0 · 55 个文件 · 33 分片｜331,870 下载（+18,799）/ 9,969 likes（+301）；-FP8 231,550（+23,943）/ 1,099（+39）",
    },
    "Qwen4-35B-A3B 的 GGUF 量化版（unsloth 等）": {
        "量": "4-bit 量化、单文件可跑 · 社区仓 ≥ 200 个变体（limit=200 打满）｜200 条合计 89,800,165（+5,883,827，未破 9,000 万）；unsloth 31,858,394（+1,415,577）",
    },
    "百度文心 Unlimited-SVG 开放权重": {
        "量": "约 0.5B 激活 · 图片转可编辑 SVG · MIT · 单分片 · 20 文件｜44,080 下载（+5,117）/ 3,379 likes（+199）",
    },
    "百度 ERNIE 5.5 Flash Preview 开放权重": {
        "量": "280B 总参 / 14B 激活 · 1M 上下文 · Apache-2.0 · 143 个文件｜三仓 26,638 / 2,772 / 4,781（合计 34,191，+994）/ likes 500（0）",
    },
    "亚马逊 Ergo 开放权重（1.1T / 55B 激活）": {
        "量": "1.1T 总参 / 55B 激活 / 1M 上下文 · MXFP4 626 GB 起｜三仓 58,692 / 7,674 / 5,896（合计 72,262，+6,030）/ likes 3,472（+101）；另 nvidia/Ergo-NVFP4 632B / 659.8 GB 量化派生",
    },
    "Thinking Machines Inkling 2 Mini 开放权重": {
        "量": "26.4B 总参 / 3.4B 激活（循环层跑 3 次）· 权重约 20GB｜499,565 下载（+13,543）/ 4,517 likes（+77）；Mini-Base 5,783（+1,218）/ 458（+81）",
    },
    "面壁 MiniCPM5-15B-A2.5B 开放权重（端侧 MoE）": {
        "量": "15B 总参 / 2.5B 激活 · Apache-2.0 · 16 个文件 · 手机与 PC 本地跑｜61,401 下载（+6,234）/ 1,413 likes（+45）；官方 GGUF 仓 260,029（+12,462）",
    },
    "美团 LongCat-2.5（开源 1.6T MoE）": {
        "量": "MIT · 1.6T 总参 / 48B 激活 · 1M 上下文 · 文本+图+视频 · 231 个文件｜4,806 下载（−136）/ 142 likes（0）；同门 LongCat-2.0 1,993（+20）",
    },
    "DeepSeek V4.1-Flash-1214 开放权重": {
        "量": "MIT · 763.2B 总参（safetensors 实算）· 1M 上下文 · 85 个文件 / 48 分片 · 约 510.3 GB｜HF 22,018 下载（+22,018）/ 2,917 赞（+703）",
        "门槛": "OpenRouter 已改回官方价 $0.15/$0.60 并补 6 段峰谷 overrides（工作日 UTC 01–04 / 06–10 双倍）；官方价目表未变",
    },
}

hit = set()
for r in rows:
    if r["名称"] in UPD:
        hit.add(r["名称"])
        for k, v in UPD[r["名称"]].items():
            r[k] = v
assert hit == set(UPD), (set(UPD) - hit)

NEW = [
    {
        "分组": "oss",
        "名称": "XingChen-AGI Xing-VL2.0-Decision-20261215 开放权重",
        "量": "Qwen3.8-27B 底座 · 图像多选决策 · 26.1B 总参 · Apache-2.0 · 52.2 GB｜0 下载 / 0 赞；README 自报 83.84（12,210 题 / 11 基准）",
        "截止日": "",
        "截止说明": "无截止日（开放权重；created 12/15 20:16 北京，窗口内）",
        "状态": "live",
        "门槛": "只做图像多选分类（1–255 选项），不生成文本/坐标/框；83.84 为自报、私有集另行评测",
    },
    {
        "分组": "oss",
        "名称": "腾讯 LIVoice-Simul-4B 开放权重",
        "量": "流式同传 · 6.3B · audio-to-audio · 15.1 GB · 27 文件 · gated: auto｜0 下载 / 5 赞",
        "截止日": "",
        "截止说明": "无截止日（开放权重；created 12/14 19:42 北京，100 窗口内漏登、本期补登）",
        "状态": "live",
        "门槛": "README 401（gated 未申请），只记元数据；卡头 apache-2.0，基座标签含 Qwen3.5-4B / Qwen3-0.6B / Voxtral",
    },
]
for n in NEW:
    ex = [r for r in rows if r["名称"] == n["名称"]]
    if ex:
        ex[0].update(n)
    else:
        rows.append(n)

with io.open(QP, "w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=fields, quoting=csv.QUOTE_MINIMAL, lineterminator="\n")
    w.writeheader()
    for r in rows:
        w.writerow({k: r.get(k, "") for k in fields})
print("quick_items =", len(rows), "行")

HEAD = "OpenRouter 全量 473 免费池第 2 次只进不出；DeepSeek-1214 改回官方价 $0.15/$0.60 并补 6 段峰谷表"
assert len(HEAD) <= 80, len(HEAD)
assert "|" not in HEAD
raw = io.open(HP, encoding="utf-8").read()
assert '"101"' not in raw
idx = raw.rindex("\n}")
add = ',\n "101": "' + HEAD + '"'
raw = raw[:idx] + add + raw[idx:]
io.open(HP, "w", encoding="utf-8", newline="\n").write(raw)
d = json.loads(io.open(HP, encoding="utf-8").read())
assert d["101"] == HEAD and len([k for k in d if k.isdigit()]) == 101
print("headline len =", len(HEAD))
