# -*- coding: utf-8 -*-
"""107 期：quick_items.csv 定点更新 + 新增 3 行 + headlines.json 追加 "107"。"""
import csv
import io
import json

WS = "C:/Users/lavie/WorkBuddy/automation-2026-09-14-00-49-15/"
QP = WS + ".workbuddy/data/quick_items.csv"
HP = WS + ".workbuddy/data/headlines.json"

rows = list(csv.DictReader(io.open(QP, encoding="utf-8-sig")))
fields = ["分组", "名称", "量", "截止日", "截止说明", "状态", "门槛"]
assert len(rows) == 142, len(rows)

UPD = {
    "OpenRouter 免费档": {
        "量": "17 个零价档（:free 14 条、零价 token 18、prompt=0 18、:batch 91、:tee 21）｜488 条全量：进 8 / 出 0 / 留 480（:tee +4）",
        "截止说明": "无截止日（动态目录；五格中仅 :tee 17→21，同抓次 11 行 pricing 数字变动、0 行仅字段、3 处非价格字段）",
        "门槛": "max_price=0 17 = :free 14 + lyria 按次三条；prompt=0 18 再加 openrouter/free；零价 18 个 id 与 :free 14 个逐条不变；新增 anthropic/claude-opus-5.6、claude-sonnet-5.6、openai/gpt-6.2-cyber、subquadratic/subq-savant-1.5 与 4 条 :tee；1214 输出 $0.60→$0.46（−23.3%）、glm-5.3-flash 输入 +161.9% / 输出 +226.1%、gpt-oss-120b 输入 +143.2%、gemma-3-4b-it 输入 −20.0% / 输出 −50.0%",
    },
    "OpenCode 免费模型清单": {
        "量": "11 个唯一 id（2026-12-22 实读）｜页 136,109 字节（+524）",
        "截止说明": "无截止日；11 个 -free id 不变，limited time 仍 16；新增两条可见付费行 claude-opus-5-6 / claude-sonnet-5-6（不进免费段）",
        "门槛": "免费段没有变；Free models 文案仍 DeepSeek V4.1 Flash 1214 Free；增量来自两条付费行（与 106 期同）",
    },
    "Google Antigravity 个人免费档": {
        "量": "$0/month · 免费档 2 个模型（Gemini Helium + Gemini Hydrogen）· 第 17 期读数（/pricing 345,119、+10,304、md5 变）",
        "截止说明": "无结束日；/pricing 连续第 8 期 200；免费档段 Models included 2 个、Baseline agent quota refreshed weekly；ag_home 本期 000",
        "门槛": "配额仍无数字（第 29 期）；Gemini Helium 7 处、Gemini Hydrogen 7 处、Models included 6 处、$19.99 1 处；Gemini 4 Hydrogen 0 命中；新增 Antigravity Mobile / Google Play / Download app",
    },
    "腾讯混元 Hy4 flash（WorkBuddy 内限免）": {
        "量": "WorkBuddy 客户端内限免（原价 输入 0.5 元 / 输出 2 元 每百万 token）｜三仓 29,504 / 4,074 / 3,276（合计 36,854，−478）/ likes 679（+2），一跌两平、主仓点赞 +2",
    },
    "中国电信 Xing4.1-Preview 开放权重": {
        "量": "285B 总参 / 17B 激活 · 1M 上下文 · Apache-2.0 · 59 个文件｜20,352 下载（0）/ 1,287 likes（0）；AIHOT 12/22 页 55 项 / ¥811",
        "门槛": "BF16 约 573GB；官方 MaaS 页仍未核到（第 9 期缺口）；权重 Apache-2.0 不随活动收回",
    },
    "电信星辰 MaaS 领 10 亿 Token": {
        "截止说明": "12/15 23:59 期满已结束（已过 7 天）；AIHOT 12/22 页 55 项（0）/ ¥811（0）、卡册 55",
        "门槛": "12/15 三张到期卡仍不在页；官方 MaaS 页仍未核到（第 9 期缺口）",
    },
    "fal 上线阿里 HappyWan（登录送 2 段）": {
        "量": "免费 2 段 480p（launch week 起 12/7，仅 fal Agent 内）｜付费计划 12/21 前入：Starter 5 / Standard 15 / Pro 100 / Max 250 段 720p，用至 1/31｜第 15 次复核仍在、页 531,871 字节（+1,191、md5 变；Happy Wan → HappyWan、新增 Muse Video 2）",
        "截止说明": "12/21 领取截止（官方页 by December 21，已过 1 天、文案未撤）；250 段 720p 按 by December 21；2 段仍在（第 15 次复核）",
    },
    "Qoder 国际版 / 国内版 MiniMax M4 每日限免": {
        "截止说明": "12/12 24:00（北京）已结束，过 9 天 18 小时 7 分；两版活动页 299,595 / 290,506 字节（与 106 同字节、md5 同值、未摘页；可见文本不变）",
    },
    "智谱 AutoClaw 国内站 M11W4 每周福利（100M Tokens）": {
        "截止说明": "11/29 23:59 已收口（已过 23 天）；M11W8 第 2 天 404；索引 72,494 字节五期同值（md5 同）；M11W5 404 第 25 期",
    },
    "智谱 AutoClaw 小红书分享活动": {
        "量": "10M Tokens（1,000 积分）· 每人限一次、笔记须保持公开；M11W8 第 8 天 404、M11W9 第 6 天 404、索引 72,494 字节十一期同值",
    },
    "Cognition Devin SWE-2.1 限免": {
        "截止说明": "付费档无截止日（官方逐字 free with no end date）；试用档北京 12/9 15:59 转收费（已过 13 天）；页 692,218 字节（−50,603）、through December 8 仍 2 处、no end date 6 处；pricing 404 第 12 期",
    },
    "微信小程序云开发送 10 亿 Token": {
        "截止说明": "活动到 12/31（距今 9 天）；核实日随全页转向 12/22 标签：卡面模型列 hy4-flash / hy4 / DeepSeek V4.1 Flash／1017 + 生图 hy-image-v3.5-preview —— 模型清单未变，活动没变",
    },
    "MiniMax H3-Image 4K 五折（官方页）": {
        "量": "第二版第 34 天仍在架：页 286,303（+2、md5 变；1660 2 处、2026-11-18 0 命中）；4K 14 处、5 折 4 / 5折 12",
    },
    "腾讯混元 Hy4 flash 开放权重": {
        "量": "220.25B 实测 · 激活 11.3B + 0.43B · 1M · Tencent Hy License｜三仓 29,504 / 4,074 / 3,276（合计 36,854，−478）/ likes 679（+2）；全族五仓合计 54,110（−385）",
    },
    "腾讯混元 Hy4（770B）开放权重": {
        "量": "770B 总参 / 激活 49B + 视觉 1.23B · 1M 上下文 · 78 层｜两仓 15,064 / 2,192（合计 17,256，+93）/ likes 215（−1）；全族五仓合计 54,110（−385）",
    },
    "阿里 Qwen4-35B-A3B 开放权重（35B 总参 / 3B 激活 / 1M 上下文）": {
        "量": "Apache-2.0 · 55 个文件 · 33 分片｜455,790 下载（+16,428）/ 11,152 likes（+171）；-FP8 456,751（+7,465）/ 1,145（+10）",
    },
    "Qwen4-35B-A3B 的 GGUF 量化版（unsloth 等）": {
        "量": "4-bit 量化、单文件可跑 · 社区仓 ≥ 200 个变体（limit=200 打满）｜200 条合计 122,154,023（−72,757，首次下降）；unsloth 40,032,138（0，87.8×）",
        "门槛": "合计下降来自出榜 21 仓带走 −415,517（共同 +18,884、新进 +323,876）；unsloth 单仓持平不是跌",
    },
    "百度文心 Unlimited-SVG 开放权重": {
        "量": "约 0.5B 激活 · 图片转可编辑 SVG · MIT · 单分片 · 20 文件｜59,313 下载（+2,182）/ 3,582 likes（+40）",
    },
    "百度 ERNIE 5.5 Flash Preview 开放权重": {
        "量": "280B 总参 / 14B 激活 · 1M 上下文 · Apache-2.0 · 143 个文件｜三仓 29,429 / 3,248 / 6,067（合计 38,744，+450）/ likes 477（+2）",
    },
    "亚马逊 Ergo 开放权重（1.1T / 55B 激活）": {
        "量": "1.1T 总参 / 55B 激活 / 1M 上下文 · MXFP4 626 GB 起｜三仓 76,954 / 9,207 / 8,505（合计 94,666，+1,712）/ likes 3,621（+35）；另 nvidia/Ergo-NVFP4 495 下载（0）/ 8 赞（+1）",
    },
    "Thinking Machines Inkling 2 Mini 开放权重": {
        "量": "26.4B 总参 / 3.4B 激活（循环层跑 3 次）· 权重约 20GB｜568,938 下载（−3,353）/ 4,745 likes（+46，详情口径）；Mini-Base 12,918（0）/ 669（+30，详情口径）",
    },
    "面壁 MiniCPM5-15B-A2.5B 开放权重（端侧 MoE）": {
        "量": "15B 总参 / 2.5B 激活 · Apache-2.0 · 16 个文件 · 手机与 PC 本地跑｜112,009 下载（0）/ 1,412 likes（+1）；官方 GGUF 仓 358,249（+12,499）/ 434（+1）",
    },
    "美团 LongCat-2.5（开源 1.6T MoE）": {
        "量": "MIT · 1.6T 总参 / 48B 激活 · 1M 上下文 · 文本+图+视频 · 231 个文件｜4,264 下载（0）/ 145 likes（+1）；同门 LongCat-2.0 1,780（0）/ 284 likes（0）",
    },
    "DeepSeek V4.1-Flash-1214 开放权重": {
        "量": "MIT · 763.2B 总参（safetensors 实算）· 1M 上下文 · 85 个文件 / 48 分片 · 约 510.3 GB｜HF 134,345 下载（+22,585）/ 4,586 赞（+182）",
        "门槛": "OpenRouter 平台价输出 $0.60→$0.46（−23.3%）、缓存读 $0.0165→$0.009、输入 $0.034 未动；1214:batch 输出 $0.191→$0.182；1214:tee $0.55/$1.40 未动；官方价目表未变（闲时 $0.15/$0.6、峰时 $0.3/$1.2）",
    },
    "XingChen-AGI Xing-VL2.0-Decision-20261215 开放权重": {
        "量": "Qwen3.8-27B 底座 · 图像多选决策 · 26.1B 总参 · Apache-2.0 · 52.2 GB｜34 下载（0）/ 0 赞；README 自报 83.84（自报口径）",
    },
    "腾讯 LIVoice-Simul-4B 开放权重": {
        "量": "流式同传 · 6.3B · audio-to-audio · 15.1 GB · 27 文件 · gated: auto｜238 下载（+27）/ 23 赞（+1）",
    },
    "范式 Phai-M1 视频生成开放权重": {
        "量": "LTX-2.x Community License｜12,429 下载（0）/ 19 赞（0）；同门 Phai-A1 本期未单独取",
    },
    "Perplexity Hydra 1 Flash 开放权重": {
        "量": "321B MoE（288 专家取 8）· 由 zai-org/GLM-5.3-Flash 经异步 RL · MIT · FP8-GPTQ · 328 GB｜1,348 下载（+259）/ 284 likes（+38）",
    },
    "Mistral 5 Nano / Flash 开放权重（NemoChonk）": {
        "量": "Nano 95B 总参 / 7B 激活、Flash 422B / 24B 激活 · 1M 上下文 · 多模态 + agentic + reasoning + coding · 与 NVIDIA 联合 · Mistral Ecosystem Open-Weight 5（改版 MIT）｜HF 两仓 24,547（2,274 赞、lastModified 12/21 09:41Z 窗口外）/ 6,537（829 赞）",
    },
    "Google EmbeddingGemma for Biomedicine 开放权重": {
        "量": "医疗多模态嵌入 · 文本 270M / 图文 440M / 统一 740M（含 300M 音频编码器）· 768 维 · 8192 上下文 · HAI-DEF Terms｜google/embeddinggemma-biomed 1,588 下载（0）/ 284 赞（+55）；LiteRT 36（0）/ 4 赞、GGUF 3,044（0）/ 3 赞",
    },
    "Meta Muse Glimmer 1.5 30B 开放权重": {
        "量": "30B dense · BF16 29.8B · Apache-2.0 · 文本 + 图像 + 视频 → 文本 · 1M 上下文（OpenRouter）｜HF 24,309 下载（+9,402）/ 1,370 likes（+180）；同族 8 仓合计 1,084,461（GGUF 934,142 / 344）；OpenRouter $0.30 / $1.20",
    },
    "Prime Intellect INTELLECT-4 开放权重": {
        "量": "284B MoE / 13B 激活 · MIT · 1M 上下文 · 递归语言模型（RLM）· 由 DeepSeek-V4-Flash-Base 后训练｜HF 1,099 下载（+506）/ 171 likes（+46）；INTELLECT-4-BF16 192（0）/ 4；OpenRouter 付费 $0.10/$0.40、:free $0/$0",
    },
    "Nex-AGI Nex-IC 开放权重": {
        "量": "半导体 IC 设计多模态 Agent · 约 749B（F8_E4M3）· MIT · 262,144 上下文 · 基座 DeepSeek-V4.1-Flash-1017｜HF 210 下载（0）/ 10 likes（0）；Nex-IC-Flash 107（0）/ 10；OpenRouter $0.60 / $2.40（缓存读 $0.012）",
    },
    "NVIDIA Nemotron-Labs-Cascade-3-30B-A3B 开放权重": {
        "量": "BF16 31.6B · MoE · reasoning / agentic-coding / tool-use · license: other → openmdw-1.1 · 基座 NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16｜HF 7,907 下载（+3,039）/ 765 likes（+211）、31 文件",
    },
    "OpenAI Skydive 假期促销": {
        "门槛": "每周 60 分钟、Default 速度；无需报名/购买；Pro 100/200/500 与 Business Premium 本来就有；未升级者到期失去访问、剩余分钟不保留；macOS 26+ / Windows；第 3 天条款未改（帮助页相对时间 yesterday → 2 days ago）",
    },
}

