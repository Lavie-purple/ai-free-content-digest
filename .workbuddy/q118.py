# -*- coding: utf-8 -*-
"""118 期：quick_items.csv 定点更新（不加行）+ headlines.json 追加 "118"。"""
import csv
import io
import json

WS = "C:/Users/lavie/WorkBuddy/automation-2026-09-14-00-49-15/"
QP = WS + ".workbuddy/data/quick_items.csv"
HP = WS + ".workbuddy/data/headlines.json"

rows = list(csv.DictReader(io.open(QP, encoding="utf-8-sig")))
fields = ["分组", "名称", "量", "截止日", "截止说明", "状态", "门槛"]
assert len(rows) == 151, len(rows)

UPD = {
    "OpenRouter 免费档": {
        "量": "17 个零价档（:free 14 条、零价 token 18、prompt=0 18、:batch 92、:tee 28）｜491 条全量：进 2 / 出 0 / 留 489",
        "截止说明": "无截止日（动态目录；五格 17/14/18/92/28 全平；zero diff / free diff 均空）",
        "门槛": "491（+2：river/river-1-base、upstage/solar-mini4）：pricing 10 行（7 数字 3 仅字段）；非价格 7 处；expiration_date 24、alias 29、is_open_weight 200→201、is_moderated 144→143",
    },
    "OpenCode 免费模型清单": {
        "量": "11 个唯一 id（逐条不变）｜页 136,672 字节（+617、md5 f62d878f）",
        "截止说明": "无截止日；Free models 段 4、limited time 14 处均平",
        "门槛": "可见文本 44,837→44,851，diff 仅新增 2 处 Latest（raw 3）；-free raw 12、唯一 id 11 逐条不变",
    },
    "Google Antigravity 个人免费档": {
        "量": "$0/month · 免费档 2 个模型（Gemini Helium + Gemini Hydrogen）｜/pricing 310,707 字节（+331、md5 54b0fd1d）",
        "截止说明": "无结束日；/pricing 与 ag_home 均 +331 字节、可见文本零 diff",
        "门槛": "$19.99 / From $99.99；周配额仍无数字（第 42 期）；ag_home 246,287（+331、md5 a2d2b97d）",
    },
    "Google Antigravity 科研/安全 6 个月免费档": {
        "量": "官方逐字 free of charge for 6 months（起点为获批日）｜/pricing 310,707 字节（+331、md5 54b0fd1d）",
        "截止说明": "6 个月（起点是获批日）",
        "门槛": "以申请通过为准，未给统一截止日；/pricing 与 ag_home 可见文本零 diff（第 42 期）",
    },
    "腾讯混元 Hy4 flash（WorkBuddy 内限免）": {
        "量": "三仓 27,755 / 4,096 / 3,232（合计 35,083，−585）/ likes 693（0）",
        "截止说明": "12/31（官方公众号逐字「延期至 12月31日」· 已过 2 天）；未见再延期",
        "门槛": "Hy4-flash −572、flash-base +13、flash-FP8 −26；点赞全平；三仓 lastModified 12/23 12:35–12:38Z 未变；第 54 天",
    },
    "腾讯混元 Hy4 flash 开放权重": {
        "量": "220.25B 实测 · 激活 11.3B + 0.43B · 1M｜三仓 35,083 / 693；全族五仓 52,555 / 919",
        "门槛": "全族点赞 919（+1）；Hy4 −86、Hy4-base −12、Hy4-flash −572、flash-base +13、flash-FP8 −26；许可 Apache 2.0 派生 + §10",
    },
    "腾讯混元 Hy4（770B）开放权重": {
        "量": "770B 总参 / 激活 49B + 视觉 1.23B · 1M 上下文｜两仓 15,727 / 1,745（合计 17,472，−98）/ likes 211 + 15（226，0）",
        "门槛": "Hy4 −86、Hy4-base −12；点赞 211（0）/ 15（0）；BF16 约 1.5TB、FP8 约 770GB",
    },
    "腾讯 Hy4 flash 进入 OpenRouter 目录（付费 · 标价五折）": {
        "量": "本期不在变动表：tencent/hy4-flash 维持 $0.05 / $0.2 / $0.003；hy4.1-flash:tee $0.60 / $2.40 / $0.06",
        "门槛": "context 1,048,576、max_completion 943,718 同上期；主行未动",
    },
    "Cognition Devin SWE-2.1 限免": {
        "截止说明": "付费档无截止日（官方逐字 free with no end date）；试用档已过 24 天 2 小时 8 分；页 746,611 字节（同字节、md5 变 3c49d694）、pricing 404 第 24 期",
        "门槛": "可见文本 603,114 同长：deploymentId 换（dpl_DS5aYDax… → dpl_36mF2hf1…）、侧栏 56→49；devin_pricing 505,627 同字节换 md5 aa260199",
    },
    "Thinking Machines Inkling 2 Mini 开放权重": {
        "量": "26.4B 总参 / 3.4B 激活 · 预训练基座同期开放｜Inkling-2-Mini 440,362（−3,709）/ 5,167 赞（+49，详情口径）",
        "门槛": "?author=tmlab 列表 5,152（滞后 15）；Base 仓 20,018（+339）/ 712（+2）、列表 710",
    },
    "MiniMax H3-Image 4K 五折（官方页）": {
        "量": "第二版第 46 天仍在架：页 289,188（同字节、md5 66f0943c）；可见文本 99,561 零 diff、无日期；列表 1,113,852（−61,498）/ 1,726 赞",
    },
    "DeepSeek V4.1-Flash-1214 开放权重": {
        "量": "MIT · 763.2B 总参（safetensors 实算）· 1M｜downloads 289,252（+9,666）/ likes 5,836（+86）",
        "门槛": "?author=deepseek 列表 5,816（滞后 20）、limit=30 5,829（滞后 7）；deepseek_pricing 29,632 同字节同 md5 74b10ea6",
    },
    "Mistral 5 Nano / Flash 开放权重（NemoChonk）": {
        "量": "Nano 95B 总参 / Flash 422B-A24B · license: other｜Nano 66,182（+2,676）/ 3,384 赞（+67，详情）、Flash 15,606（+585）/ 1,247 赞（+37）",
        "门槛": "?author=mistralai 列表 3,383 / 1,246（滞后 1 / 1）；lastModified 未变",
    },
    "Google EmbeddingGemma for Biomedicine 开放权重": {
        "量": "医疗多模态嵌入 · 768 维 · HAI-DEF Terms｜主仓 3,003（+28）/ 508 赞（+2）",
        "门槛": "第 17 天三仓（GGUF 4,738（+79）、litert-lm 74（0））；GGUF 点赞 4 持平",
    },
    "Meta Muse Glimmer 1.5 30B 开放权重": {
        "量": "30B dense · BF16 29.8B · Apache-2.0｜主仓 120,281（+4,711）/ 2,706 赞（+89，详情）、列表 2,691（滞后 15）；同族 GGUF 2,722,444（+82,170）/ 653、NVFP4 50,373（+1,550）/ 604",
        "门槛": "GGUF +82,170 / +4；NVFP4 +1,550 / +6；OpenRouter muse-glimmer-1.5 本期未动",
    },
    "Prime Intellect INTELLECT-4 开放权重": {
        "量": "284B MoE / 13B 激活 · MIT · 1M｜downloads 6,586（+281）/ likes 413（+1）；BF16 1,166（+44）/ 11（0）",
    },
    "Nex-AGI Nex-IC 开放权重": {
        "量": "半导体 IC 设计多模态 Agent · MIT · 约 749B｜Nex-IC 925（+28）/ 12 赞（0）；Nex-IC-Flash 338（+15）/ 9（0）",
        "门槛": "OpenRouter nex-agi/nex-ic $0.60/$2.40、262,144 上下文本期未动；同族 Flash 为 license: other",
    },
    "NVIDIA Nemotron-Labs-Cascade-3-30B-A3B 开放权重": {
        "量": "31.6B BF16 · MoE · openmdw-1.1｜downloads 32,667（+2,859）/ likes 1,496（+28）",
        "门槛": "?author=nvidia 列表 1,488（滞后 8）；OpenRouter 491 条仍无对应 id",
    },
    "NVIDIA Nemotron-Labs-Dory2.0-4B 开放权重": {
        "量": "4B 级 · 四仓 BF16 / NVFP4 / GGUF / NVFP4-GGUF · license: other｜GGUF 243,592 / 818、NVFP4 5,883 / 204、BF16 15,447 / 513、NVFP4-GGUF 5,801 / 16（列表）",
        "门槛": "第 12 期：三仓合计 264,922 / 1,535（+18,064 / +99）、四仓 270,723 / 1,551（+19,801 / +101）；NVFP4-GGUF 详情未单取；三仓 lastModified 12/31 06:02–06:12Z 未变；?author=nvidia 点赞滞后 21 / 14",
    },
    "Qoder 国际版 / 国内版 MiniMax M4 每日限免": {
        "截止说明": "12/12 24:00（北京）已结束，过 20 天 18 小时 7 分；.com 302,085（md5 9b74caaa，与 qoder_m4b 同值）、.cn 292,881（md5 2f57e378）、qoder_events 404 第 12 天",
    },
    "fal 上线阿里 HappyWan（登录送 2 段）": {
        "量": "页 314,888 字节（同字节、md5 变 802429de）；可见文本 27,512 零 diff",
        "截止日": "2027-01-08",
        "截止说明": "1/7 23:59 PT（＝北京 1/8 15:59，距今 6 天；官方逐字 by Jan 7, 11:59pm PT）；免费代次用至 1/31；第 12 天",
        "门槛": "New Year offer 条款未改；同次两份抓取同字节同 md5、文本零 diff",
    },
    "电信星辰 MaaS 领 10 亿 Token": {
        "截止说明": "12/15 23:59 期满已结束（已过 18 天）；AIHOT 1/2 页 48 项 / ¥686；官方 MaaS 页第 22 期缺口",
        "门槛": "Xing4.1-Preview 4,468（−1,634）/ 1,289（0）；Xing4.1-Flash 841（+442）/ 132（+48）、created 12/30 07:27:12Z；?author=xingchen 新见 XingASR 0/0",
    },
    "微信小程序云开发送 10 亿 Token": {
        "截止日": "2027-06-30",
        "截止说明": "成长计划三期新卡到 6/30（6/30 23:59 北京 · 距今 179 天）；视频卡聚合层改名「仅限企业主体」",
    },
    "OpenAI Skydive 假期促销": {
        "量": "60 分钟/周、Default 速度，促销期至 2027-01-02 10:00 PT（北京 1/3 02:00 · 距今 1 天）；第 15 天条款未改",
        "门槛": "帮助页 116,039（+51、md5 5e85d3ce，yesterday→15 hours ago）、促销页 75,562（同字节换 md5 a8cad2a6，yesterday→2 days ago）、产品页 430,569（−723）；pricing 864,251（−574）；Astra 583,915（−123）",
    },
    "腾讯混元 Hy4.1 flash（WorkBuddy 限时免费）": {
        "量": "限时免费至 2027-01-31（媒体口径；按 1/2 距今 29 天）；第 11 天",
        "截止说明": "1/31（IT之家 12/24 14:44 逐字「限时免费至 2027 年 1 月 31 日」· 距今 29 天）",
    },
    "腾讯混元 Hy4.1 flash 开放权重": {
        "量": "220.26B 实测 / INT4 91.74B · 151 文件｜Hy4.1-flash 13,063（+943）/ 795 赞（+32）、INT4 5,839（+168）/ 68 赞（0）；两仓 18,902 / 863",
        "门槛": "?author=tencent 列表 13,063/794、5,839/68（点赞滞后 1 / 0）；OpenRouter hy4.1-flash 本期未动；lastModified 12/24 08:06Z 未变",
    },
    "百度 ERNIE 5.5 Flash Preview 开放权重": {
        "量": "Apache-2.0 · 280B 总参 / 14B 激活 · 1M｜三仓 24,460 / 2,352 / 5,805（合计 32,617，−1,469）/ likes 455（0）",
        "门槛": "ERNIE-Preview −1,248、FP8 −90、BF16 −131；ERNIE-Base 4,873（−246）/ 305（0）；Base-BF16 3,029（−122）/ 48；?author=baidu 仍 43 仓",
    },
    "智谱 GLM-5.4 开放权重": {
        "量": "753.99B / 292 文件 / 282 分片 · GlmLoopForConditionalGeneration｜HF 28,564（+2,239）/ 1,506 赞（+46）；三仓 70,575 / 1,763（+4,552 / +46）",
        "门槛": "第 10 天；?author=zai 30 条（主仓列表 1,496 滞后 10）、?search=GLM-5.4 首位 AtomicChat 110,893/399；BF16 27,786/224、FP8 14,225/33；glm54.html 239,286 md5 f09a2965 同",
    },
    "Anthropic Claude Opus 5.6 / Sonnet 5.6": {
        "门槛": "claude.ai Free 默认模型 ≠ 免费 API；定价页 1,490,893（同字节、md5 91888fd2、文本零 diff）、Free 46 处；anthropic_news 349,863（同字节、md5 fb66dff4、日期 January 2, 2027）；opus56 554,476（同字节换 md5 6c822470）；anthropic_engineering 349,163（同字节 md5 1ca83927）",
    },
    "Anthropic 假期用量翻倍（合格付费档）": {
        "截止说明": "2027-01-03 16:00 PT（官方逐字 until January 3 at 4 p.m. PT）＝ 北京 1/4 08:00 · 距今 2 天；第 11 天",
    },
    "火山引擎 Seedance 2.6 flash 限时 8 折": {
        "截止说明": "个人档 2027-01-14 24:00、企业档 2027-01-31 24:00（官方逐字，UTC+8）· 距今 12 天",
        "门槛": "限时折扣、不是免费额度；volcengine.html 恢复完整（1,973,723、md5 ef403460、文本 20,928、8折 6 处）；volcengine_free.html 1,973,723 同字节 md5 97fe4c45；sf_models 545,223 同字节 md5 47e0d0bf",
    },
    "智谱 AutoClaw 国内站 M11W4 每周福利（100M Tokens）": {
        "量": "11/29 23:59 已收口；索引页 72,494 字节（103–118 共 16 期同长；md5 1bec256a 逐字节未变）",
        "门槛": "M11W5–M11W9 连续五周 404；M11W5 第 43 期、M11W8 第 20 天、M11W9 第 18 天（19,028 md5 91100a8c）",
    },
    "阿里 Qwen4-35B-A3B 开放权重（35B 总参 / 3B 激活 / 1M 上下文）": {
        "量": "HF 657,885（+17,955）/ 12,923 赞（+198）；-FP8 582,644（+6,254）/ 1,197（+4）",
        "门槛": "?author=Qwen 列表 12,830（滞后 93）；OpenRouter qwen4-35b-a3b 本期不在变动表：$0.02 / $0.15、context 1,048,576、max_completion 65,536（纠正 117 期误写 500,000）",
    },
    "Qwen4-35B-A3B 的 GGUF 量化版（unsloth 等）": {
        "量": "GGUF 合计 173,078,765（+3,555,526，进 13 / 出 13 / 留 187）｜unsloth 53,237,403（+1,064,616）/ 5,579 赞（+99）",
        "门槛": "倍数 80.92×（53,237,403 ÷ 657,885）；common_delta 3,945,964、进榜 275,192 / 出榜 665,630；top 前六 AtomicChat 22,673,218 等",
    },
    "面壁 MiniCPM5-15B-A2.5B 开放权重（端侧 MoE）": {
        "量": "MiniCPM5 230,111（+11,600）/ 1,465（+4）；GGUF 557,116（+9,715）/ 463（0）",
    },
    "破晓智能 PHANES AI × 哈工大（深圳）TouchWAM 触觉灵巧操作模型（全栈开源）": {
        "量": "TouchAnything-v2 0 / 6 赞；TouchWAM-Pretrain 237（+4）/ 12",
    },
    "蚂蚁百灵 Ling-3.3-flash 开放权重": {
        "量": "7,607→8,451（+844）/ 674→749（+75，详情）；lastModified 2026-12-29T14:01:53Z（未变）",
        "门槛": "第 8 期；created 12/24 06:30:25Z、71 文件、safetensors 564,465,283,888、tags license:mit、gated False；?author=inclusionAI 20 条（新增 Uni-Merge-Qwen3.8-27B-General-10in1 0/6）",
    },
    "腾讯云 TokenHub 新人免费包": {
        "截止说明": "2026-12-31 15:59Z（＝北京 12/31 23:59，已过 2 天、已下架）；AIHOT 1/2 48 项 / ¥686",
        "门槛": "官方页逐字「本期活动时间截至 2026 年 12 月 31 日」「视频生成 免费包 YT-Video-HumanActor 50 积分 1 年」「语言模型 100 万 Tokens 免费体验、有效期 1 年」",
    },
    "腾讯 LIVoice-Simul-4B 开放权重": {
        "量": "流式同传 6.3B · audio-to-audio · gated: auto｜downloads 496（+7）/ likes 36（+2）",
    },
    "Perplexity Hydra 1 Flash 开放权重": {
        "量": "321B MoE（288 专家取 8）· MIT · FP8-GPTQ · 328 GB｜downloads 5,084（+36）/ likes 389（0）",
    },
    "XingChen-AGI Xing-VL2.0-Decision-20261215 开放权重": {
        "量": "Qwen3.8-27B 底座 · 图像多选决策 · 26.1B 总参 · Apache-2.0｜downloads 98（+6）/ likes 0（0）",
    },
    "美团 LongCat-2.5（开源 1.6T MoE）": {
        "量": "1.6T 总参 / 48B 激活 · 1M 上下文 · MIT｜downloads 3,923（−103）、likes 145（+2）；同门 LongCat-2.0 1,941 / likes 283（0）",
    },
    "Moonshot Kimi K3.2 Flash": {
        "门槛": "kimi_blog 301,775 同字节换 md5 17432e75、kimi_home 80,035 同 md5 ec2137ff、moonshot.html 368,157 同字节换 md5 40844452；OpenRouter moonshotai/kimi-k3.2-flash 仍在（Kimi K3.1 Pro +43 赞）",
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
print("quick_items =", len(rows), "行（更新", len(UPD), "行）")

HEAD = "OpenRouter 491 进 river-1-base 与 solar-mini4；AIHOT 48 项 / ¥686；freellm 511/270"
assert len(HEAD) <= 80, len(HEAD)
assert "|" not in HEAD
raw = io.open(HP, encoding="utf-8").read()
assert '"118"' not in raw
idx = raw.rindex("\n}")
add = ',\n "118": "' + HEAD + '"'
raw = raw[:idx] + add + raw[idx:]
io.open(HP, "w", encoding="utf-8", newline="\n").write(raw)
d = json.loads(io.open(HP, encoding="utf-8").read())
assert d["118"] == HEAD and len([k for k in d if k.isdigit()]) == 118
print("headline len =", len(HEAD))
