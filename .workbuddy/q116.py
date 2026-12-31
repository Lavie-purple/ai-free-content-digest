# -*- coding: utf-8 -*-
"""116 期：quick_items.csv 定点更新（不加行）+ headlines.json 追加 "116"。"""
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
        "量": "17 个零价档（:free 14 条、零价 token 18、prompt=0 18、:batch 92、:tee 27）｜488 条全量：进 0 / 出 3 / 留 488",
        "截止说明": "无截止日（动态目录；五格 17/14/18/92/27；:batch 93→92；zero diff / free diff 均空）",
        "门槛": "488（−3：microsoft/phi-4、codestral-2508、codestral-2508:batch 到期摘除）：pricing 12 行变动（10 数字 + 2 仅字段）；qwen4-35b-a3b 撤回上期 +200%/+140% 并删缓存；beam 三项 +108.0%~+166.7%、deepseek-v4-pro +25.0%~+52.9%；expiration_date 22→19、alias 29、is_open_weight 199、is_moderated 143",
    },
    "OpenCode 免费模型清单": {
        "量": "11 个唯一 id（新增 crux-alpha-free）｜页 137,198 字节（+719、md5 1547609c）",
        "截止说明": "无截止日；Free models 段 11 条；limited time 16 处",
        "门槛": "新增 Crux-Alpha Free：限时试用、禁敏感数据、美国不可用；原始 -free 12 处、Trial use only 3、stealth model 4；SubQ Savant 仍付费",
    },
    "Google Antigravity 个人免费档": {
        "量": "$0/month · 免费档 2 个模型（Gemini Helium + Gemini Hydrogen）｜/pricing 310,376 字节（同字节、md5 3f18db24）",
        "截止说明": "无结束日；/pricing 同字节、可见文本零 diff；ag_home 245,956 同字节零 diff",
        "门槛": "$19.99 / From $99.99；Antigravity Mobile 6 处、Android 14 / iOS 4 / Google Play 4 / App Store 3；周配额仍无数字（第 39 期）",
    },
    "Google Antigravity 科研/安全 6 个月免费档": {
        "量": "官方逐字 free of charge for 6 months（起点为获批日）｜/pricing 310,376 字节（同字节、md5 3f18db24）",
        "截止说明": "6 个月（起点是获批日）",
        "门槛": "以申请通过为准，未给统一截止日；/pricing 可见文本零 diff；ag_home 245,956 零 diff",
    },
    "腾讯混元 Hy4 flash（WorkBuddy 内限免）": {
        "量": "三仓 28,482 / 3,264 / 4,058（合计 35,804，−152）/ likes 693（+2）",
        "截止说明": "12/31（官方公众号逐字「延期至 12月31日」· 距今 0 天，当日到期）",
        "门槛": "Hy4-flash 630（+2）、Hy4-flash-FP8 30（0）、Hy4-flash-base 33（0）；三仓下载一跌两涨；lastModified 12/23 12:35–12:38Z 全平；第 52 天",
    },
    "腾讯混元 Hy4 flash 开放权重": {
        "量": "220.25B 实测 · 激活 11.3B + 0.43B · 1M｜三仓 35,804 / 693；全族五仓合计 53,297 / 918",
        "门槛": "全族点赞 918（+6）；许可 Apache 2.0 派生 + §10；Hy4-flash −186、base −34、flash-base +17、flash-FP8 +17",
    },
    "腾讯混元 Hy4（770B）开放权重": {
        "量": "770B 总参 / 激活 49B + 视觉 1.23B · 1M 上下文｜两仓 15,723 / 1,770（合计 17,493，+67）/ likes 210 + 15（225，+4）",
        "门槛": "Hy4 下载 +101、Hy4-base −34；点赞 210 / 15；全族五仓 53,297 / 918；BF16 约 1.5TB、FP8 约 770GB",
    },
    "腾讯 Hy4 flash 进入 OpenRouter 目录（付费 · 标价五折）": {
        "量": "本期不在变动表：tencent/hy4-flash 维持 $0.05 / $0.2 / $0.003；hy4.1-flash:tee $0.60 / $2.40 / $0.06",
        "门槛": "context 1,048,576、max_completion 943,718 同上期；主行未动，与 :tee 价差同上期",
    },
    "Cognition Devin SWE-2.1 限免": {
        "截止说明": "付费档无截止日（官方逐字 free with no end date）；试用档北京 12/9 15:59 转收费（已过 22 天 2 小时 8 分）；页 746,611 字节（同字节、md5 变 6043f1f8）、GLM-5.4 仍 6 处；pricing 404 第 22 期",
    },
    "Thinking Machines Inkling 2 Mini 开放权重": {
        "量": "26.4B 总参 / 3.4B 激活 · 预训练基座同期开放｜Inkling-2-Mini 453,258（−13,136）/ 5,112 赞（+36，详情口径）",
        "门槛": "?author=tmlab 列表 5,112 同值；Base 仓 19,022（+748）/ 709（+3）、created 12/9 21:59:57Z、apache-2.0",
    },
    "MiniMax H3-Image 4K 五折（官方页）": {
        "量": "第二版第 44 天仍在架：页 289,188（同字节、md5 变 76f53216）；1660 2 处、2026-11-18 0 命中；4K 14 处、5 折 4 / 5折 12；列表 1,154,488（+15,938）/ 1,723 赞",
    },
    "DeepSeek V4.1-Flash-1214 开放权重": {
        "量": "MIT · 763.2B 总参（safetensors 实算）· 1M｜downloads 268,634（+12,302）/ likes 5,713（+117）",
        "门槛": "OpenRouter 1214 本期不在变动表：$0.15 / $0.60 / $0.003 + 6 段 overrides；1214:batch $0.05 / $0.15 / $0、max_completion 384,000；deepseek_pricing 29,632 逐字节未变",
    },
    "Mistral 5 Nano / Flash 开放权重（NemoChonk）": {
        "量": "Nano 95B 总参 / Flash 422B-A24B · license: other｜Nano 60,383（+2,796）/ 3,288 赞（+87，详情）、Flash 14,269（+665）/ 1,203 赞（+33）",
    },
    "Google EmbeddingGemma for Biomedicine 开放权重": {
        "量": "医疗多模态嵌入 · 768 维 · HAI-DEF Terms｜主仓 2,903（+99）/ 504 赞（+2）；16 文件",
        "门槛": "第 15 天三仓（GGUF 4,542（+113）、litert-lm 74（0））；官方博客自报 33 项基准中 32 项超基线",
    },
    "Meta Muse Glimmer 1.5 30B 开放权重": {
        "量": "30B dense · BF16 29.8B · Apache-2.0｜主仓 106,653（+7,390）/ 2,590 赞（+146，详情口径）；同族 GGUF 2,471,668 / 644、NVFP4 46,108 / 598",
        "门槛": "?author=meta-models 列表 2,557（滞后 33）；OpenRouter muse-glimmer-1.5 本期未动",
    },
    "Prime Intellect INTELLECT-4 开放权重": {
        "量": "284B MoE / 13B 激活 · MIT · 1M｜downloads 5,913（+423）/ likes 409（+4）；BF16 1,072（+69）/ 11（0）",
    },
    "Nex-AGI Nex-IC 开放权重": {
        "量": "半导体 IC 设计多模态 Agent · MIT · 约 749B｜Nex-IC 836（+63）/ 12 赞（0）；Nex-IC-Flash 304（+7）/ 9（0）",
        "门槛": "OpenRouter nex-agi/nex-ic $0.60/$2.40、262,144 上下文本期未动；同族 Flash 为 license: other",
    },
    "NVIDIA Nemotron-Labs-Cascade-3-30B-A3B 开放权重": {
        "量": "31.6B BF16 · MoE · openmdw-1.1｜downloads 27,255（+1,689）/ likes 1,449（+97）",
        "门槛": "?author=nvidia 列表 1,430（点赞滞后 19）；OpenRouter 488 条仍无对应 id",
    },
    "NVIDIA Nemotron-Labs-Dory2.0-4B 开放权重": {
        "量": "4B 级 · 四仓 BF16 / NVFP4 / GGUF / NVFP4-GGUF · license: other｜GGUF 206,344 / 722、NVFP4 5,023 / 199、BF16 12,247 / 470、NVFP4-GGUF 2,069 / 11（详情）",
        "门槛": "第 10 期四仓全涨：三仓合计 223,614 / 1,391（+34,952 / +148）、四仓 225,683 / 1,402（+36,463 / +153）；?author=nvidia 列表点赞滞后 3 / 17 / 2 / 1；lastModified 12/31 06:02–06:17Z 进窗口",
    },
    "Qoder 国际版 / 国内版 MiniMax M4 每日限免": {
        "截止说明": "12/12 24:00（北京）已结束，过 18 天 18 小时 7 分；.com 302,085（md5 1cc19f58）、.cn 292,881（md5 2f57e378）、qoder_m4b 同字节同 md5 9b74caaa（未摘页）",
    },
    "fal 上线阿里 HappyWan（登录送 2 段）": {
        "量": "页 324,113 字节（−2,355、md5 fae42640）；Free generations on fal plans 未变",
        "截止说明": "12/31 23:59 PT（＝北京 1/1 15:59，距今 1 天；官方逐字 everyone on a plan by Dec 31, 11:59pm PT）；Use them by Jan 31；第 10 天",
        "门槛": "文案再改写（HappyWan 155→143、45 seconds 27→22、Wan 4.0 27→25）；条款词未变（Launch offer 2 / Dec 31 11:59pm PT 2 / Jan 31 2 / Try HappyWan 3 / 50% off 4）",
    },
    "电信星辰 MaaS 领 10 亿 Token": {
        "截止说明": "12/15 23:59 期满已结束（已过 16 天）；AIHOT 12/31 页 53 项 / ¥751、另 2 张下架；官方 MaaS 页第 20 期缺口",
        "门槛": "Xing4.1-Preview 权重 11/25 已开放、下载 7,775（−1,956）；新仓 Xing4.1-Flash created 12/30 07:27:12Z（0 / 65）",
    },
    "微信小程序云开发送 10 亿 Token": {
        "截止说明": "活动到 12/31（距今 0 天，当日到期）；核实日 12/31 44 张",
    },
    "OpenAI Skydive 假期促销": {
        "量": "60 分钟/周、Default 速度，促销期至 2027-01-02 10:00 PT（北京 1/3 02:00 · 距今 3 天）；第 13 天条款未改",
        "门槛": "帮助页 115,991（+187、md5 dbea2d0d）、促销页 75,616（Updated: 13 hours ago）、产品页 430,533（md5 b5e12d77）；pricing 864,700（md5 243c2c67）；Astra 583,859",
    },
    "腾讯混元 Hy4.1 flash（WorkBuddy 限时免费）": {
        "量": "限时免费至 2027-01-31（媒体口径；按 12/31 距今 31 天）；第 9 天",
        "截止说明": "1/31（IT之家 12/24 14:44 逐字「限时免费至 2027 年 1 月 31 日」· 距今 31 天）",
    },
    "腾讯混元 Hy4.1 flash 开放权重": {
        "量": "220.26B 实测 / INT4 91.74B · 151 文件｜Hy4.1-flash 10,681（+1,330）/ 756 赞（+51）、INT4 5,381（+704）/ 67 赞（+4）；两仓合计 16,062 / 823",
        "门槛": "?author=tencent 列表 10,681/752、5,381/67（点赞滞后 4 / 0）；OpenRouter hy4.1-flash:tee $0.60/$2.40/$0.06；lastModified 12/24 08:06Z 未变",
    },
    "百度 ERNIE 5.5 Flash Preview 开放权重": {
        "量": "Apache-2.0 · 280B 总参 / 14B 激活 · 1M｜三仓 26,603 / 2,526 / 6,102（合计 35,231，−1,274）/ likes 455（+4）",
        "门槛": "ERNIE-Preview −975、BF16 −143、FP8 −156；ERNIE-Base 5,331 / 305（−47 / +1）；?author=baidu 仍 43 仓",
    },
    "智谱 GLM-5.4 开放权重": {
        "量": "753.99B / 292 文件 / 282 分片 · GlmLoopForConditionalGeneration｜HF 23,342（+3,660）/ 1,450 赞（+78）；OpenRouter $1.4/$4.4、1M；Devin GLM-5.4 High/Low/Max",
        "门槛": "第 8 天；?author=zai 30 条、?search=GLM-5.4 30 条（首位 AtomicChat 92,947/378）；BF16 24,565/224、FP8 11,625/31、三仓合计 59,532/1,705；lastModified 12/31 05:21Z 进窗口",
    },
    "Anthropic Claude Opus 5.6 / Sonnet 5.6": {
        "门槛": "claude.ai Free 默认模型 ≠ 免费 API；定价页 1,490,893（md5 55d84a9d）、Opus 5.6 / Sonnet 5.6 各 3 处、Free 46 处；anthropic_news 349,867（同字节、md5 e66271be、日期 December 31, 2026）；opus56 554,476（md5 e42fc7eb 逐字节未变）；anthropic_engineering 349,163",
    },
    "Anthropic 假期用量翻倍（合格付费档）": {
        "截止说明": "2027-01-03 16:00 PT（官方逐字 until January 3 at 4 p.m. PT）＝ 北京 1/4 08:00 · 距今 4 天；第 9 天",
    },
    "火山引擎 Seedance 2.6 flash 限时 8 折": {
        "截止说明": "个人档 2027-01-14 24:00、企业档 2027-01-31 24:00（官方逐字，UTC+8）· 距今 14 天",
        "门槛": "限时折扣、不是免费额度；volcengine.html 退化为 JS 骨架壳（1,088,948、md5 7e8ce59a）；volcengine_free.html 1,973,723 同字节完整；原始脚本 8折 12、2027-01-14 2、0.24 8；sf_models 546,748 同字节",
    },
    "智谱 AutoClaw 国内站 M11W4 每周福利（100M Tokens）": {
        "量": "11/29 23:59 已收口；索引页 72,494 字节（103–116 共 14 期同长；md5 1bec256a 逐字节未变）",
        "门槛": "M11W5–M11W9 连续五周 404；M11W8 第 18 天、M11W9 第 16 天；M11W5 第 41 期",
    },
    "阿里 Qwen4-35B-A3B 开放权重（35B 总参 / 3B 激活 / 1M 上下文）": {
        "量": "HF 620,206（+19,555）/ 12,601 赞（+228）；-FP8 564,596（+12,018）/ 1,192（+7）",
        "门槛": "?author=Qwen 列表 12,571（滞后 30）；OpenRouter qwen4-35b-a3b 输入 $0.06→$0.02（−66.7%）、输出 $0.36→$0.15（−58.3%）、缓存 $0.000003 删除、context 1,048,576→500,000",
    },
    "Qwen4-35B-A3B 的 GGUF 量化版（unsloth 等）": {
        "量": "GGUF 合计 165,053,296（+9,661,142，进 49 / 出 49 / 留 151）｜unsloth 50,615,288（+1,680,278）/ 5,394 赞（+115）",
        "门槛": "倍数 81.61×（50,615,288 ÷ 620,206）；common_delta 5,008,463、进榜 5,386,048 / 出榜 733,369；top 前六 AtomicChat 21,597,927 等",
    },
    "面壁 MiniCPM5-15B-A2.5B 开放权重（端侧 MoE）": {
        "量": "MiniCPM5 209,955（+3,164）/ 1,453（+10）；GGUF 530,774（+12,140）/ 462（+7）",
    },
    "破晓智能 PHANES AI × 哈工大（深圳）TouchWAM 触觉灵巧操作模型（全栈开源）": {
        "量": "TouchAnything-v2 0 / 6 赞；TouchWAM-Pretrain 222（+8）/ 12；?author= 列表另见 DexJoCo-VA 166/4、HandsOn 114/2、UniVTAC 0/3、Bench2Dex 0/1",
    },
    "Moonshot Kimi K3.2 Flash": {
        "门槛": "kimi_blog 301,775（−167、md5 20accdd7）行业解决方案 4 处、金融行业解决方案 0；kimi_home 80,035（+4）；moonshot.html 368,157（+29）；OpenRouter moonshotai/kimi-k3.2-flash 仍在；HF 仍无 K3.2 权重仓",
    },
    "蚂蚁百灵 Ling-3.3-flash 开放权重": {
        "量": "5,308→6,402（+1,094）/ 607→656（+49）；lastModified 2026-12-29T14:01:53Z（未变）",
        "门槛": "第 6 期；created 12/24 06:30:25Z、71 文件、safetensors 564,465,283,888、license 空、gated False；?author=inclusionAI 20 条（LLaDA3.0-Air-Preview 0/41 新、DT-OCR-1.0 1,980/33、Duo-1.2-distill 15,918/7）",
    },
    "腾讯云 TokenHub 新人免费包": {
        "截止说明": "2026-12-31 15:59Z（＝北京 12/31 23:59，距今 0 天，当日到期）；AIHOT 12/31 53 项 / ¥751、该卡 position 21",
        "门槛": "官方页逐字「本期活动时间截至 2026 年 12 月 31 日」「视频生成 免费包 YT-Video-HumanActor 50 积分 1 年」「语言模型 100 万 Tokens 免费体验、有效期 1 年」；页面无「人像视频」字样",
    },
    "腾讯 LIVoice-Simul-4B 开放权重": {
        "量": "流式同传 6.3B · audio-to-audio · gated: auto｜downloads 482（+38）/ likes 33（0）",
    },
    "智谱 GLM-5.3 免费档（OpenRouter）": {
        "门槛": "仍在 :free 14 池内（z-ai/glm-5.3:free $0/$0）；glm-5.3 / glm-5.2 本期不在 pricing 变动表（上期回落已坐实）",
    },
    "Perplexity Hydra 1 Flash 开放权重": {
        "量": "321B MoE（288 专家取 8）· MIT · FP8-GPTQ · 328 GB｜downloads 4,962（+106）/ likes 389（0）",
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

HEAD = "OpenRouter 488（出 3 条 12/31 到期）；AIHOT 53 项 / ¥751；OpenCode 新增 crux-alpha-free"
assert len(HEAD) <= 80, len(HEAD)
assert "|" not in HEAD
raw = io.open(HP, encoding="utf-8").read()
assert '"116"' not in raw
idx = raw.rindex("\n}")
add = ',\n "116": "' + HEAD + '"'
raw = raw[:idx] + add + raw[idx:]
io.open(HP, "w", encoding="utf-8", newline="\n").write(raw)
d = json.loads(io.open(HP, encoding="utf-8").read())
assert d["116"] == HEAD and len([k for k in d if k.isdigit()]) == 116
print("headline len =", len(HEAD))
