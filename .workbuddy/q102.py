# -*- coding: utf-8 -*-
"""102 期：quick_items.csv 定点点改 + 追加 3 行 + headlines.json 追加 "102"。"""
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
        "量": "16 个零价档（:free 13 条、零价 token 16、prompt=0 17、:batch 89、:tee 13）｜472 条全量：进 1 / 出 2 / 留 470",
        "截止说明": "无截止日（动态目录；本期三格零价口径各 −1、:batch/:tee 平）",
        "门槛": "max_price=0 不等于免费（lyria-4 按次 $0.10）；:free 13；1214 平台价 $0.034/$0.46 并删 6 段 overrides；muse-ember-1.1:free 出池、qwen3.8-flash-next 进一天即出",
    },
    "OpenCode 免费模型清单": {
        "量": "11 个唯一 id（2026-12-17 实读）｜页 129,063 字节（+12,030）",
        "截止说明": "无截止日；11 个 -free id 不变，新增付费 1214 三档与 Transcription 7 + Speech 6",
        "门槛": "免费段没有变；Free models 文案改成 DeepSeek V4.1 Flash 1214 Free；转录/语音不进免费档也不进 Go",
    },
    "Google Antigravity 个人免费档": {
        "量": "$0/month · 免费档 1 个模型（Gemini 4 Hydrogen）· 第 12 期读数（/pricing 205,495 同值 md5 变、ag_home 229,536 均 200）",
        "截止说明": "无结束日；页头横幅 Gemini 4 Neon and Orchestrator now in Google Antigravity；付费档仍 Neon / Carbon / Orchestrator / Claude 5.5，免费档仍 1",
        "门槛": "Baseline agent quota 仍无数字（第 24 期）；/pricing 连续第 3 期 200",
    },
    "中国电信 Xing4.1-Preview 开放权重": {
        "量": "285B 总参 / 17B 激活 · 1M 上下文 · Apache-2.0 · 59 个文件｜20,031 下载（+121）/ 1,297 likes（0）；AIHOT 12/17 页 54 项 / ¥810",
        "门槛": "BF16 约 573GB；官方 MaaS 页仍未核到（第 5 期缺口）；权重 Apache-2.0 不随活动收回",
    },
    "电信星辰 MaaS 领 10 亿 Token": {
        "截止说明": "12/15 23:59 期满已结束（已过 2 天）；AIHOT 12/17 页 54 项（−1）/ ¥810（+2）、卡册 54",
        "门槛": "12/15 三张到期卡已不在页；官方 MaaS 页仍未核到（第 5 期缺口）",
    },
    "fal 上线阿里 HappyWan（登录送 2 段）": {
        "量": "免费 2 段 480p（launch week 起 12/7，仅 fal Agent 内）｜付费计划 12/21 前入：Starter 5 / Standard 15 / Pro 100 / Max 250 段 720p，用至 1/31｜第 10 次复核仍在、页 530,065 字节（+8,655）",
        "截止说明": "12/21 领取截止（官方改文案，距 12/17 4 天）；250 段 720p 按 by December 21；2 段仍在（第 10 次复核）",
        "门槛": "必须登录；只有 480p；首 7 天 5 折是限时价、不是免费；文案日期会改，不把它当固定截止",
    },
    "Qoder 国际版 / 国内版 MiniMax M4 每日限免": {
        "截止说明": "12/12 24:00（北京）已结束，过 4 天 18 小时 7 分；两版活动页 866,662 / 619,504 字节（不再同值，.com 新增极致 Ultimate 档）",
        "门槛": "每日额度 00:00 重置、不结转、过期不能补领；权重仍未开；新档位不代表本活动复活；活动页已降为季度复核",
    },
    "智谱 AutoClaw 国内站 M11W4 每周福利（100M Tokens）": {
        "截止说明": "11/29 23:59 已收口（已过 18 天）；M11W8 第 3 天 404、M11W9 首日 404；索引 72,494 字节六期同值",
        "门槛": "锁客户端、导不出 API；连续三周缺席成立；M11W5 第 26 期仍 404",
    },
    "智谱 AutoClaw 小红书分享活动": {
        "量": "10M Tokens（1,000 积分）· 每人限一次、笔记须保持公开；M11W8 第 3 天 404、M11W9 首日 404、索引 72,494 字节六期同值",
    },
    "Cognition Devin SWE-2.1 限免": {
        "截止说明": "付费档无截止日（官方逐字 free with no end date）；试用档北京 12/9 15:59 转收费；页 742,674 字节（同值 md5 变）、through December 8 仍 2 处；pricing 404 第 7 期",
    },
    "微信小程序云开发送 10 亿 Token": {
        "截止说明": "活动到 12/31；核实日仍 12/16（未进 41 张 12/17 名单）：卡面模型列 hy4-flash / hy4 / DeepSeek V4.1 Flash／1017 + 生图 hy-image-v3.5-preview —— 模型清单换了，活动没变",
    },
    "MiniMax H3-Image 4K 五折（官方页）": {
        "量": "第二版第 29 天仍在架：页 287,045（−45,982；1660 2 处、2026-11-18 0 命中）；4K 14 处、5 折 4 / 5折 12；撤下 MiniMax M4 横幅",
    },
    "腾讯混元 Hy4 flash 开放权重": {
        "量": "220.25B 实测 · 激活 11.3B + 0.43B · 1M · Tencent Hy License｜三仓 32,039 / 5,268 / 3,969（合计 41,276，+1,375）/ likes 673（0）",
    },
    "腾讯混元 Hy4（770B）开放权重": {
        "量": "770B 总参 / 激活 49B + 视觉 1.23B · 1M 上下文 · 78 层｜两仓 13,702 / 2,575（合计 16,277，+726）/ likes 213（+1）",
    },
    "阿里 Qwen4-35B-A3B 开放权重（35B 总参 / 3B 激活 / 1M 上下文）": {
        "量": "Apache-2.0 · 55 个文件 · 33 分片｜355,962 下载（+24,092）/ 10,258 likes（+289）；-FP8 309,673（+78,123）/ 1,128（+29）",
    },
    "Qwen4-35B-A3B 的 GGUF 量化版（unsloth 等）": {
        "量": "4-bit 量化、单文件可跑 · 社区仓 ≥ 200 个变体（limit=200 打满）｜200 条合计 95,950,168（+6,150,003，破 9,000 万）；unsloth 33,426,285（+1,567,891）",
    },
    "百度文心 Unlimited-SVG 开放权重": {
        "量": "约 0.5B 激活 · 图片转可编辑 SVG · MIT · 单分片 · 20 文件｜47,014 下载（+2,934）/ 3,459 likes（+80）",
    },
    "百度 ERNIE 5.5 Flash Preview 开放权重": {
        "量": "280B 总参 / 14B 激活 · 1M 上下文 · Apache-2.0 · 143 个文件｜三仓 27,206 / 2,840 / 5,043（合计 35,089，+898）/ likes 501（+1）",
    },
    "亚马逊 Ergo 开放权重（1.1T / 55B 激活）": {
        "量": "1.1T 总参 / 55B 激活 / 1M 上下文 · MXFP4 626 GB 起｜三仓 63,730 / 8,026 / 7,704（合计 79,460，+7,198）/ likes 3,527（+55）；另 nvidia/Ergo-NVFP4 72 下载（+68）/ 5 赞",
    },
    "Thinking Machines Inkling 2 Mini 开放权重": {
        "量": "26.4B 总参 / 3.4B 激活（循环层跑 3 次）· 权重约 20GB｜516,525 下载（+16,960）/ 4,567 likes（+50）；Mini-Base 7,124（+1,341）/ 510（+52）",
    },
    "面壁 MiniCPM5-15B-A2.5B 开放权重（端侧 MoE）": {
        "量": "15B 总参 / 2.5B 激活 · Apache-2.0 · 16 个文件 · 手机与 PC 本地跑｜69,041 下载（+7,640）/ 1,442 likes（+29）；官方 GGUF 仓 279,439（+19,410）",
    },
    "美团 LongCat-2.5（开源 1.6T MoE）": {
        "量": "MIT · 1.6T 总参 / 48B 激活 · 1M 上下文 · 文本+图+视频 · 231 个文件｜4,644 下载（−162）/ 143 likes（+1）；同门 LongCat-2.0 1,914（−79）",
    },
    "DeepSeek V4.1-Flash-1214 开放权重": {
        "量": "MIT · 763.2B 总参（safetensors 实算）· 1M 上下文 · 85 个文件 / 48 分片 · 约 510.3 GB｜HF 44,508 下载（+22,490）/ 3,395 赞（+478）",
        "门槛": "OpenRouter 平台价 $0.034/$0.46 并删 6 段 overrides；官方价目表未变（$0.15/$0.60 闲时）",
    },
    "XingChen-AGI Xing-VL2.0-Decision-20261215 开放权重": {
        "量": "Qwen3.8-27B 底座 · 图像多选决策 · 26.1B 总参 · Apache-2.0 · 52.2 GB｜18 下载（+18）/ 0 赞；README 自报 83.84（12,210 题 / 11 基准）",
    },
    "腾讯 LIVoice-Simul-4B 开放权重": {
        "量": "流式同传 · 6.3B · audio-to-audio · 15.1 GB · 27 文件 · gated: auto｜47 下载（+47）/ 12 赞（+7）",
        "截止说明": "无截止日（开放权重；created 12/14 19:42 北京，100 窗口内漏登、101 补登；lastModified 12/17 09:22Z）",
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
        "分组": "api",
        "名称": "七牛云 Conatus（qiniu/conatus-free）每日免费额度",
        "量": "聚合多模型通用能力 · 1M 上下文 / 128K 输出 · qiniu/conatus-free · BaseURL https://api.qnaigc.com/v1｜已实名每日 1 亿 Token（单笔 >100 元已到账充值后每日 10 亿）",
        "截止日": "2026-12-31",
        "截止说明": "活动到 12/31 23:59（官方逐字 2026-10-24 00:00 至 2026-12-31 23:59）",
        "状态": "live",
        "门槛": "未登录/未认证 0；已实名 1 亿/日；每日 00:00 重置不结转、输入+输出都计（缓存输入也计入）；用尽即拒、不扣余额、不自动切换、不支持付费续用；多笔充值不累计",
    },
    {
        "分组": "oss",
        "名称": "Perplexity Hydra 1 Flash 开放权重",
        "量": "321B MoE（288 专家取 8）· 由 zai-org/GLM-5.3-Flash 经异步 RL · MIT · FP8-GPTQ · 328 GB｜downloads 2 / likes 32；created 12/15 21:06Z（北京 12/16 05:06）",
        "截止日": "",
        "截止说明": "无截止日（开放权重；101 窗口内漏登、102 补登）",
        "状态": "live",
        "门槛": "纯 RL 后训练 rank-32 LoRA / CISPO、212B tokens / 12,000 沙盒 / 1,000 张 GB300；Vals AI 自报 #1 open-weight；权重与边界见第一章第 3 条",
    },
    {
        "分组": "api",
        "名称": "Google Gemini Live 1 / Live Duplex 1 免费层可用",
        "量": "gemini-live-1 GA（免费 + 付费层）· gemini-live-duplex-1 v1beta（双档可用、并发按档限）｜70+ 语言 / 2,000+ 预置音色",
        "截止日": "",
        "截止说明": "未公布（模型 GA / 开放无截止日；费率与速率限制在官方 rate-limits 页）",
        "状态": "live",
        "门槛": "经 AIHOT 与 Vercel 转引官方 changelog（本机未直抓）；Duplex 1 只收音频与视频、1 FPS、not for always-on；转录/语音段在 OpenCode 属付费项",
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

HEAD = "OpenRouter 472 免费三格同降 1；1214 平台价 $0.034/$0.46；HF +224,340、Qwen4 GGUF 破 9,000 万"
assert len(HEAD) <= 80, len(HEAD)
assert "|" not in HEAD
raw = io.open(HP, encoding="utf-8").read()
assert '"102"' not in raw
idx = raw.rindex("\n}")
add = ',\n "102": "' + HEAD + '"'
raw = raw[:idx] + add + raw[idx:]
io.open(HP, "w", encoding="utf-8", newline="\n").write(raw)
d = json.loads(io.open(HP, encoding="utf-8").read())
assert d["102"] == HEAD and len([k for k in d if k.isdigit()]) == 102
print("headline len =", len(HEAD))
