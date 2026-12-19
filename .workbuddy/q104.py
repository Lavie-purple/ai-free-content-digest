# -*- coding: utf-8 -*-
"""104 期：quick_items.csv 定点点改 + 追加 4 行 + headlines.json 追加 "104"。"""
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
        "量": "17 个零价档（:free 14 条、零价 token 17、prompt=0 18、:batch 91、:tee 16）｜479 条全量：进 12 / 出 6 / 留 467",
        "截止说明": "无截止日（动态目录；本期三格同涨 +1、:batch +3、:tee +3）",
        "门槛": "max_price=0 17 = :free 14 + lyria 按次三条；prompt=0 18 再加 openrouter/free；:free 新增仅 prime-intellect/intellect-4:free（与付费档同 created 12/19 10:07 北京）；进 google/gemini-helium、meta/muse-glimmer-1.5、nex-agi/nex-ic 等",
    },
    "OpenCode 免费模型清单": {
        "量": "11 个唯一 id（2026-12-19 实读）｜页 130,781 字节（+1,718）",
        "截止说明": "无截止日；11 个 -free id 不变，limited time 14 → 16",
        "门槛": "免费段没有变；Free models 文案仍 DeepSeek V4.1 Flash 1214 Free；新增可见付费/临时行 glm-5.3-fast、kimi-k3.1-pro-fast、jev-1.16 不进免费档",
    },
    "Google Antigravity 个人免费档": {
        "量": "$0/month · 免费档 2 个模型（Gemini Helium + Gemini Hydrogen）· 第 14 期读数（/pricing 209,194、+3,699）",
        "截止说明": "无结束日；页头横幅 New Gemini Helium in Google Antigravity；付费档列 Neon / Carbon / Helium / Hydrogen / Orchestrator / Claude Sonnet 5.5 / Claude Opus 5.5",
        "门槛": "Baseline agent quota refreshed weekly 仍无数字（第 26 期）；/pricing 连续第 5 期 200；ag_home 本期 000；Gemini 4 Hydrogen 0 命中；Models included 免费档段 2 行",
    },
    "中国电信 Xing4.1-Preview 开放权重": {
        "量": "285B 总参 / 17B 激活 · 1M 上下文 · Apache-2.0 · 59 个文件｜20,188 下载（+50）/ 1,287 likes（−10）；AIHOT 12/19 页 56 项 / ¥809",
        "门槛": "BF16 约 573GB；官方 MaaS 页仍未核到（第 7 期缺口）；权重 Apache-2.0 不随活动收回",
    },
    "电信星辰 MaaS 领 10 亿 Token": {
        "截止说明": "12/15 23:59 期满已结束（已过 4 天）；AIHOT 12/19 页 56 项（+2）/ ¥809（0）、卡册 56",
        "门槛": "12/15 三张到期卡已不在页；官方 MaaS 页仍未核到（第 7 期缺口）",
    },
    "fal 上线阿里 HappyWan（登录送 2 段）": {
        "量": "免费 2 段 480p（launch week 起 12/7，仅 fal Agent 内）｜付费计划 12/21 前入：Starter 5 / Standard 15 / Pro 100 / Max 250 段 720p，用至 1/31｜第 12 次复核仍在、页 530,679 字节（+1,119）",
        "截止说明": "12/21 领取截止（官方改文案，距 12/19 2 天）；250 段 720p 按 by December 21；2 段仍在（第 12 次复核）",
    },
    "Qoder 国际版 / 国内版 MiniMax M4 每日限免": {
        "截止说明": "12/12 24:00（北京）已结束，过 6 天 18 小时 7 分；两版活动页 867,243 / 290,549 字节（.com +281、.cn −328,955、均未摘页）",
    },
    "智谱 AutoClaw 国内站 M11W4 每周福利（100M Tokens）": {
        "截止说明": "11/29 23:59 已收口（已过 20 天）；M11W8 第 5 天 404、M11W9 第 3 天 404；索引 72,494 字节八期同值",
    },
    "智谱 AutoClaw 小红书分享活动": {
        "量": "10M Tokens（1,000 积分）· 每人限一次、笔记须保持公开；M11W8 第 5 天 404、M11W9 第 3 天 404、索引 72,494 字节八期同值",
    },
    "Cognition Devin SWE-2.1 限免": {
        "截止说明": "付费档无截止日（官方逐字 free with no end date）；试用档北京 12/9 15:59 转收费；页 742,821 字节（md5 变）、through December 8 仍 2 处；pricing 404 第 9 期",
    },
    "微信小程序云开发送 10 亿 Token": {
        "截止说明": "活动到 12/31；核实日随全页转向 12/19 标签：卡面模型列 hy4-flash / hy4 / DeepSeek V4.1 Flash／1017 + 生图 hy-image-v3.5-preview —— 模型清单未变，活动没变",
    },
    "MiniMax H3-Image 4K 五折（官方页）": {
        "量": "第二版第 31 天仍在架：页 286,301（−814；1660 2 处、2026-11-18 0 命中）；4K 14 处、5 折 4 / 5折 12",
    },
    "腾讯混元 Hy4 flash 开放权重": {
        "量": "220.25B 实测 · 激活 11.3B + 0.43B · 1M · Tencent Hy License｜三仓 32,023 / 4,702 / 3,623（合计 40,348，−2,128）/ likes 676（0）",
    },
    "腾讯混元 Hy4（770B）开放权重": {
        "量": "770B 总参 / 激活 49B + 视觉 1.23B · 1M 上下文 · 78 层｜两仓 14,875 / 2,679（合计 17,554，+621）/ likes 215（+1）",
    },
    "阿里 Qwen4-35B-A3B 开放权重（35B 总参 / 3B 激活 / 1M 上下文）": {
        "量": "Apache-2.0 · 55 个文件 · 33 分片｜403,520 下载（+24,955）/ 10,638 likes（+251）；-FP8 431,939（+44,396）/ 1,157（+18）",
    },
    "Qwen4-35B-A3B 的 GGUF 量化版（unsloth 等）": {
        "量": "4-bit 量化、单文件可跑 · 社区仓 ≥ 200 个变体（limit=200 打满）｜200 条合计 107,442,421（+5,075,719）；unsloth 36,286,946（+1,327,078）",
    },
    "百度文心 Unlimited-SVG 开放权重": {
        "量": "约 0.5B 激活 · 图片转可编辑 SVG · MIT · 单分片 · 20 文件｜52,133 下载（+2,226）/ 3,508 likes（+31）",
    },
    "百度 ERNIE 5.5 Flash Preview 开放权重": {
        "量": "280B 总参 / 14B 激活 · 1M 上下文 · Apache-2.0 · 143 个文件｜三仓 28,190 / 3,023 / 5,478（合计 36,691，+642）/ likes 473（−28）",
    },
    "亚马逊 Ergo 开放权重（1.1T / 55B 激活）": {
        "量": "1.1T 总参 / 55B 激活 / 1M 上下文 · MXFP4 626 GB 起｜三仓 69,969 / 8,628 / 8,193（合计 86,790，+3,090）/ likes 3,536（+1）；另 nvidia/Ergo-NVFP4 299 下载（+89）/ 7 赞（+1）",
    },
    "Thinking Machines Inkling 2 Mini 开放权重": {
        "量": "26.4B 总参 / 3.4B 激活（循环层跑 3 次）· 权重约 20GB｜545,754 下载（+12,528）/ 4,619 likes（+27）；Mini-Base 10,130（+1,894）/ 560（+37）",
    },
    "面壁 MiniCPM5-15B-A2.5B 开放权重（端侧 MoE）": {
        "量": "15B 总参 / 2.5B 激活 · Apache-2.0 · 16 个文件 · 手机与 PC 本地跑｜84,916 下载（+7,607）/ 1,436 likes（−7）；官方 GGUF 仓 314,538（+15,538）",
    },
    "美团 LongCat-2.5（开源 1.6T MoE）": {
        "量": "MIT · 1.6T 总参 / 48B 激活 · 1M 上下文 · 文本+图+视频 · 231 个文件｜4,344 下载（−126）/ 143 likes（0）；同门 LongCat-2.0 1,834（−55）/ 283 likes（0）",
    },
    "DeepSeek V4.1-Flash-1214 开放权重": {
        "量": "MIT · 763.2B 总参（safetensors 实算）· 1M 上下文 · 85 个文件 / 48 分片 · 约 510.3 GB｜HF 90,338 下载（+23,511）/ 3,915 赞（+360）",
        "门槛": "OpenRouter 平台价 $0.034/$0.75（输出 +63%）、6 段 overrides 仍未回填；新切片 1214:tee $0.55/$1.40、1214:batch $0.048/$0.19；官方价目表未变（$0.15/$0.60 闲时）",
    },
    "XingChen-AGI Xing-VL2.0-Decision-20261215 开放权重": {
        "量": "Qwen3.8-27B 底座 · 图像多选决策 · 26.1B 总参 · Apache-2.0 · 52.2 GB｜31 下载（+1）/ 0 赞；README 自报 83.84（12,210 题 / 11 基准）",
    },
    "腾讯 LIVoice-Simul-4B 开放权重": {
        "量": "流式同传 · 6.3B · audio-to-audio · 15.1 GB · 27 文件 · gated: auto｜151 下载（+18）/ 18 赞（+4）",
    },
    "范式 Phai-M1 视频生成开放权重": {
        "量": "LTX-2.x Community License｜12,183 下载（+11）/ 19 赞（+1）；同门 Phai-A1 本期未单独取",
    },
    "Perplexity Hydra 1 Flash 开放权重": {
        "量": "321B MoE（288 专家取 8）· 由 zai-org/GLM-5.3-Flash 经异步 RL · MIT · FP8-GPTQ · 328 GB｜508 下载（+338）/ 161 likes（+92）",
    },
    "Mistral 5 Nano / Flash 开放权重（NemoChonk）": {
        "量": "Nano 95B 总参 / 7B 激活、Flash 422B / 24B 激活 · 1M 上下文 · 多模态 + agentic + reasoning + coding · 与 NVIDIA 联合 · Mistral Ecosystem Open-Weight 5（改版 MIT）｜HF 两仓 6,081（1,561 赞）/ 1,840（588 赞）",
        "门槛": "权重免费下载、API 按量付费（OpenRouter mistral-5-flash $0.084/$0.24、mistral-5-nano $0.042/$0.12，同抓次各降 20%，is_open_weight: false）；未进免费池；仓 created 早于官方公告约 1 天属补登（避坑 443）",
    },
    "Google EmbeddingGemma for Biomedicine 开放权重": {
        "量": "医疗多模态嵌入 · 文本 270M / 图文 440M / 统一 740M（含 300M 音频编码器）· 768 维 · 8192 上下文 · HAI-DEF Terms｜google/embeddinggemma-biomed 407 下载 / 146 赞；LiteRT 8 下载 / 3 赞、GGUF 1,167 下载 / 3 赞",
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
        "名称": "Meta Muse Glimmer 1.5 30B 开放权重",
        "量": "30B dense · BF16 29.8B · Apache-2.0 · 文本 + 图像 + 视频 → 文本 · 1M 上下文（OpenRouter）｜HF 3 下载 / 494 likes；OpenRouter meta/muse-glimmer-1.5 $0.30 / $1.20",
        "截止日": "",
        "截止说明": "无截止日（开放权重；Apache-2.0）",
        "状态": "live",
        "门槛": "HF created 12/10 21:32Z 早于窗口，lastModified 12/18 21:19Z；OpenRouter created 12/19 05:52 北京；同门 meta/muse-glimmer-30b 是另一个 id（本期 $0.13/$0.9 → $0.30/$1.20），不能混",
    },
    {
        "分组": "oss",
        "名称": "Prime Intellect INTELLECT-4 开放权重",
        "量": "284B MoE / 13B 激活 · MIT · 1M 上下文 · 递归语言模型（RLM）· 由 DeepSeek-V4-Flash-Base 后训练｜HF 2 下载 / 25 likes；OpenRouter prime-intellect/intellect-4 与 :free 同 created 12/19 10:07 北京",
        "截止日": "",
        "截止说明": "无截止日（开放权重；MIT）",
        "状态": "live",
        "门槛": "HF created 12/18 04:49Z（窗口内）、safetensors 284.3B、55 文件、vllm；OpenRouter 付费 $0.10/$0.40、:free $0/$0；自报 DeepSWE 58.0（厂商口径、未复现）",
    },
    {
        "分组": "oss",
        "名称": "Nex-AGI Nex-IC 开放权重",
        "量": "半导体 IC 设计多模态 Agent · 约 749B（F8_E4M3）· MIT · 262,144 上下文 · 基座 DeepSeek-V4.1-Flash-1017｜HF 53 下载 / 9 likes；OpenRouter nex-agi/nex-ic $0.60 / $2.40（缓存读 $0.012）",
        "截止日": "",
        "截止说明": "无截止日（开放权重；MIT）",
        "状态": "live",
        "门槛": "HF created 12/14 15:12Z、lastModified 12/17 01:19Z；OpenRouter created 12/17 18:50 北京（早于本期窗口约 11 小时，103 期目录无此 id）→ 本期目录首见 / 补登，不写窗口内发布",
    },
    {
        "分组": "oss",
        "名称": "NVIDIA Nemotron-Labs-Cascade-3-30B-A3B 开放权重",
        "量": "BF16 31.6B · MoE · reasoning / agentic-coding / tool-use · license: other → openmdw-1.1 · 基座 NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16｜HF 0 下载 / 135 likes、31 文件",
        "截止日": "",
        "截止说明": "无截止日（开放权重；openmdw-1.1，须读原文）",
        "状态": "live",
        "门槛": "HF created 12/18 05:31Z（北京 12/18 13:31，窗口内）、lastModified 12/19 00:12Z；本抓次 OpenRouter 全量 479 条无对应 id；downloads 0 是首日读数（避坑 450）",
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

HEAD = "OpenRouter 三格同涨 479/17/14/18；Gemini Helium 上线、Antigravity 免费档 2 模型；HF 首现 7 跌"
assert len(HEAD) <= 80, len(HEAD)
assert "|" not in HEAD
raw = io.open(HP, encoding="utf-8").read()
assert '"104"' not in raw
idx = raw.rindex("\n}")
add = ',\n "104": "' + HEAD + '"'
raw = raw[:idx] + add + raw[idx:]
io.open(HP, "w", encoding="utf-8", newline="\n").write(raw)
d = json.loads(io.open(HP, encoding="utf-8").read())
assert d["104"] == HEAD and len([k for k in d if k.isdigit()]) == 104
print("headline len =", len(HEAD))
