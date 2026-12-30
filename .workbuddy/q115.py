# -*- coding: utf-8 -*-
"""115 期：quick_items.csv 定点更新（不加行）+ headlines.json 追加 "115"。"""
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
        "量": "17 个零价档（:free 14 条、零价 token 18、prompt=0 18、:batch 93、:tee 27）｜491 条全量：进 0 / 出 0 / 留 491",
        "截止说明": "无截止日（动态目录；五格 17/14/18/93/27 全平；zero diff / free diff 均空）",
        "门槛": "491（持平第 1 期）：pricing 10 行变动（含别名 ~deepseek-flash-latest；0 行仅字段）；1214 及别名三项 +900.0% 并新增 6 段 overrides；expiration_date 21→22（sonnet-4.5 新增 2027-03-30）、alias 29、is_open_weight 200、is_moderated 142",
    },
    "OpenCode 免费模型清单": {
        "量": "10 个唯一 id（2026-12-30 实读）｜页 136,479 字节（同字节、md5 f2815e69 逐字节未变）",
        "截止说明": "无截止日；免费段 10 个唯一 id 不变；limited time 15 处",
        "门槛": "原始 HTML -free 11 处、Free models 4 处全同；SubQ Savant 1.5 / 1.4 为付费、不进免费池",
    },
    "Google Antigravity 个人免费档": {
        "量": "$0/month · 免费档 2 个模型（Gemini Helium + Gemini Hydrogen）｜/pricing 310,376 字节（−1,287、md5 d2d23603）",
        "截止说明": "无结束日；/pricing 200 复核成立（$0/month、Models included 6 处、Helium/Hydrogen 各 7 处）；可见文本 diff 仅新增 Skip to content；ag_home 245,956",
        "门槛": "$19.99 / From $99.99；Antigravity Mobile 6 处、Android 14 / iOS 4 / Google Play 4 / App Store 3；周配额仍无数字（第 38 期）",
    },
    "Google Antigravity 科研/安全 6 个月免费档": {
        "量": "官方逐字 free of charge for 6 months（起点为获批日）｜/pricing 310,376 字节（−1,287、md5 d2d23603）",
        "截止说明": "6 个月（起点是获批日）",
        "门槛": "以申请通过为准，未给统一截止日；/pricing 复核到 $0/month 与 Models included 各 6 处；ag_home 245,956",
    },
    "腾讯混元 Hy4 flash（WorkBuddy 内限免）": {
        "量": "三仓 28,668 / 3,247 / 4,041（合计 35,956，+78）/ likes 691（+1）",
        "截止说明": "12/31（官方公众号逐字「延期至 12月31日」· 距今 1 天）",
        "门槛": "三仓下载两涨一跌、likes 628+30+33=691（+1）；lastModified 12/23 12:35–12:38Z 全平；第 51 天",
    },
    "腾讯混元 Hy4 flash 开放权重": {
        "量": "220.25B 实测 · 激活 11.3B + 0.43B · 1M｜三仓 28,668 / 3,247 / 4,041（合计 35,956，+78）/ likes 691（+1）；全族五仓合计 53,382",
        "门槛": "likes 628+30+33=691（+1）；全族点赞 912（+1）；许可 Apache 2.0 派生 + §10",
    },
    "腾讯混元 Hy4（770B）开放权重": {
        "量": "770B 总参 / 激活 49B + 视觉 1.23B · 1M 上下文｜两仓 15,622 / 1,804（合计 17,426，+220）/ likes 207 + 14（221，0）",
        "门槛": "Hy4 下载 +201、Hy4-base +19；点赞 0；全族五仓 53,382；BF16 约 1.5TB、FP8 约 770GB",
    },
    "腾讯 Hy4 flash 进入 OpenRouter 目录（付费 · 标价五折）": {
        "量": "tencent/hy4-flash 涨至 $0.05 / $0.2 / $0.003（+42.9% / +42.3% / +100.0%）；hy4.1-flash:tee $0.60 / $2.40 / $0.06",
        "门槛": "top_provider.context_length 524,288→1,048,576、max_completion_tokens 471,859→943,718；主行涨价后与 :tee 价差收窄",
    },
    "Cognition Devin SWE-2.1 限免": {
        "截止说明": "付费档无截止日（官方逐字 free with no end date）；试用档北京 12/9 15:59 转收费（已过 21 天 2 小时 8 分）；页 746,611 字节（同字节、md5 变 25dff551）、GLM-5.4 仍 6 处；pricing 404 第 21 期",
    },
    "Thinking Machines Inkling 2 Mini 开放权重": {
        "量": "26.4B 总参 / 3.4B 激活 · 预训练基座同期开放｜Inkling-2-Mini 466,394（−18,173）/ 5,076 赞（+24，详情口径）",
        "门槛": "?author=tmlab 列表 5,075（滞后 1）；Base 仓 18,274（+479）/ 706（+1）、created 12/9 21:59:57Z、apache-2.0",
    },
    "MiniMax H3-Image 4K 五折（官方页）": {
        "量": "第二版第 43 天仍在架：页 289,188（同字节、md5 变 be09966e）；1660 2 处、2026-11-18 0 命中；4K 14 处、5 折 4 / 5折 12",
    },
    "DeepSeek V4.1-Flash-1214 开放权重": {
        "量": "MIT · 763.2B 总参（safetensors 实算）· 1M｜downloads 256,332（+10,232）/ likes 5,596（+107）",
        "门槛": "OpenRouter 1214 及别名输入 $0.015→$0.15（+900.0%）/ 输出 $0.06→$0.60（+900.0%）/ 缓存 $0.0003→$0.003（+900.0%）、新增 6 段 overrides；1214:batch 输入 +31.6% / 输出 +11.1% / 缓存 −100.0%；max_completion_tokens 943,718→384,000",
    },
    "Mistral 5 Nano / Flash 开放权重（NemoChonk）": {
        "量": "Nano 95B 总参 / Flash 422B-A24B · license: other｜Nano 57,587（+2,518）/ 3,201 赞（+90，详情；列表 3,169）、Flash 13,604（+610）/ 1,170 赞（+39，列表 1,153）",
    },
    "Google EmbeddingGemma for Biomedicine 开放权重": {
        "量": "医疗多模态嵌入 · 768 维 · HAI-DEF Terms｜主仓 2,804（+104）/ 502 赞（+2）；16 文件",
        "门槛": "第 14 天三仓（GGUF 4,429（+89）、litert-lm 74（0））；官方博客自报 33 项基准中 32 项超基线",
    },
    "Meta Muse Glimmer 1.5 30B 开放权重": {
        "量": "30B dense · BF16 29.8B · Apache-2.0｜主仓 99,263（+8,415）/ 2,444 赞（+119，详情口径）；同族 GGUF 2,316,663 / 638、NVFP4 43,166 / 568",
        "门槛": "?author=meta-models 列表 99,263 / 2,444 追平详情；OpenRouter muse-glimmer-1.5 本期未动",
    },
    "Prime Intellect INTELLECT-4 开放权重": {
        "量": "284B MoE / 13B 激活 · MIT · 1M｜downloads 5,490（+488）/ likes 405（+4）；BF16 1,003（+86）/ 11（+1）",
    },
    "Nex-AGI Nex-IC 开放权重": {
        "量": "半导体 IC 设计多模态 Agent · MIT · 约 749B｜Nex-IC 773（+52）/ 12 赞（0）；Nex-IC-Flash 297（+6）/ 9（−1）",
        "门槛": "OpenRouter nex-agi/nex-ic $0.60/$2.40、262,144 上下文本期未动；同族 Flash 为 license: other",
    },
    "NVIDIA Nemotron-Labs-Cascade-3-30B-A3B 开放权重": {
        "量": "31.6B BF16 · MoE · openmdw-1.1｜downloads 25,566（+1,824）/ likes 1,352（+42）",
        "门槛": "?author=nvidia 列表 1,327（点赞滞后 25）；OpenRouter 491 条仍无对应 id",
    },
    "NVIDIA Nemotron-Labs-Dory2.0-4B 开放权重": {
        "量": "4B 级 · 四仓 BF16 / NVFP4 / GGUF / NVFP4-GGUF · license: other｜GGUF 173,946 / 648、NVFP4 4,408 / 165、BF16 10,308 / 430、NVFP4-GGUF 558 / 6（详情）",
        "门槛": "第 9 期四仓全涨：三仓合计 188,662 / 1,243（+27,548 / +156）、四仓 189,220 / 1,249（+28,106 / +159）；?author=nvidia 列表点赞滞后 1 / 35 / 9 / 13；OpenRouter 491 条未见",
    },
    "Qoder 国际版 / 国内版 MiniMax M4 每日限免": {
        "截止说明": "12/12 24:00（北京）已结束，过 17 天 18 小时 7 分；两版活动页 302,085 / 292,881 字节（同字节、md5 变 9b74caaa / 2f57e378、未摘页）",
    },
    "fal 上线阿里 HappyWan（登录送 2 段）": {
        "量": "页改版：Free generations on fal plans（Starter 5 / Standard 15 / Pro 100 / Max 250 代）｜页 326,468 字节（−204,466、md5 dd645d8f）",
        "截止说明": "12/31 23:59 PT（＝北京 1/1 15:59，距今 2 天；官方逐字 everyone on a plan by Dec 31, 11:59pm PT）；Use them by Jan 31；第 9 天",
        "门槛": "旧「登录送 2 段 480p」「by December 21」整段撤下（December 21 4→0 / 480p 7→0）；Starter/Standard 可用 Meta Muse Video 2, HappyWan, Nano Banana 3，Pro/Max 另含 Seedance 2.5, Flux 3 Max, H3 Max；一次性发放、不结转",
    },
    "电信星辰 MaaS 领 10 亿 Token": {
        "截止说明": "12/15 23:59 期满已结束（已过 15 天）；AIHOT 12/30 页 55 项 / ¥752、卡册 55（+1 / +49）；官方 MaaS 页第 19 期缺口",
        "门槛": "Xing4.1-Preview 权重 11/25 已开放（apache-2.0、59 文件）、下载 9,731（−1,251）",
    },
    "微信小程序云开发送 10 亿 Token": {
        "截止说明": "活动到 12/31（距今 1 天）；核实日 12/30 42 张（未随批 13 张之一按卡片核实日保留）",
    },
    "OpenAI Skydive 假期促销": {
        "量": "60 分钟/周、Default 速度，促销期至 2027-01-02 10:00 PT（北京 1/3 02:00 · 距今 4 天）；第 12 天条款未改",
        "门槛": "帮助页 115,804（−2、md5 变 0a51584e）、促销页 75,582（Updated: 2 days ago）、产品页 431,146（md5 变 aeb479da）；pricing 864,699（md5 d9cedd9c）",
    },
    "腾讯混元 Hy4.1 flash（WorkBuddy 限时免费）": {
        "量": "限时免费至 2027-01-31（媒体口径；按 12/30 距今 32 天）；第 8 天",
        "截止说明": "1/31（IT之家 12/24 14:44 逐字「限时免费至 2027 年 1 月 31 日」· 距今 32 天）",
    },
    "腾讯混元 Hy4.1 flash 开放权重": {
        "量": "220.26B 实测 / INT4 91.74B · 151 文件｜Hy4.1-flash 9,351（+1,392）/ 705 赞（+156）、INT4 4,677（+355）/ 63 赞（0）；两仓合计 14,028 / 768",
        "门槛": "?author=tencent 列表 9,351/682、4,677/63（点赞滞后 23 / 0）；OpenRouter hy4.1-flash:tee $0.60/$2.40/$0.06；lastModified 12/24 08:06Z 未变",
    },
    "百度 ERNIE 5.5 Flash Preview 开放权重": {
        "量": "Apache-2.0 · 280B 总参 / 14B 激活 · 1M｜三仓 27,578 / 2,682 / 6,245（合计 36,505，−877）/ likes 451（+1）",
        "门槛": "ERNIE-Preview −776、BF16 −21、FP8 −80；ERNIE-Base 5,378 / 304（−40）；?author=baidu 仍 43 仓",
    },
    "智谱 GLM-5.4 开放权重": {
        "量": "753.99B / 292 文件 / 282 分片 · GlmLoopForConditionalGeneration｜HF 19,682（+3,185）/ 1,372 赞（+117）；OpenRouter $1.4/$4.4、1M；Devin GLM-5.4 High/Low/Max",
        "门槛": "第 7 天；?author=zai 30 条、?search=GLM-5.4 30 条（首位 AtomicChat 81,931/323）；BF16 22,223/220、FP8 9,982/29、三仓合计 51,887/1,621；glm54.html 239,286",
    },
    "Anthropic Claude Opus 5.6 / Sonnet 5.6": {
        "门槛": "claude.ai Free 默认模型 ≠ 免费 API；定价页 1,490,893（md5 变 39535f31）、Opus 5.6 / Sonnet 5.6 各 3 处、Free 46 处；anthropic_news 349,867（同字节、md5 变 8c4b3a6b、日期 December 30, 2026）；opus56 554,476（md5 e42fc7eb 逐字节未变）；anthropic_engineering 349,163",
    },
    "Anthropic 假期用量翻倍（合格付费档）": {
        "截止说明": "2027-01-03 16:00 PT（官方逐字 until January 3 at 4 p.m. PT）＝ 北京 1/4 08:00 · 距今 5 天；第 8 天",
    },
    "火山引擎 Seedance 2.6 flash 限时 8 折": {
        "截止说明": "个人档 2027-01-14 24:00、企业档 2027-01-31 24:00（官方逐字，UTC+8）· 距今 15 天",
        "门槛": "限时折扣、不是免费额度；企业档比个人档晚 17 天；方舟双份页 1,973,723 字节（+17,961）、时间戳 2026.12.29 17:43:07、新增 Kimi-K3.2-Flash 条目；sf_models 546,748（+344）",
    },
    "智谱 AutoClaw 国内站 M11W4 每周福利（100M Tokens）": {
        "量": "11/29 23:59 已收口；索引页 72,494 字节（103–115 共 13 期同长；md5 1bec256a，与 114 同值）",
        "门槛": "M11W5–M11W9 连续五周 404（11/23–12/30）；M11W8 第 17 天、M11W9 第 15 天；M11W5 第 40 期",
    },
    "阿里 Qwen4-35B-A3B 开放权重（35B 总参 / 3B 激活 / 1M 上下文）": {
        "量": "HF 600,651（+17,987）/ 12,373 赞（+171）；-FP8 552,578（+12,638）/ 1,185（+4）",
        "门槛": "?author=Qwen 40 条、列表与详情同值；OpenRouter qwen4-35b-a3b 输入 $0.02→$0.06（+200.0%）、输出 $0.15→$0.36（+140.0%）、新增 cache_read $0.000003、context 500,000→1,048,576",
    },
    "Qwen4-35B-A3B 的 GGUF 量化版（unsloth 等）": {
        "量": "GGUF 合计 155,392,154（+3,811,648，进 27 / 出 27 / 留 173）｜unsloth 48,935,010（+1,345,864）/ 5,279 赞（+165）",
        "门槛": "倍数 81.47×（48,935,010 ÷ 600,651）；common_delta 4,165,401、进榜 187,908 / 出榜 541,661；top 前六 AtomicChat 21,114,061 等",
    },
    "面壁 MiniCPM5-15B-A2.5B 开放权重（端侧 MoE）": {
        "量": "MiniCPM5 206,791（+12,512）/ 1,443（+11）；GGUF 518,634（+14,703）/ 455（+7）",
    },
    "破晓智能 PHANES AI × 哈工大（深圳）TouchWAM 触觉灵巧操作模型（全栈开源）": {
        "量": "TouchAnything-v2 0 / 6 赞；TouchWAM-Pretrain 214（+5）/ 12；?author= 列表另见 DexJoCo-VA 161/4、HandsOn 114/2、UniVTAC 0/3、Bench2Dex 0/0（created 12/29 01:51Z）",
    },
    "Moonshot Kimi K3.2 Flash": {
        "门槛": "kimi_blog 301,942（+8,735、md5 a524fcd1）新增导航「模型 / Kimi K3.2 Flash 新 / Kimi K3.1 Pro / Kimi K3 / K2.7 Code / K2.6 / K2.5 / 全部模型」；kimi_home 80,031（+122）；moonshot.html 368,128（md5 f1b4efa3）；HF 仍无 K3.2 权重仓",
    },
    "蚂蚁百灵 Ling-3.3-flash 开放权重": {
        "量": "4,141→5,308（+1,167）/ 550→607（+57）；lastModified 2026-12-29T14:01:53Z（窗口内）",
        "门槛": "第 5 期；created 12/24 06:30:25Z、71 文件、safetensors 564,465,283,888、license 空、gated False；?author=inclusionAI 20 条（DT-OCR-1.0 924/27）",
    },
    "腾讯云 TokenHub 新人免费包": {
        "截止说明": "2026-12-31 15:59Z（＝北京 12/31 23:59，距今 1 天）；AIHOT 12/30 新卡 validThrough 2026-12-31T15:59:00.000Z、≈¥50",
        "门槛": "官方页逐字「本期活动时间截至 2026 年 12 月 31 日」「视频生成 免费包 YT-Video-HumanActor 50 积分 1 年」「语言模型 100 万 Tokens 免费体验、有效期 1 年」；页面无「人像视频」字样",
    },
    "腾讯 LIVoice-Simul-4B 开放权重": {
        "量": "流式同传 6.3B · audio-to-audio · gated: auto｜downloads 444（+14）/ likes 33（0）",
    },
    "智谱 GLM-5.3 免费档（OpenRouter）": {
        "门槛": "仍在 :free 14 池内（z-ai/glm-5.3:free $0/$0）；主线 glm-5.3 输入 $0.45→$0.0774（−82.8%）/ 输出 $2→$1.554（−22.3%）/ 缓存 $0→$0.0000765；glm-5.2 输入 −89.5% / 输出 +114.9%",
    },
    "Perplexity Hydra 1 Flash 开放权重": {
        "量": "321B MoE（288 专家取 8）· MIT · FP8-GPTQ · 328 GB｜downloads 4,856（+153）/ likes 389（0）",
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

HEAD = "OpenRouter 491 持平、1214 回原价并启用分时价；fal 改按套餐发免费代次；AIHOT 55 项 / ¥752"
assert len(HEAD) <= 80, len(HEAD)
assert "|" not in HEAD
raw = io.open(HP, encoding="utf-8").read()
assert '"115"' not in raw
idx = raw.rindex("\n}")
add = ',\n "115": "' + HEAD + '"'
raw = raw[:idx] + add + raw[idx:]
io.open(HP, "w", encoding="utf-8", newline="\n").write(raw)
d = json.loads(io.open(HP, encoding="utf-8").read())
assert d["115"] == HEAD and len([k for k in d if k.isdigit()]) == 115
print("headline len =", len(HEAD))
