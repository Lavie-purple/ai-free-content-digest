# -*- coding: utf-8 -*-
"""106 期：quick_items.csv 定点更新 + headlines.json 追加 "106"（无新增行）。"""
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
        "量": "17 个零价档（:free 14 条、零价 token 18、prompt=0 18、:batch 91、:tee 17）｜480 条全量：进 1 / 出 0 / 留 479（仅 :tee +1）",
        "截止说明": "无截止日（动态目录；五格中仅 :tee 16→17，同抓次 15 行 pricing 数字变动、1 行仅字段、19 处字段变动）",
        "门槛": "max_price=0 17 = :free 14 + lyria 按次三条；prompt=0 18 再加 openrouter/free；零价 18 个 id 与 :free 14 个逐条不变；新增 thinkingmachines/inkling-2-small:tee（$0.30/$1.00 付费价点）；deepseek-v4.1-flash 输入 $0.05→$0.13（+160.0%）、1214:batch $0.05→$0.045 / $0.15→$0.191；qwen3.5-35b-a3b 回吐 −56.7%",
    },
    "OpenCode 免费模型清单": {
        "量": "11 个唯一 id（2026-12-21 实读）｜页 135,585 字节（+4,804）",
        "截止说明": "无截止日；11 个 -free id 不变，limited time 仍 16；新增可见付费行（Hy4 / MiniMax M3.1 Flash / Nemotron 3.5 Super VL / H3 系列）不进免费档",
    },
    "Google Antigravity 个人免费档": {
        "量": "$0/month · 免费档 2 个模型（Gemini Helium + Gemini Hydrogen）· 第 16 期读数（/pricing 334,815、0、md5 变）",
        "截止说明": "无结束日；/pricing 连续第 7 期 200；免费档段 Models included 2 个、Baseline agent quota refreshed weekly；ag_home 200（229,505、同字节、md5 变）",
        "门槛": "配额仍无数字（第 28 期）；Gemini Helium 9 处、Gemini Hydrogen 7 处、Models included 6 处、$19.99 1 处；Gemini 4 Hydrogen 0 命中；同字节 + md5 变只说明文件换过",
    },
    "腾讯混元 Hy4 flash（WorkBuddy 内限免）": {
        "量": "WorkBuddy 客户端内限免（原价 输入 0.5 元 / 输出 2 元 每百万 token）｜三仓 29,982 / 4,074 / 3,276（合计 37,332，−1,704）/ likes 677（0），三仓连续第 3 期齐跌",
    },
    "中国电信 Xing4.1-Preview 开放权重": {
        "量": "285B 总参 / 17B 激活 · 1M 上下文 · Apache-2.0 · 59 个文件｜20,352 下载（+108）/ 1,287 likes（0）；AIHOT 12/21 页 55 项 / ¥811",
    },
    "电信星辰 MaaS 领 10 亿 Token": {
        "截止说明": "12/15 23:59 期满已结束（已过 6 天）；AIHOT 12/21 页 55 项（−1）/ ¥811（+2）、卡册 55",
    },
    "fal 上线阿里 HappyWan（登录送 2 段）": {
        "量": "免费 2 段 480p（launch week 起 12/7，仅 fal Agent 内）｜付费计划 12/21 前入：Starter 5 / Standard 15 / Pro 100 / Max 250 段 720p，用至 1/31｜第 14 次复核仍在、页 530,680 字节（+1、md5 变、文本不变）",
        "截止日": "2026-12-21",
        "截止说明": "12/21 领取截止（官方页 by December 21，当天、距今 0 天）；250 段 720p 按 by December 21；2 段仍在（第 14 次复核）",
        "状态": "live",
    },
    "Qoder 国际版 / 国内版 MiniMax M4 每日限免": {
        "截止说明": "12/12 24:00（北京）已结束，过 8 天 18 小时 7 分；两版活动页 299,595 / 290,506 字节（与 105 同字节、md5 同值、未摘页；可见文本不变）",
    },
    "智谱 AutoClaw 国内站 M11W4 每周福利（100M Tokens）": {
        "截止说明": "11/29 23:59 已收口（已过 22 天）；M11W8 第 7 天 404、M11W9 第 5 天 404；索引 72,494 字节十期同值（md5 同）",
    },
    "智谱 AutoClaw 小红书分享活动": {
        "量": "10M Tokens（1,000 积分）· 每人限一次、笔记须保持公开；M11W8 第 7 天 404、M11W9 第 5 天 404、索引 72,494 字节十期同值",
    },
    "Cognition Devin SWE-2.1 限免": {
        "截止说明": "付费档无截止日（官方逐字 free with no end date）；试用档北京 12/9 15:59 转收费；页 742,821 字节（+6）、through December 8 仍 2 处、no end date 6 处；pricing 404 第 11 期",
    },
    "微信小程序云开发送 10 亿 Token": {
        "截止说明": "活动到 12/31（距今 10 天）；核实日随全页转向 12/21 标签：卡面模型列 hy4-flash / hy4 / DeepSeek V4.1 Flash／1017 + 生图 hy-image-v3.5-preview —— 模型清单未变，活动没变",
    },
    "MiniMax H3-Image 4K 五折（官方页）": {
        "量": "第二版第 33 天仍在架：页 286,301（0、md5 变；1660 2 处、2026-11-18 0 命中）；4K 14 处、5 折 4 / 5折 12",
    },
    "腾讯混元 Hy4 flash 开放权重": {
        "量": "220.25B 实测 · 激活 11.3B + 0.43B · 1M · Tencent Hy License｜三仓 29,982 / 4,074 / 3,276（合计 37,332，−1,704）/ likes 677（0）",
    },
    "腾讯混元 Hy4（770B）开放权重": {
        "量": "770B 总参 / 激活 49B + 视觉 1.23B · 1M 上下文 · 78 层｜两仓 14,971 / 2,192（合计 17,163，−984）/ likes 216（0）；全族五仓合计 54,495（−2,688）",
    },
    "阿里 Qwen4-35B-A3B 开放权重（35B 总参 / 3B 激活 / 1M 上下文）": {
        "量": "Apache-2.0 · 55 个文件 · 33 分片｜439,362 下载（+15,379）/ 10,981 likes（+210）；-FP8 449,286（+7,566）/ 1,135（+2）",
    },
    "Qwen4-35B-A3B 的 GGUF 量化版（unsloth 等）": {
        "量": "4-bit 量化、单文件可跑 · 社区仓 ≥ 200 个变体（limit=200 打满）｜200 条合计 122,226,780（+9,678,855）；unsloth 40,032,138（+2,392,809，91.1×）",
    },
    "百度文心 Unlimited-SVG 开放权重": {
        "量": "约 0.5B 激活 · 图片转可编辑 SVG · MIT · 单分片 · 20 文件｜57,131 下载（+2,266）/ 3,542 likes（+30）",
    },
    "百度 ERNIE 5.5 Flash Preview 开放权重": {
        "量": "280B 总参 / 14B 激活 · 1M 上下文 · Apache-2.0 · 143 个文件｜三仓 29,045 / 3,182 / 6,067（合计 38,294，+819）/ likes 475（+2）",
    },
    "亚马逊 Ergo 开放权重（1.1T / 55B 激活）": {
        "量": "1.1T 总参 / 55B 激活 / 1M 上下文 · MXFP4 626 GB 起｜三仓 75,242 / 9,207 / 8,505（合计 92,954，+2,223）/ likes 3,586（+34）；另 nvidia/Ergo-NVFP4 495 下载（+110）/ 7 赞（0）",
    },
    "Thinking Machines Inkling 2 Mini 开放权重": {
        "量": "26.4B 总参 / 3.4B 激活（循环层跑 3 次）· 权重约 20GB｜572,291 下载（+11,051）/ 4,699 likes（+39，详情口径）；Mini-Base 12,918（+1,219）/ 639（+45，详情口径）",
    },
    "面壁 MiniCPM5-15B-A2.5B 开放权重（端侧 MoE）": {
        "量": "15B 总参 / 2.5B 激活 · Apache-2.0 · 16 个文件 · 手机与 PC 本地跑｜112,009 下载（+18,250）/ 1,411 likes（+9）；官方 GGUF 仓 345,750（+18,071）/ 433（+4）",
    },
    "美团 LongCat-2.5（开源 1.6T MoE）": {
        "量": "MIT · 1.6T 总参 / 48B 激活 · 1M 上下文 · 文本+图+视频 · 231 个文件｜4,264 下载（−49）/ 144 likes（0）；同门 LongCat-2.0 1,780（−15）/ 284 likes（0）",
    },
    "DeepSeek V4.1-Flash-1214 开放权重": {
        "量": "MIT · 763.2B 总参（safetensors 实算）· 1M 上下文 · 85 个文件 / 48 分片 · 约 510.3 GB｜HF 121,760 下载（+11,340）/ 4,404 赞（+289）",
        "门槛": "OpenRouter 平台价 $0.034/$0.60（未动）、6 段 overrides 仍未回填；1214:batch $0.05→$0.045 / $0.15→$0.191（缓存读 $0→$0.002）；1214:tee $0.55/$1.40 未动；官方价目表未变",
    },
    "XingChen-AGI Xing-VL2.0-Decision-20261215 开放权重": {
        "量": "Qwen3.8-27B 底座 · 图像多选决策 · 26.1B 总参 · Apache-2.0 · 52.2 GB｜34 下载（+1）/ 0 赞；README 自报 83.84（自报口径）",
    },
    "腾讯 LIVoice-Simul-4B 开放权重": {
        "量": "流式同传 · 6.3B · audio-to-audio · 15.1 GB · 27 文件 · gated: auto｜211 下载（+46）/ 22 赞（+1）",
    },
    "范式 Phai-M1 视频生成开放权重": {
        "量": "LTX-2.x Community License｜12,429 下载（+169）/ 19 赞（0）；同门 Phai-A1 本期未单独取",
    },
    "Perplexity Hydra 1 Flash 开放权重": {
        "量": "321B MoE（288 专家取 8）· 由 zai-org/GLM-5.3-Flash 经异步 RL · MIT · FP8-GPTQ · 328 GB｜1,089 下载（+227）/ 246 likes（+40）",
    },
    "Mistral 5 Nano / Flash 开放权重（NemoChonk）": {
        "量": "Nano 95B 总参 / 7B 激活、Flash 422B / 24B 激活 · 1M 上下文 · 多模态 + agentic + reasoning + coding · 与 NVIDIA 联合 · Mistral Ecosystem Open-Weight 5（改版 MIT）｜HF 两仓 20,465（2,064 赞、lastModified 12/21 09:41Z 窗口内）/ 5,548（769 赞）",
    },
    "Google EmbeddingGemma for Biomedicine 开放权重": {
        "量": "医疗多模态嵌入 · 文本 270M / 图文 440M / 统一 740M（含 300M 音频编码器）· 768 维 · 8192 上下文 · HAI-DEF Terms｜google/embeddinggemma-biomed 1,588 下载（+455）/ 229 赞（+40）；LiteRT 36（+24）/ 4 赞、GGUF 3,044（+400）/ 3 赞",
    },
    "Meta Muse Glimmer 1.5 30B 开放权重": {
        "量": "30B dense · BF16 29.8B · Apache-2.0 · 文本 + 图像 + 视频 → 文本 · 1M 上下文（OpenRouter）｜HF 14,907 下载（+10,262）/ 1,190 likes（+343）；同族 8 仓合计 702,182（GGUF 600,942 / 295）；OpenRouter $0.30 / $1.20",
    },
    "Prime Intellect INTELLECT-4 开放权重": {
        "量": "284B MoE / 13B 激活 · MIT · 1M 上下文 · 递归语言模型（RLM）· 由 DeepSeek-V4-Flash-Base 后训练｜HF 593 下载（+530）/ 125 likes（+56）；INTELLECT-4-BF16 192（+190）/ 1；OpenRouter 付费 $0.10/$0.40、:free $0/$0",
    },
    "Nex-AGI Nex-IC 开放权重": {
        "量": "半导体 IC 设计多模态 Agent · 约 749B（F8_E4M3）· MIT · 262,144 上下文 · 基座 DeepSeek-V4.1-Flash-1017｜HF 210 下载（+117）/ 10 likes（0）；Nex-IC-Flash 107（+60）/ 10；OpenRouter $0.60 / $2.40（缓存读 $0.012）",
    },
    "NVIDIA Nemotron-Labs-Cascade-3-30B-A3B 开放权重": {
        "量": "BF16 31.6B · MoE · reasoning / agentic-coding / tool-use · license: other → openmdw-1.1 · 基座 NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16｜HF 4,868 下载（+3,476）/ 554 likes（+276）、31 文件",
    },
    "OpenAI Skydive 假期促销": {
        "门槛": "每周 60 分钟、Default 速度；无需报名/购买；Pro 100/200/500 与 Business Premium 本来就有；未升级者到期失去访问、剩余分钟不保留；macOS 26+ / Windows；第 2 天条款未改（帮助页相对时间 8 minutes ago → yesterday）",
    },
}

hit = set()
for r in rows:
    if r["名称"] in UPD:
        hit.add(r["名称"])
        for k, v in UPD[r["名称"]].items():
            r[k] = v
assert hit == set(UPD), (set(UPD) - hit, hit - set(UPD))

with io.open(QP, "w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=fields, quoting=csv.QUOTE_MINIMAL, lineterminator="\n")
    w.writeheader()
    for r in rows:
        w.writerow({k: r.get(k, "") for k in fields})
print("quick_items =", len(rows), "行")

HEAD = "OpenRouter 480 仅 :tee +1、15 行调价：v4.1-flash 输入 +160%；HF +129,825、Hy4 五仓齐跌"
assert len(HEAD) <= 80, len(HEAD)
assert "|" not in HEAD
raw = io.open(HP, encoding="utf-8").read()
assert '"106"' not in raw
idx = raw.rindex("\n}")
add = ',\n "106": "' + HEAD + '"'
raw = raw[:idx] + add + raw[idx:]
io.open(HP, "w", encoding="utf-8", newline="\n").write(raw)
d = json.loads(io.open(HP, encoding="utf-8").read())
assert d["106"] == HEAD and len([k for k in d if k.isdigit()]) == 106
print("headline len =", len(HEAD))
