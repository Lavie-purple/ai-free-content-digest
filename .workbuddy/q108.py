# -*- coding: utf-8 -*-
"""108 期：quick_items.csv 定点更新 + 新增 2 行 + headlines.json 追加 "108"。"""
import csv
import io
import json

WS = "C:/Users/lavie/WorkBuddy/automation-2026-09-14-00-49-15/"
QP = WS + ".workbuddy/data/quick_items.csv"
HP = WS + ".workbuddy/data/headlines.json"

rows = list(csv.DictReader(io.open(QP, encoding="utf-8-sig")))
fields = ["分组", "名称", "量", "截止日", "截止说明", "状态", "门槛"]
assert len(rows) in (145, 147), len(rows)
if len(rows) == 147:
    rows = rows[:145]

UPD = {
    "OpenRouter 免费档": {
        "量": "17 个零价档（:free 14 条、零价 token 18、prompt=0 18、:batch 94、:tee 21）｜488 条全量：进 4 / 出 4 / 留 484（:batch +3）",
        "截止说明": "无截止日（动态目录；五格中仅 :batch 91→94，其余四格持平；pricing 13 行变动＝12 行数字＋1 行仅字段；4 处非价格字段）",
        "门槛": "免费池首次一进一出：进 particle-ai/particle-1:free、出 scaledown/toolcall-fast:free（zero diff 与 free diff 同进同出，总数 18 / 14 不变，scaledown/toolcall:free 仍在池）；max_price=0 17 = :free 14 + lyria 3；prompt=0 18 再加 openrouter/free；新增 3 条 :batch（claude-opus-5.6 / claude-sonnet-5.6 / gemini-nano-banana-3，均主线 50%、不是新模型）；qwen3.5-35b-a3b 输入 +130.8% / 输出 +33.3%、gpt-5.6-sol 三项 +10.0%、0813 三项 −50.0%、1214 缓存 +33.3%；meta/muse-ember 新增 input_cache_write / web_search；expiration_date 24→28、is_moderated 144→146",
    },
    "OpenCode 免费模型清单": {
        "量": "11 个唯一 id（2026-12-23 实读）｜页 136,109 字节（0、md5 同值）",
        "截止说明": "无截止日；11 个 -free id 逐条不变；limited time 仍 16；原始 HTML -free 12 处（jev-1.13-free 出现 2 次，其余 10 个各 1 次）",
        "门槛": "免费段没有变；Free models 文案仍 DeepSeek V4.1 Flash 1214 Free；两期逐字节未变（同字节 + 同 md5）",
    },
    "Google Antigravity 个人免费档": {
        "量": "$0/month · 免费档 2 个模型（Gemini Helium + Gemini Hydrogen）· 第 18 期读数（/pricing 344,795、−324、md5 变）",
        "截止说明": "无结束日；/pricing 连续第 9 期 200；免费档段 Models included 2 个、Baseline agent quota refreshed weekly；ag_home 恢复 200（244,683）",
        "门槛": "配额仍无数字（第 30 期）；Gemini Helium 7 处、Gemini Hydrogen 7 处、Models included 6 处、$19.99 1 处；Gemini 4 Hydrogen 0 命中；可见文本 diff 仅 Start Team Standard trial → Buy Team Standard",
    },
    "Google Antigravity 科研/安全 6 个月免费档": {
        "量": "官方逐字 free of charge for 6 months（起点为获批日）｜/pricing 344,795（−324、md5 变）、免费档 2 个模型",
        "门槛": "以申请通过为准，未给统一截止日；ag_home 恢复 200（244,683）；个人档 $0/month 与 Models included 两行均在",
    },
    "腾讯混元 Hy4 flash（WorkBuddy 内限免）": {
        "量": "WorkBuddy 客户端内限免（原价 输入 0.5 元 / 输出 2 元 每百万 token）｜三仓 29,549 / 3,986 / 3,239（合计 36,774，−80）/ likes 680（+1）；Hy4-flash 转涨 +45、FP8 −88、base −37",
    },
    "腾讯混元 Hy4 flash 开放权重": {
        "量": "220.25B 实测 · 激活 11.3B + 0.43B · 1M · Tencent Hy License 1.0｜三仓 29,549 / 3,986 / 3,239（合计 36,774，−80）/ likes 680（+1）；全族五仓合计 54,216（+106）",
    },
    "腾讯混元 Hy4（770B）开放权重": {
        "量": "770B 总参 / 激活 49B + 视觉 1.23B · 1M 上下文 · 78 层｜两仓 15,326 / 2,116（合计 17,442，+186）/ likes 215（0）；全族五仓合计 54,216（+106）",
    },
    "阿里 Qwen4-35B-A3B 开放权重（35B 总参 / 3B 激活 / 1M 上下文）": {
        "量": "Apache-2.0 · 55 个文件 · 33 分片｜475,674 下载（+19,884）/ 11,328 likes（+176）；-FP8 468,589（+11,838）/ 1,148（+3）",
    },
    "Qwen4-35B-A3B 的 GGUF 量化版（unsloth 等）": {
        "量": "4-bit 量化、单文件可跑 · 社区仓 ≥ 200 个变体（limit=200 打满）｜200 条合计 126,577,729（+4,423,706）；unsloth 41,164,875（+1,132,737，86.5×）",
        "门槛": "limit=200 是下界；三分量全正，进 20 / 出 20 / 留 180；unsloth 结束两期持平后转涨",
    },
    "百度 ERNIE 5.5 Flash Preview 开放权重": {
        "量": "280B 总参 / 14B 激活 · 1M 上下文 · Apache-2.0 · 143 个文件｜三仓 29,966 / 3,348 / 6,301（合计 39,615，+871）/ likes 477（0）",
    },
    "Cognition Devin SWE-2.1 限免": {
        "截止说明": "付费档无截止日（官方逐字 free with no end date）；试用档北京 12/9 15:59 转收费（已过 14 天）；页 744,660 字节（+52,442）、through December 8 仍 2 处、no end date 6 处；pricing 404 第 13 期",
    },
    "MiniMax H3-Image 4K 五折（官方页）": {
        "量": "第二版第 35 天仍在架：页 289,188（+2,885、md5 变；1660 2 处、2026-11-18 0 命中）；4K 14 处、5 折 4 / 5折 12",
    },
    "fal 上线阿里 HappyWan（登录送 2 段）": {
        "量": "免费 2 段 480p（launch week 起 12/7，仅 fal Agent 内）｜付费计划 12/21 前入：Starter 5 / Standard 15 / Pro 100 / Max 250 段 720p，用至 1/31｜第 16 次复核仍在、页 531,348 字节（−523、md5 变；可见文本 diff 仅 Get in touch → Contact Support）",
        "截止说明": "12/21 领取截止（官方页 by December 21，已过 2 天、文案未撤）；250 段 720p 按 by December 21；2 段仍在（第 16 次复核）",
    },
    "Qoder 国际版 / 国内版 MiniMax M4 每日限免": {
        "截止说明": "12/12 24:00（北京）已结束，过 10 天 18 小时 7 分；两版活动页 300,381 / 290,660 字节（+786 / +154、md5 变、未摘页；可见文本不变）",
    },
    "智谱 AutoClaw 国内站 M11W4 每周福利（100M Tokens）": {
        "截止说明": "11/29 23:59 已收口（已过 24 天）；M11W8 第 2 天 404；索引 72,494 字节五期同值（md5 同）；M11W5 404 第 25 期",
    },
    "智谱 AutoClaw 小红书分享活动": {
        "量": "10M Tokens（1,000 积分）· 每人限一次、笔记须保持公开；M11W8 第 9 天 404、M11W9 第 7 天 404、索引 72,494 字节十二期同值",
    },
    "微信小程序云开发送 10 亿 Token": {
        "截止说明": "活动到 12/31（距今 8 天）；核实日随全页转向 12/23（上期 12/22）：卡面模型列 hy4-flash / hy4 / DeepSeek V4.1 Flash／1017 + 生图 hy-image-v3.5-preview —— 模型清单未变，活动没变",
    },
    "电信星辰 MaaS 领 10 亿 Token": {
        "截止说明": "12/15 23:59 期满已结束（已过 8 天）；AIHOT 12/23 页 57 项（+2）/ ¥811（0）、卡册 57",
        "门槛": "12/15 三张到期卡仍不在页；官方 MaaS 页仍未核到（第 10 期缺口）；本期新进「中国电信星辰免费领 1 亿 Token」（TeleChat3-438B-A24B）是另一张新卡、无 validThrough",
    },
    "中国电信 Xing4.1-Preview 开放权重": {
        "量": "285B 总参 / 17B 激活 · 1M 上下文 · Apache-2.0 · 59 个文件｜20,279 下载（−73）/ 1,287 likes（0）；AIHOT 12/23 页 57 项 / ¥811",
    },
    "OpenAI Skydive 假期促销": {
        "门槛": "每周 60 分钟、Default 速度；无需报名/购买；Pro 100/200/500 与 Business Premium 本来就有；未升级者到期失去访问、剩余分钟不保留；macOS 26+ / Windows；第 4 天条款未改（帮助页 114,749、促销页 75,582、可见文本 diff 仅 Updated: 2 days ago → 3 days ago）",
    },
    "Anthropic 假期用量翻倍（合格付费档）": {
        "截止说明": "2027-01-03 16:00 PT（官方逐字 until January 3 at 4 p.m. PT）＝ 北京 1/4 08:00 · 距今 12 天",
    },
    "Moonshot Kimi K3.2 Flash": {
        "量": "首款 Flash · 1M 上下文 · 原生图/视频输入 · Kimi 四入口上线；文档卡 /docs/guide/kimi-k3-2-flash-quickstart 上线，API 与权重仍未放",
        "门槛": "公告价 $0.30/$1.20 每百万 token、缓存 $0.006；OpenRouter 488 条与 HF 仍无它（文档卡 ≠ 可调用）",
    },
    "OpenRouter particle-ai/particle-1:free": {
        "量": "重回免费池（12/23 抓次：:free 14 与零价 18 一进一出里的「进」；created 10/28 17:18 UTC）",
        "截止说明": "已回目录（平台未给原因）；同门付费档 particle-1 仍在",
        "状态": "live",
        "门槛": "出池 12/10、回池 12/23（约 13 天）；回归的是 :free 变体，不是基座改价",
    },
    "Meta Muse Glimmer 1.5 30B 开放权重": {
        "量": "30B dense · BF16 29.8B · Apache-2.0 · 文本 + 图像 + 视频 → 文本 · 1M 上下文（OpenRouter）｜HF 36,579 下载（+12,270）/ 1,528 likes（+158，详情口径；?author= 列表 1,477）；同族 8 仓合计 1,413,279（GGUF 1,193,847 / 377）；OpenRouter $0.30 / $1.20",
    },
    "Prime Intellect INTELLECT-4 开放权重": {
        "量": "284B MoE / 13B 激活 · MIT · 1M 上下文 · 递归语言模型（RLM）· 由 DeepSeek-V4-Flash-Base 后训练｜HF 1,636 下载（+537）/ 210 likes（+39）；INTELLECT-4-BF16 269（+77）/ 5（+1）；OpenRouter 付费 $0.10/$0.40、:free $0/$0",
    },
    "Nex-AGI Nex-IC 开放权重": {
        "量": "半导体 IC 设计多模态 Agent · 约 749B（F8_E4M3）· MIT · 262,144 上下文 · 基座 DeepSeek-V4.1-Flash-1017｜HF 314 下载（+104）/ 11 likes（+1）；Nex-IC-Flash 140（+33）/ 10；OpenRouter $0.60 / $2.40（缓存读 $0.012）",
    },
    "NVIDIA Nemotron-Labs-Cascade-3-30B-A3B 开放权重": {
        "量": "BF16 31.6B · MoE · reasoning / agentic-coding / tool-use · license: other → openmdw-1.1 · 基座 NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16｜HF 11,344 下载（+3,437）/ 860 likes（+95，详情口径；列表 858）、31 文件",
    },
    "亚马逊 Ergo 开放权重（1.1T / 55B 激活）": {
        "量": "1.1T 总参 / 55B 激活 / 1M 上下文 · MXFP4 626 GB 起｜三仓 80,042 / 9,401 / 8,631（合计 98,074，+3,408）/ likes 3,648（+27）；另 nvidia/Amazon-FMR-Ergo-NVFP4 588 下载（+93）/ 8 赞（0）",
    },
    "百度文心 Unlimited-SVG 开放权重": {
        "量": "约 0.5B 激活 · 图片转可编辑 SVG · MIT · 单分片 · 20 文件｜61,578 下载（+2,265）/ 3,616 likes（+34）",
    },
    "美团 LongCat-2.5（开源 1.6T MoE）": {
        "量": "MIT · 1.6T 总参 / 48B 激活 · 1M 上下文 · 文本+图+视频 · 231 个文件｜4,217 下载（−47）/ 145 likes（0）；同门 LongCat-2.0 1,853（+73）/ 284 likes（0）",
    },
    "Google EmbeddingGemma for Biomedicine 开放权重": {
        "量": "医疗多模态嵌入 · 文本 270M / 图文 440M / 统一 740M（含 300M 音频编码器）· 768 维 · 8192 上下文 · HAI-DEF Terms｜google/embeddinggemma-biomed 1,847 下载（+259）/ 327 赞（+43）；LiteRT 42（+6）/ 4 赞、GGUF 3,243（+199）/ 3 赞",
    },
    "Mistral 5 Nano / Flash 开放权重（NemoChonk）": {
        "量": "Nano 95B 总参 / 7B 激活、Flash 422B / 24B 激活 · 1M 上下文 · 多模态 + agentic + reasoning + coding · 与 NVIDIA 联合 · Mistral Ecosystem Open-Weight 5（改版 MIT）｜HF 两仓 29,753（+5,206，2,419 赞 +145）/ 7,771（+1,234，886 赞 +57）",
    },
    "Perplexity Hydra 1 Flash 开放权重": {
        "量": "321B MoE（288 专家取 8）· 由 zai-org/GLM-5.3-Flash 经异步 RL · MIT · FP8-GPTQ · 328 GB｜1,698 下载（+350）/ 317 likes（+33）",
    },
    "腾讯 LIVoice-Simul-4B 开放权重": {
        "量": "流式同传 · 6.3B · audio-to-audio · 15.1 GB · 27 文件 · gated: auto｜262 下载（+24）/ 25 赞（+2）",
    },
    "XingChen-AGI Xing-VL2.0-Decision-20261215 开放权重": {
        "量": "Qwen3.8-27B 底座 · 图像多选决策 · 26.1B 总参 · Apache-2.0 · 52.2 GB｜44 下载（+10）/ 0 赞；README 自报 83.84（自报口径）",
    },
    "DeepSeek V4.1-Flash-1214 开放权重": {
        "量": "MIT · 763.2B 总参（safetensors 实算）· 1M 上下文 · 85 个文件 / 48 分片 · 约 510.3 GB｜HF 152,991 下载（+18,646）/ 4,744 赞（+158）",
    },
    "面壁 MiniCPM5-15B-A2.5B 开放权重（端侧 MoE）": {
        "量": "15B 总参 / 2.5B 激活 · Apache-2.0 · 16 个文件 · 手机与 PC 本地跑｜122,505 下载（+10,496）/ 1,412 likes（0）；官方 GGUF 仓 377,548（+19,299）/ 437（+3）",
    },
    "Thinking Machines Inkling 2 Mini 开放权重": {
        "量": "26.4B 总参 / 3.4B 激活（循环层跑 3 次）· 权重约 20GB｜565,418 下载（−3,520）/ 4,794 likes（+49，详情口径）；Mini-Base 13,775（+857）/ 693（+24，详情口径）",
    },
    "范式 Phai-M1 视频生成开放权重": {
        "量": "LTX-2.x Community License｜14,383 下载（+1,954）/ 19 赞（0）；同门 Phai-A1 本期未单独取",
    },
    "破晓智能 PHANES AI × 哈工大（深圳）TouchWAM 触觉灵巧操作模型（全栈开源）": {
        "量": "8,048 小时跨本体预训练 · 四项仿真基准 + 十项真机任务第一 · 5 仓（4 个 apache-2.0、1 个 license:other）｜TouchAnything-v2 0 下载 / 5 赞（0）、TouchWAM-Pretrain 171（+15）/ 12 赞（0）、15 文件",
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
    {"分组": "api", "名称": "火山引擎 Seedance 2.6 flash 限时 8 折",
     "量": "所有分辨率按刊例价 8 折计费；480p 最低约 0.24 元/秒；活动 12/22 21:00 起（UTC+8）",
     "截止日": "2027-01-14",
     "截止说明": "个人档 2027-01-14 24:00、企业档 2027-01-31 24:00（官方逐字，UTC+8）· 距今 22 天",
     "状态": "live",
     "门槛": "限时折扣、不是免费额度；企业档比个人档晚 17 天；方舟模型列表页 1,995,724 字节（+18,556）、页时间戳 2026.12.22 21:12:40"},
    {"分组": "oss", "名称": "NVIDIA Nemotron-Labs-Dory2.0-4B 开放权重",
     "量": "4B 级 · 三仓 BF16 / NVFP4 / GGUF · license: other · HF BF16 2 下载 / 33 赞、NVFP4 2 / 10、GGUF 0 / 21",
     "截止日": "",
     "截止说明": "无截止日（开放权重；license: other 须读原文）",
     "状态": "live",
     "门槛": "首记；BF16 created 12/20 00:56Z、NVFP4 00:57Z、GGUF 12/22 16:14Z（窗口内）；OpenRouter 488 条未见；权重开放 ≠ 免费 API"},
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

HEAD = "OpenRouter 免费池首次换人、HF +109,891；火山 Seedance 2.6 flash 限时 8 折"
assert len(HEAD) <= 80, len(HEAD)
assert "|" not in HEAD
raw = io.open(HP, encoding="utf-8").read()
assert '"108"' not in raw
idx = raw.rindex("\n}")
add = ',\n "108": "' + HEAD + '"'
raw = raw[:idx] + add + raw[idx:]
io.open(HP, "w", encoding="utf-8", newline="\n").write(raw)
d = json.loads(io.open(HP, encoding="utf-8").read())
assert d["108"] == HEAD and len([k for k in d if k.isdigit()]) == 108
print("headline len =", len(HEAD))
