# -*- coding: utf-8 -*-
"""105 期：quick_items.csv 定点点改 + 追加 1 行（OpenAI Skydive 假期促销）+ headlines.json 追加 "105"。"""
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
        "量": "17 个零价档（:free 14 条、零价 token 17、prompt=0 18、:batch 91、:tee 16）｜479 条全量：进 0 / 出 0 / 留 479（五格全平）",
        "截止说明": "无截止日（动态目录；五格全平，同抓次 7 行 pricing 数字变动、10 处字段变动）",
        "门槛": "max_price=0 17 = :free 14 + lyria 按次三条；prompt=0 18 再加 openrouter/free；零价 18 个 id 与 :free 14 个逐条不变；1214 输出 $0.75→$0.60、1017 输出 $0.40→$0.294、gemma-3-27b-it $0.16→$0.45、kimi-k2.5 +20%、qwen3.5-35b-a3b 输入 +130.8%",
    },
    "OpenCode 免费模型清单": {
        "量": "11 个唯一 id（2026-12-20 实读）｜页 130,781 字节（0、md5 同值）",
        "截止说明": "无截止日；11 个 -free id 不变，limited time 仍 16；整页逐字节未变（md5 同）",
        "门槛": "免费段没有变；Free models 文案仍 DeepSeek V4.1 Flash 1214 Free；新增可见付费/临时行不进免费档（与 104 期同）",
    },
    "Google Antigravity 个人免费档": {
        "量": "$0/month · 免费档 2 个模型（Gemini Helium + Gemini Hydrogen）· 第 15 期读数（/pricing 334,815、+125,621）",
        "截止说明": "无结束日；/pricing 连续第 6 期 200；免费档段 Models included 2 个、Baseline agent quota refreshed weekly；ag_home 恢复 200（229,505）",
        "门槛": "配额仍无数字（第 27 期）；Gemini Helium 9 处、Gemini Hydrogen 7 处、Models included 6 处；$19.99 首次可读（Google AI Pro $19.99/month）；页头横幅 New Gemini Helium 未在一手页核到（105 期纠错）",
    },
    "中国电信 Xing4.1-Preview 开放权重": {
        "量": "285B 总参 / 17B 激活 · 1M 上下文 · Apache-2.0 · 59 个文件｜20,244 下载（+56）/ 1,287 likes（0）；AIHOT 12/20 页 56 项 / ¥809",
        "门槛": "BF16 约 573GB；官方 MaaS 页仍未核到（第 8 期缺口）；权重 Apache-2.0 不随活动收回",
    },
    "电信星辰 MaaS 领 10 亿 Token": {
        "截止说明": "12/15 23:59 期满已结束（已过 5 天）；AIHOT 12/20 页 56 项（0）/ ¥809（0）、卡册 56",
        "门槛": "12/15 三张到期卡已不在页；官方 MaaS 页仍未核到（第 8 期缺口）",
    },
    "fal 上线阿里 HappyWan（登录送 2 段）": {
        "量": "免费 2 段 480p（launch week 起 12/7，仅 fal Agent 内）｜付费计划 12/21 前入：Starter 5 / Standard 15 / Pro 100 / Max 250 段 720p，用至 1/31｜第 13 次复核仍在、页 530,679 字节（0、md5 变）",
        "截止日": "2026-12-21",
        "截止说明": "12/21 领取截止（官方改文案，距 12/20 1 天）；250 段 720p 按 by December 21；2 段仍在（第 13 次复核）",
        "状态": "live",
    },
    "Qoder 国际版 / 国内版 MiniMax M4 每日限免": {
        "截止说明": "12/12 24:00（北京）已结束，过 7 天 18 小时 7 分；两版活动页 299,595 / 290,506 字节（.com −567,648、.cn −43、均未摘页；可见文本不变）",
    },
    "智谱 AutoClaw 国内站 M11W4 每周福利（100M Tokens）": {
        "截止说明": "11/29 23:59 已收口（已过 21 天）；M11W8 第 6 天 404、M11W9 第 4 天 404；索引 72,494 字节九期同值（md5 同）",
    },
    "智谱 AutoClaw 小红书分享活动": {
        "量": "10M Tokens（1,000 积分）· 每人限一次、笔记须保持公开；M11W8 第 6 天 404、M11W9 第 4 天 404、索引 72,494 字节九期同值",
    },
    "Cognition Devin SWE-2.1 限免": {
        "截止说明": "付费档无截止日（官方逐字 free with no end date）；试用档北京 12/9 15:59 转收费；页 742,815 字节（−6）、through December 8 仍 2 处、no end date 6 处；pricing 404 第 10 期",
    },
    "微信小程序云开发送 10 亿 Token": {
        "截止说明": "活动到 12/31；核实日随全页转向 12/20 标签：卡面模型列 hy4-flash / hy4 / DeepSeek V4.1 Flash／1017 + 生图 hy-image-v3.5-preview —— 模型清单未变，活动没变",
    },
    "MiniMax H3-Image 4K 五折（官方页）": {
        "量": "第二版第 32 天仍在架：页 286,301（0、md5 变；1660 2 处、2026-11-18 0 命中）；4K 14 处、5 折 4 / 5折 12",
    },
    "腾讯混元 Hy4 flash 开放权重": {
        "量": "220.25B 实测 · 激活 11.3B + 0.43B · 1M · Tencent Hy License｜三仓 31,115 / 4,470 / 3,451（合计 39,036，−1,312）/ likes 677（+1）",
    },
    "腾讯混元 Hy4（770B）开放权重": {
        "量": "770B 总参 / 激活 49B + 视觉 1.23B · 1M 上下文 · 78 层｜两仓 15,430 / 2,717（合计 18,147，+593）/ likes 216（+1）",
    },
    "阿里 Qwen4-35B-A3B 开放权重（35B 总参 / 3B 激活 / 1M 上下文）": {
        "量": "Apache-2.0 · 55 个文件 · 33 分片｜423,983 下载（+20,463）/ 10,771 likes（+133）；-FP8 441,720（+9,781）/ 1,133（−24）",
    },
    "Qwen4-35B-A3B 的 GGUF 量化版（unsloth 等）": {
        "量": "4-bit 量化、单文件可跑 · 社区仓 ≥ 200 个变体（limit=200 打满）｜200 条合计 112,547,925（+5,105,504）；unsloth 37,639,329（+1,352,383，88.8×）",
    },
    "百度文心 Unlimited-SVG 开放权重": {
        "量": "约 0.5B 激活 · 图片转可编辑 SVG · MIT · 单分片 · 20 文件｜54,865 下载（+2,732）/ 3,512 likes（+4）",
    },
    "百度 ERNIE 5.5 Flash Preview 开放权重": {
        "量": "280B 总参 / 14B 激活 · 1M 上下文 · Apache-2.0 · 143 个文件｜三仓 28,677 / 3,112 / 5,686（合计 37,475，+784）/ likes 473（0）",
    },
    "亚马逊 Ergo 开放权重（1.1T / 55B 激活）": {
        "量": "1.1T 总参 / 55B 激活 / 1M 上下文 · MXFP4 626 GB 起｜三仓 73,533 / 8,852 / 8,346（合计 90,731，+3,941）/ likes 3,552（+16）；另 nvidia/Ergo-NVFP4 385 下载（+86）/ 7 赞（0）",
    },
    "Thinking Machines Inkling 2 Mini 开放权重": {
        "量": "26.4B 总参 / 3.4B 激活（循环层跑 3 次）· 权重约 20GB｜561,240 下载（+15,486）/ 4,660 likes（+41，详情口径）；Mini-Base 11,699（+1,569）/ 594（+34，详情口径）",
    },
    "面壁 MiniCPM5-15B-A2.5B 开放权重（端侧 MoE）": {
        "量": "15B 总参 / 2.5B 激活 · Apache-2.0 · 16 个文件 · 手机与 PC 本地跑｜93,759 下载（+8,843）/ 1,402 likes（−34）；官方 GGUF 仓 327,679（+13,141）/ 429（−10）",
    },
    "美团 LongCat-2.5（开源 1.6T MoE）": {
        "量": "MIT · 1.6T 总参 / 48B 激活 · 1M 上下文 · 文本+图+视频 · 231 个文件｜4,313 下载（−31）/ 144 likes（+1）；同门 LongCat-2.0 1,795（−39）/ 284 likes（+1）",
    },
    "DeepSeek V4.1-Flash-1214 开放权重": {
        "量": "MIT · 763.2B 总参（safetensors 实算）· 1M 上下文 · 85 个文件 / 48 分片 · 约 510.3 GB｜HF 110,420 下载（+20,082）/ 4,115 赞（+200）",
        "门槛": "OpenRouter 平台价 $0.034/$0.60（输出 −20.0%）、6 段 overrides 仍未回填；1214:batch $0.048→$0.05 / $0.19→$0.15（缓存读归零）；1214:tee $0.55/$1.40 未动；官方价目表未变",
    },
    "XingChen-AGI Xing-VL2.0-Decision-20261215 开放权重": {
        "量": "Qwen3.8-27B 底座 · 图像多选决策 · 26.1B 总参 · Apache-2.0 · 52.2 GB｜33 下载（+2）/ 0 赞；README 自报 83.84（12,210 题 / 11 基准）",
    },
    "腾讯 LIVoice-Simul-4B 开放权重": {
        "量": "流式同传 · 6.3B · audio-to-audio · 15.1 GB · 27 文件 · gated: auto｜165 下载（+14）/ 21 赞（+3）",
    },
    "范式 Phai-M1 视频生成开放权重": {
        "量": "LTX-2.x Community License｜12,260 下载（+77）/ 19 赞（0）；同门 Phai-A1 本期未单独取",
    },
    "Perplexity Hydra 1 Flash 开放权重": {
        "量": "321B MoE（288 专家取 8）· 由 zai-org/GLM-5.3-Flash 经异步 RL · MIT · FP8-GPTQ · 328 GB｜862 下载（+354）/ 206 likes（+45）",
    },
    "Mistral 5 Nano / Flash 开放权重（NemoChonk）": {
        "量": "Nano 95B 总参 / 7B 激活、Flash 422B / 24B 激活 · 1M 上下文 · 多模态 + agentic + reasoning + coding · 与 NVIDIA 联合 · Mistral Ecosystem Open-Weight 5（改版 MIT）｜HF 两仓 15,516（1,800 赞）/ 4,434（669 赞）",
        "门槛": "权重免费下载、API 按量付费（OpenRouter mistral-5-flash $0.084/$0.24、mistral-5-nano $0.042/$0.12 本期未再动，is_open_weight: false）；未进免费池；仓 created 早于官方公告约 1 天属补登（避坑 443）",
    },
    "Google EmbeddingGemma for Biomedicine 开放权重": {
        "量": "医疗多模态嵌入 · 文本 270M / 图文 440M / 统一 740M（含 300M 音频编码器）· 768 维 · 8192 上下文 · HAI-DEF Terms｜google/embeddinggemma-biomed 1,133 下载（+726）/ 189 赞（+43）；LiteRT 12（+4）/ 3 赞、GGUF 2,644（+1,477）/ 3 赞",
    },
    "Meta Muse Glimmer 1.5 30B 开放权重": {
        "量": "30B dense · BF16 29.8B · Apache-2.0 · 文本 + 图像 + 视频 → 文本 · 1M 上下文（OpenRouter）｜HF 4,645 下载（+4,642）/ 847 likes（+353）；同族 8 仓合计 187,491；OpenRouter $0.30 / $1.20",
    },
    "Prime Intellect INTELLECT-4 开放权重": {
        "量": "284B MoE / 13B 激活 · MIT · 1M 上下文 · 递归语言模型（RLM）· 由 DeepSeek-V4-Flash-Base 后训练｜HF 63 下载（+61）/ 69 likes（+44）；OpenRouter 付费 $0.10/$0.40、:free $0/$0",
    },
    "Nex-AGI Nex-IC 开放权重": {
        "量": "半导体 IC 设计多模态 Agent · 约 749B（F8_E4M3）· MIT · 262,144 上下文 · 基座 DeepSeek-V4.1-Flash-1017｜HF 93 下载（+40）/ 10 likes（+1）；OpenRouter $0.60 / $2.40（缓存读 $0.012）",
    },
    "NVIDIA Nemotron-Labs-Cascade-3-30B-A3B 开放权重": {
        "量": "BF16 31.6B · MoE · reasoning / agentic-coding / tool-use · license: other → openmdw-1.1 · 基座 NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16｜HF 1,392 下载（+1,392）/ 278 likes（+143）、31 文件",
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
        "分组": "cloud",
        "名称": "OpenAI Skydive 假期促销",
        "量": "ChatGPT Plus（EEA/英国/瑞士以外）· ChatGPT Business 标准席 · 每周最多 60 分钟 Default 速度 · 自动灰度｜促销期至 2027-01-02 10:00 PT（北京 1/3 02:00）",
        "截止日": "2027-01-03",
        "截止说明": "2027-01-02 10:00 PT（官方帮助中心逐字 until January 2, 2027, at 10 a.m. PT）",
        "状态": "live",
        "门槛": "每周 60 分钟、Default 速度；无需报名/购买；Pro 100/200/500 与 Business Premium 本来就有；未升级者到期失去访问、剩余分钟不保留；macOS 26+ / Windows；性能数字为 OpenAI 自报",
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

HEAD = "OpenRouter 479 五格全平、7 行调价：1214 输出 −20%；HF +139,263 仍 7 跌；Skydive 免费 60 分钟/周"
assert len(HEAD) <= 80, len(HEAD)
assert "|" not in HEAD
raw = io.open(HP, encoding="utf-8").read()
assert '"105"' not in raw
idx = raw.rindex("\n}")
add = ',\n "105": "' + HEAD + '"'
raw = raw[:idx] + add + raw[idx:]
io.open(HP, "w", encoding="utf-8", newline="\n").write(raw)
d = json.loads(io.open(HP, encoding="utf-8").read())
assert d["105"] == HEAD and len([k for k in d if k.isdigit()]) == 105
print("headline len =", len(HEAD))
