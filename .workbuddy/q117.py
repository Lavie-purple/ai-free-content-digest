# -*- coding: utf-8 -*-
"""117 期：quick_items.csv 定点更新（不加行）+ headlines.json 追加 "117"。"""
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
        "量": "17 个零价档（:free 14 条、零价 token 18、prompt=0 18、:batch 92、:tee 28）｜489 条全量：进 1 / 出 0 / 留 488",
        "截止说明": "无截止日（动态目录；五格 17/14/18/92/28；:tee 27→28；zero diff / free diff 均空）",
        "门槛": "489（+1：z-ai/glm-5.4:tee）：pricing 12 行全为数字行（Gemini Flash 六行全字段 +100.0%、deepseek-v4.1-flash +160.0%/+145.8%、三条下调）；非价格 12 处（5 条 gpt-5.x 新增 expiration_date 2027-04-01）；expiration_date 19→24、alias 29、is_open_weight 200、is_moderated 144",
    },
    "OpenCode 免费模型清单": {
        "量": "11 个唯一 id（逐条不变）｜页 136,055 字节（−1,143、md5 7f94504b）",
        "截止说明": "无截止日；Free models 段 11 条；limited time 14 处（减 2）",
        "门槛": "删 GLM 5.3 Fast 与 Kimi K3.1 Pro Fast 付费条目；Prices double on January 1, 2027 兑现（$0.50/$9.00→$1.00/$18.00、$0.50/$6.00→$1.00/$12.00）；50% off 折扣句到期删除；-free 池零变动",
    },
    "Google Antigravity 个人免费档": {
        "量": "$0/month · 免费档 2 个模型（Gemini Helium + Gemini Hydrogen）｜/pricing 310,376 字节（同字节、md5 e80686b5）",
        "截止说明": "无结束日；/pricing 同字节、可见文本零 diff；ag_home 245,956 同字节零 diff",
        "门槛": "$19.99 / From $99.99；周配额仍无数字（第 40 期）；两页均只换 md5、文本未动",
    },
    "Google Antigravity 科研/安全 6 个月免费档": {
        "量": "官方逐字 free of charge for 6 months（起点为获批日）｜/pricing 310,376 字节（同字节、md5 e80686b5）",
        "截止说明": "6 个月（起点是获批日）",
        "门槛": "以申请通过为准，未给统一截止日；/pricing 与 ag_home 可见文本零 diff（第 40 期）",
    },
    "腾讯混元 Hy4 flash（WorkBuddy 内限免）": {
        "量": "三仓 28,327 / 3,258 / 4,083（合计 35,668，−136）/ likes 693（0）",
        "截止说明": "12/31（官方公众号逐字「延期至 12月31日」· 已过 1 天）；未见再延期",
        "门槛": "Hy4-flash −155、FP8 −6、base +25；点赞全平；lastModified 12/23 12:35–12:38Z 全平；第 53 天",
    },
    "腾讯混元 Hy4 flash 开放权重": {
        "量": "220.25B 实测 · 激活 11.3B + 0.43B · 1M｜三仓 35,668 / 693；全族五仓 53,060 / 918",
        "门槛": "全族点赞 918（0）；Hy4-flash −155、Hy4-base −13、flash-base +25、flash-FP8 −6；许可 Apache 2.0 派生 + §10",
    },
    "腾讯混元 Hy4（770B）开放权重": {
        "量": "770B 总参 / 激活 49B + 视觉 1.23B · 1M 上下文｜两仓 15,813 / 1,757（合计 17,570，+77）/ likes 211 + 15（226，+1）",
        "门槛": "Hy4 +90、Hy4-base −13；点赞 211（+1）/ 15（0）；BF16 约 1.5TB、FP8 约 770GB",
    },
    "腾讯 Hy4 flash 进入 OpenRouter 目录（付费 · 标价五折）": {
        "量": "本期不在变动表：tencent/hy4-flash 维持 $0.05 / $0.2 / $0.003；hy4.1-flash:tee $0.60 / $2.40 / $0.06",
        "门槛": "context 1,048,576、max_completion 943,718 同上期；主行未动",
    },
    "Cognition Devin SWE-2.1 限免": {
        "截止说明": "付费档无截止日（官方逐字 free with no end date）；试用档已过 23 天 2 小时 8 分；页 746,611 字节（同字节、md5 变 e498f88e）、pricing 404 第 23 期",
    },
    "Thinking Machines Inkling 2 Mini 开放权重": {
        "量": "26.4B 总参 / 3.4B 激活 · 预训练基座同期开放｜Inkling-2-Mini 444,071（−9,187）/ 5,118 赞（+6，详情口径）",
        "门槛": "?author=tmlab 列表 5,118 同值；Base 仓 19,679（+657）/ 710（+1）、created 12/9 21:59:57Z、apache-2.0",
    },
    "MiniMax H3-Image 4K 五折（官方页）": {
        "量": "第二版第 45 天仍在架：页 289,188（同字节、md5 变 1d251ba2）；可见文本零 diff、无日期；列表 1,175,350（+20,862）/ 1,726 赞（+3）",
    },
    "DeepSeek V4.1-Flash-1214 开放权重": {
        "量": "MIT · 763.2B 总参（safetensors 实算）· 1M｜downloads 279,586（+10,952）/ likes 5,750（+37）",
        "门槛": "OpenRouter 1214 本期不在变动表：$0.15 / $0.60 / $0.003 + 6 段 overrides；1214:batch $0.05 / $0.15 / $0；deepseek_pricing 29,632 同字节换 md5 74b10ea6",
    },
    "Mistral 5 Nano / Flash 开放权重（NemoChonk）": {
        "量": "Nano 95B 总参 / Flash 422B-A24B · license: other｜Nano 63,506（+3,123）/ 3,317 赞（+29，详情）、Flash 15,021（+752）/ 1,210 赞（+7）",
        "门槛": "?author=mistralai 列表 3,311 / 1,207（滞后 6 / 3）；lastModified 12/21 与 12/18 未变",
    },
    "Google EmbeddingGemma for Biomedicine 开放权重": {
        "量": "医疗多模态嵌入 · 768 维 · HAI-DEF Terms｜主仓 2,975（+72）/ 506 赞（+2）；16 文件",
        "门槛": "第 16 天三仓（GGUF 4,659（+117）、litert-lm 74（0））；列表点赞 504 滞后 2",
    },
    "Meta Muse Glimmer 1.5 30B 开放权重": {
        "量": "30B dense · BF16 29.8B · Apache-2.0｜主仓 115,570（+8,917）/ 2,617 赞（+27，详情与列表同值）；同族 GGUF 2,640,274 / 649、NVFP4 48,823 / 598",
        "门槛": "GGUF +168,606 / +5；NVFP4 +2,715 / 0；OpenRouter muse-glimmer-1.5 本期未动",
    },
    "Prime Intellect INTELLECT-4 开放权重": {
        "量": "284B MoE / 13B 激活 · MIT · 1M｜downloads 6,305（+392）/ likes 412（+3）；BF16 1,122（+50）/ 11（0）",
    },
    "Nex-AGI Nex-IC 开放权重": {
        "量": "半导体 IC 设计多模态 Agent · MIT · 约 749B｜Nex-IC 897（+61）/ 12 赞（0）；Nex-IC-Flash 323（+19）/ 9（0）",
        "门槛": "OpenRouter nex-agi/nex-ic $0.60/$2.40、262,144 上下文本期未动；同族 Flash 为 license: other",
    },
    "NVIDIA Nemotron-Labs-Cascade-3-30B-A3B 开放权重": {
        "量": "31.6B BF16 · MoE · openmdw-1.1｜downloads 29,808（+2,553）/ likes 1,468（+19）",
        "门槛": "?author=nvidia 列表 1,467（滞后 1）；OpenRouter 489 条仍无对应 id",
    },
    "NVIDIA Nemotron-Labs-Dory2.0-4B 开放权重": {
        "量": "4B 级 · 四仓 BF16 / NVFP4 / GGUF / NVFP4-GGUF · license: other｜GGUF 227,064 / 756、NVFP4 5,519 / 203、BF16 14,275 / 477、NVFP4-GGUF 4,064 / 14（列表）",
        "门槛": "第 11 期：三仓合计 246,858 / 1,436（+23,244 / +45）、四仓 250,922 / 1,450（+25,239 / +48）；NVFP4-GGUF 详情未单取；四仓 lastModified 12/31 06:02–06:17Z 早于窗口",
    },
    "Qoder 国际版 / 国内版 MiniMax M4 每日限免": {
        "截止说明": "12/12 24:00（北京）已结束，过 19 天 18 小时 7 分；.com 302,085（md5 9b74caaa，与 qoder_m4b 同值）、.cn 292,881（md5 2f57e378）、qoder_events 404 第 11 天",
    },
    "fal 上线阿里 HappyWan（登录送 2 段）": {
        "量": "页 314,888 字节（−9,225、md5 e160a45a）；Free generations 5→7",
        "截止日": "2027-01-08",
        "截止说明": "1/7 23:59 PT（＝北京 1/8 15:59，距今 7 天；官方逐字 by Jan 7, 11:59pm PT）；免费代次用至 1/31；第 11 天",
        "门槛": "换 New Year offer（12 月已领的不再给）；Launch offer 2→0、Dec 31 2→0、New Year 0→2、Jan 7 0→2、50% off 4→2、Meta Muse Video 2 18→12",
    },
    "电信星辰 MaaS 领 10 亿 Token": {
        "截止说明": "12/15 23:59 期满已结束（已过 17 天）；AIHOT 1/1 页 49 项 / ¥686；官方 MaaS 页第 21 期缺口",
        "门槛": "Xing4.1-Preview 权重 11/25 已开放、下载 6,102（−1,673）；新仓 Xing4.1-Flash created 12/30 07:27:12Z（399 / 84）",
    },
    "微信小程序云开发送 10 亿 Token": {
        "截止日": "2027-06-30",
        "截止说明": "成长计划三期新卡到 6/30（6/30 23:59 北京 · 距今 180 天）；两张新卡 1/1 核实",
    },
    "OpenAI Skydive 假期促销": {
        "量": "60 分钟/周、Default 速度，促销期至 2027-01-02 10:00 PT（北京 1/3 02:00 · 距今 2 天）；第 14 天条款未改",
        "门槛": "帮助页 115,988（−3、md5 3c0a3ef0，Updated: yesterday）、促销页 75,562（−54、md5 986987ad）、产品页 431,292（+759）；pricing 864,825（+125）；Astra 584,038（+179）",
    },
    "腾讯混元 Hy4.1 flash（WorkBuddy 限时免费）": {
        "量": "限时免费至 2027-01-31（媒体口径；按 1/1 距今 30 天）；第 10 天",
        "截止说明": "1/31（IT之家 12/24 14:44 逐字「限时免费至 2027 年 1 月 31 日」· 距今 30 天）",
    },
    "腾讯混元 Hy4.1 flash 开放权重": {
        "量": "220.26B 实测 / INT4 91.74B · 151 文件｜Hy4.1-flash 12,120（+1,439）/ 763 赞（+7）、INT4 5,671（+290）/ 68 赞（+1）；两仓 17,791 / 831",
        "门槛": "?author=tencent 列表 12,120/759、5,671/68（点赞滞后 4 / 0）；OpenRouter hy4.1-flash 本期未动；lastModified 12/24 08:06Z 未变",
    },
    "百度 ERNIE 5.5 Flash Preview 开放权重": {
        "量": "Apache-2.0 · 280B 总参 / 14B 激活 · 1M｜三仓 25,708 / 2,442 / 5,936（合计 34,086，−1,145）/ likes 455（0）",
        "门槛": "ERNIE-Preview −895、FP8 −84、BF16 −166；ERNIE-Base 5,119（−212）/ 305（0）；?author=baidu 仍 43 仓",
    },
    "智谱 GLM-5.4 开放权重": {
        "量": "753.99B / 292 文件 / 282 分片 · GlmLoopForConditionalGeneration｜HF 26,325（+2,983）/ 1,460 赞（+10）；OpenRouter 新增 :tee $1.4/$4.4、262,144",
        "门槛": "第 9 天；?author=zai 30 条（主仓列表 1,453 滞后 7）、?search=GLM-5.4 30 条（首位 AtomicChat 101,620/392）；BF16 26,509/224、FP8 13,189/33、三仓 66,023/1,717；glm54.html 239,286 同字节换 md5 e0e957f9",
    },
    "Anthropic Claude Opus 5.6 / Sonnet 5.6": {
        "门槛": "claude.ai Free 默认模型 ≠ 免费 API；定价页 1,490,893（md5 af617e21、文本零 diff）、Opus 5.6 / Sonnet 5.6 各 3 处、Free 46 处；anthropic_news 349,863（−4、md5 0a00d1e1、日期 January 1, 2027）；opus56 554,476（md5 a46b3b36）；anthropic_engineering 349,163（md5 1ca83927）",
    },
    "Anthropic 假期用量翻倍（合格付费档）": {
        "截止说明": "2027-01-03 16:00 PT（官方逐字 until January 3 at 4 p.m. PT）＝ 北京 1/4 08:00 · 距今 3 天；第 10 天",
    },
    "火山引擎 Seedance 2.6 flash 限时 8 折": {
        "截止说明": "个人档 2027-01-14 24:00、企业档 2027-01-31 24:00（官方逐字，UTC+8）· 距今 13 天",
        "门槛": "限时折扣、不是免费额度；volcengine.html 仍 JS 骨架壳（1,088,948、md5 fe152341、文本零 diff）；volcengine_free.html 1,973,723 同字节完整；sf_models 545,223（−1,525）旧 Key 公告已随 1/1 00:00 消失",
    },
    "智谱 AutoClaw 国内站 M11W4 每周福利（100M Tokens）": {
        "量": "11/29 23:59 已收口；索引页 72,494 字节（103–117 共 15 期同长；md5 1bec256a 逐字节未变）",
        "门槛": "M11W5–M11W9 连续五周 404；M11W5 第 42 期、M11W8 第 19 天、M11W9 第 17 天",
    },
    "阿里 Qwen4-35B-A3B 开放权重（35B 总参 / 3B 激活 / 1M 上下文）": {
        "量": "HF 639,930（+19,724）/ 12,725 赞（+124）；-FP8 576,390（+11,794）/ 1,193（+1）",
        "门槛": "?author=Qwen 列表 12,660（滞后 65）；OpenRouter qwen4-35b-a3b 本期不在变动表：$0.02 / $0.15、context 500,000",
    },
    "Qwen4-35B-A3B 的 GGUF 量化版（unsloth 等）": {
        "量": "GGUF 合计 169,523,239（+4,469,943，进 17 / 出 17 / 留 183）｜unsloth 52,172,787（+1,557,499）/ 5,480 赞（+86）",
        "门槛": "倍数 81.53×（52,172,787 ÷ 639,930）；common_delta 4,847,495、进榜 448,896 / 出榜 826,448；top 前六 AtomicChat 22,086,841 等",
    },
    "面壁 MiniCPM5-15B-A2.5B 开放权重（端侧 MoE）": {
        "量": "MiniCPM5 218,511（+8,556）/ 1,461（+8）；GGUF 547,401（+16,627）/ 463（+1）",
    },
    "破晓智能 PHANES AI × 哈工大（深圳）TouchWAM 触觉灵巧操作模型（全栈开源）": {
        "量": "TouchAnything-v2 0 / 6 赞；TouchWAM-Pretrain 233（+11）/ 12；?author= 列表另见 DexJoCo-VA 166/4、HandsOn 114/2、UniVTAC 0/3、Bench2Dex 0/1",
    },
    "Moonshot Kimi K3.2 Flash": {
        "门槛": "kimi_blog 301,775 同字节换 md5 17432e75、kimi_home 80,035 同 md5 ec2137ff、moonshot.html 368,157 同字节换 md5 942ccd56；OpenRouter moonshotai/kimi-k3.2-flash 仍在；HF 仍无 K3.2 权重仓",
    },
    "蚂蚁百灵 Ling-3.3-flash 开放权重": {
        "量": "6,402→7,607（+1,205）/ 656→674（+67）；lastModified 2026-12-29T14:01:53Z（未变）",
        "门槛": "第 7 期；created 12/24 06:30:25Z、71 文件、safetensors 564,465,283,888、tags license:mit（顶层空）、gated False；?author=inclusionAI 20 条（新增 Ling-3.3-flash-mxfp4 0/2、LLaDA3.0-Air-Preview 214/43）",
    },
    "腾讯云 TokenHub 新人免费包": {
        "截止说明": "2026-12-31 15:59Z（＝北京 12/31 23:59，已过 1 天、已下架）；AIHOT 1/1 49 项 / ¥686、该卡随 6 张 12/31 到期卡下架",
        "门槛": "官方页逐字「本期活动时间截至 2026 年 12 月 31 日」「视频生成 免费包 YT-Video-HumanActor 50 积分 1 年」「语言模型 100 万 Tokens 免费体验、有效期 1 年」",
    },
    "腾讯 LIVoice-Simul-4B 开放权重": {
        "量": "流式同传 6.3B · audio-to-audio · gated: auto｜downloads 489（+7）/ likes 34（+1）",
    },
    "智谱 GLM-5.3 免费档（OpenRouter）": {
        "门槛": "仍在 :free 14 池内（z-ai/glm-5.3:free $0/$0）；glm-5.3 / glm-5.2 本期不在 pricing 变动表",
    },
    "Perplexity Hydra 1 Flash 开放权重": {
        "量": "321B MoE（288 专家取 8）· MIT · FP8-GPTQ · 328 GB｜downloads 5,048（+86）/ likes 389（0）",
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

HEAD = "OpenRouter 489 进 glm-5.4:tee；AIHOT 49 项 / ¥686；OpenCode 删付费 fast 条目、-free 11 条不变"
assert len(HEAD) <= 80, len(HEAD)
assert "|" not in HEAD
raw = io.open(HP, encoding="utf-8").read()
assert '"117"' not in raw
idx = raw.rindex("\n}")
add = ',\n "117": "' + HEAD + '"'
raw = raw[:idx] + add + raw[idx:]
io.open(HP, "w", encoding="utf-8", newline="\n").write(raw)
d = json.loads(io.open(HP, encoding="utf-8").read())
assert d["117"] == HEAD and len([k for k in d if k.isdigit()]) == 117
print("headline len =", len(HEAD))