hit = set()
for r in rows:
    if r["名称"] in UPD:
        hit.add(r["名称"])
        for k, v in UPD[r["名称"]].items():
            r[k] = v
assert hit == set(UPD), (set(UPD) - hit, hit - set(UPD))

NEW = [
    {"分组": "token", "名称": "Anthropic 假期用量翻倍（合格付费档）",
     "量": "Pro / Max / Ultra / Team 与按席位 Enterprise · up to twice the usage · 另送一次可存限额重置",
     "截止日": "2027-01-04",
     "截止说明": "2027-01-03 16:00 PT（官方逐字 until January 3 at 4 p.m. PT）＝ 北京 1/4 08:00 · 距今 13 天",
     "状态": "live",
     "门槛": "仅合格付费档、Free 不在名单；账号/组织须在 12/21 10:00 PT 前创建；guest passes Max 1 / Ultra 2；EU / UK 等不可用"},
    {"分组": "api", "名称": "Anthropic Claude Opus 5.6 / Sonnet 5.6",
     "量": "Sonnet 5.6 成 claude.ai Free 计划默认模型；API $4/$20、$2/$10 每百万 token · 1M 上下文",
     "截止日": "",
     "截止说明": "无截止日（模型发布；Free 计划默认模型无截止日）",
     "状态": "live",
     "门槛": "claude.ai Free 默认模型 ≠ 免费 API（OpenRouter claude-sonnet-5.6 仍为付费价点）；Thinking 始终开启；Fast mode 仅 Opus 5.6（Google Cloud、2.5×、$8/$40）"},
    {"分组": "api", "名称": "Moonshot Kimi K3.2 Flash",
     "量": "首款 Flash · 1M 上下文 · 原生图/视频输入 · Kimi 四入口今日上线；API 与权重「未来几周」",
     "截止日": "",
     "截止说明": "无截止日（模型发布；API 与权重官方逐字 in the coming weeks）",
     "状态": "live",
     "门槛": "公告价 $0.30/$1.20 每百万 token、缓存 $0.006；已在 Kimi Work / Code / Kimi.com / Kimi app 上线（灰度最长 12 小时）；OpenRouter 488 条与 HF 均未见"},
]
names = set(r["名称"] for r in rows)
for nr in NEW:
    assert nr["名称"] not in names, nr["名称"]
    rows.append(nr)

with io.open(QP, "w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=fields, quoting=csv.QUOTE_MINIMAL, lineterminator="\n")
    w.writeheader()
    for r in rows:
        w.writerow({k: r.get(k, "") for k in fields})
print("quick_items =", len(rows), "行（新增", len(NEW), "行）")

HEAD = "OpenRouter 488 进 8（:tee +4）、11 行调价 1214 输出 −23.3%；HF +70,479、GGUF 首次 −72,757"
assert len(HEAD) <= 80, len(HEAD)
assert "|" not in HEAD
raw = io.open(HP, encoding="utf-8").read()
assert '"107"' not in raw
idx = raw.rindex("\n}")
add = ',\n "107": "' + HEAD + '"'
raw = raw[:idx] + add + raw[idx:]
io.open(HP, "w", encoding="utf-8", newline="\n").write(raw)
d = json.loads(io.open(HP, encoding="utf-8").read())
assert d["107"] == HEAD and len([k for k in d if k.isdigit()]) == 107
print("headline len =", len(HEAD))
