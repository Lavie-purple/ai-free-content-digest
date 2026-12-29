# -*- coding: utf-8 -*-
"""114 期：quick_items.csv 定点更新（不加行）+ headlines.json 追加 "114"。"""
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
        "量": "17 个零价档（:free 14 条、零价 token 18、prompt=0 18、:batch 93、:tee 27）｜491 条全量：进 0 / 出 5 / 留 491",
        "截止说明": "无截止日（动态目录；五格 17/14/18/93/27；出 5 条均为 expiration_date 2026-12-28 到期下架）",
        "门槛": "491 条（−5）：出 5 条到期下架（ opus-4.1:batch / gemini-2.5-pro-preview / gemini-3-pro-image-preview / gemini-3.1-flash-image-preview / gemini-3.1-flash-lite-preview）；pricing 9 行变动（8 数字 + muse-wonder 仅增 web_search）；expiration_date 26→21、alias 29、is_open_weight 200、is_moderated 143→142",
    },
    "OpenCode 免费模型清单": {
        "量": "10 个唯一 id（2026-12-29 实读）｜页 136,479 字节（+777、md5 f2815e69）",
        "截止说明": "无截止日；免费段 10 个唯一 id 不变；limited time 15 处",
        "门槛": "原始 HTML -free 11 处、Free models 4 处全同；新增付费 SubQ Savant 1.5 / 1.4（不进免费池）、数据留存 30 天",
    },
    "Google Antigravity 个人免费档": {
        "量": "$0/month · 免费档 2 个模型（Gemini Helium + Gemini Hydrogen）｜/pricing 311,663 字节（+15,358、md5 1ad53cfd）",
        "截止说明": "无结束日；/pricing 200 复核成立（$0/month、Models included 6 处、Helium/Hydrogen 各 7 处）；新增 Get Antigravity Mobile（Android / iOS and iPadOS App Store）段；ag_home 恢复 247,048",
        "门槛": "可见文本 Buy Team Standard/Premium → Get Team Standard/Premium；$19.99 / From $99.99；周配额仍无数字（第 37 期）",
    },
    "Google Antigravity 科研/安全 6 个月免费档": {
        "量": "官方逐字 free of charge for 6 months（起点为获批日）｜/pricing 311,663 字节（+15,358、md5 1ad53cfd）",
        "截止说明": "6 个月（起点是获批日）",
        "门槛": "以申请通过为准，未给统一截止日；/pricing 复核到 $0/month 与 Models included 两行；ag_home 恢复 247,048",
    },
    "腾讯混元 Hy4 flash（WorkBuddy 内限免）": {
        "量": "三仓 28,588 / 3,291 / 3,999（合计 35,878，−383）/ likes 690（+1）",
        "截止说明": "12/31（官方公众号逐字「延期至 12月31日」· 距今 2 天）",
        "门槛": "三仓下载两跌一涨、likes 627+30+33=690（+1）；lastModified 12/23 12:35–12:38Z 全平；官方另附两条边界（图片/视频任务切模型照扣积分、每日额度分级触顶可耗积分）",
    },
    "腾讯混元 Hy4 flash 开放权重": {
        "量": "220.25B 实测 · 激活 11.3B + 0.43B · 1M｜三仓 28,588 / 3,291 / 3,999（合计 35,878，−383）/ likes 690（+1）；全族五仓合计 53,001",
        "门槛": "likes 627+30+33=690（+1）；全族点赞 911（+2）；许可 Apache 2.0 派生 + §10",
    },
    "腾讯混元 Hy4（770B）开放权重": {
        "量": "770B 总参 / 激活 49B + 视觉 1.23B · 1M 上下文｜两仓 15,421 / 1,785（合计 17,206）/ likes 207 + 14（221）",
        "门槛": "Hy4 点赞 205→207（+2）；全族五仓 53,001；BF16 约 1.5TB、FP8 约 770GB",
    },
    "腾讯 Hy4 flash 进入 OpenRouter 目录（付费 · 标价五折）": {
        "量": "tencent/hy4-flash 主行 $0.035 / $0.1405 / $0.0015 未动；hy4.1-flash:tee $0.60 / $2.40 / $0.06",
        "门槛": "top_provider.context_length 524,288、max_completion_tokens 471,859；:tee 对主行价差 17.1×",
    },
    "Cognition Devin SWE-2.1 限免": {
        "截止说明": "付费档无截止日（官方逐字 free with no end date）；试用档北京 12/9 15:59 转收费（已过 20 天 2 小时 8 分）；页 746,611 字节（同字节、md5 变 0d655f20）、GLM-5.4 仍 6 处；pricing 404 第 20 期",
    },
    "Thinking Machines Inkling 2 Mini 开放权重": {
        "量": "26.4B 总参 / 3.4B 激活 · 预训练基座同期开放｜Inkling-2-Mini 484,567（−19,743）/ 5,052 赞（+55，详情口径）",
        "门槛": "?author=tmlab 列表与详情对齐；Base 仓 17,795 / 705、created 12/9 21:59:57Z、apache-2.0",
    },
    "MiniMax H3-Image 4K 五折（官方页）": {
        "量": "第二版第 42 天仍在架：页 289,188（同字节、md5 变）；1660 2 处、2026-11-18 0 命中；4K 14 处、5 折 4 / 5折 12",
    },
    "DeepSeek V4.1-Flash-1214 开放权重": {
        "量": "MIT · 763.2B 总参（safetensors 实算）· 1M｜downloads 246,100（+10,209）/ likes 5,489（+123）",
        "门槛": "OpenRouter 1214 主行及别名输入 $0.02→$0.015（−25.0%）/ 输出 $0.10→$0.06（−40.0%）/ 缓存 $0.018→$0.0003（−98.3%）；1214:batch 输入 +58.3% / 缓存 +100.0% / 输出 −5.6%；max_completion_tokens 943,718→393,216",
    },
    "Mistral 5 Nano / Flash 开放权重（NemoChonk）": {
        "量": "Nano 95B 总参 / Flash 422B-A24B · license: other｜Nano 55,069（+2,662）/ 3,111 赞（+110，详情；列表 3,084）、Flash 12,994（+906）/ 1,131 赞（+50）",
        "门槛": "OpenRouter 两条 is_open_weight true；权重免费下载、API 按量付费、未进免费池",
    },
    "Google EmbeddingGemma for Biomedicine 开放权重": {
        "量": "医疗多模态嵌入 · 768 维 · HAI-DEF Terms｜主仓 2,700（+135）/ 500 赞（+13）；16 文件",
        "门槛": "第 13 天三仓下载全涨（GGUF 4,340、litert-lm 74）；官方博客自报 33 项基准中 32 项超基线",
    },
    "Meta Muse Glimmer 1.5 30B 开放权重": {
        "量": "30B dense · BF16 29.8B · Apache-2.0｜主仓 90,848（+6,943）/ 2,325 赞（+93，详情口径）；同族 GGUF 2,177,290 / 629、NVFP4 40,339 / 535",
        "门槛": "?author=meta-models 列表 90,848 / 2,325 追平详情；OpenRouter muse-glimmer-1.5 本期未动",
    },
    "Prime Intellect INTELLECT-4 开放权重": {
        "量": "284B MoE / 13B 激活 · MIT · 1M｜downloads 5,002（+412）/ likes 401（+53）；BF16 917（+77）/ 10",
        "门槛": "lastModified 12/24 13:24Z（早于本期窗口）；OpenRouter :free $0/$0 未动",
    },
    "Nex-AGI Nex-IC 开放权重": {
        "量": "半导体 IC 设计多模态 Agent · MIT · 约 749B｜Nex-IC 721（+46）/ 12 赞（0）；Nex-IC-Flash 291（+9）/ 10",
        "门槛": "OpenRouter nex-agi/nex-ic $0.60/$2.40、262,144 上下文本期未动；同族 Flash 为 license: other",
    },
    "NVIDIA Nemotron-Labs-Cascade-3-30B-A3B 开放权重": {
        "量": "31.6B BF16 · MoE · openmdw-1.1｜downloads 23,742（+1,606）/ likes 1,310（+65）",
        "门槛": "?author=nvidia 列表 1,293（点赞滞后 17）；OpenRouter 491 条仍无对应 id",
    },
    "NVIDIA Nemotron-Labs-Dory2.0-4B 开放权重": {
        "量": "4B 级 · 四仓 BF16 / NVFP4 / GGUF / NVFP4-GGUF · license: other｜GGUF 148,800 / 565、NVFP4 3,765 / 132、BF16 8,549 / 390、NVFP4-GGUF 0 / 3（详情）",
        "门槛": "第 8 期新增第 4 仓 NVFP4-GGUF（created 12/28 18:57Z、13 文件）；三仓合计 161,114 / 1,087（+28,438 / +181）、四仓 161,114 / 1,090；?author=nvidia 列表点赞滞后 24 / 14 / 17 / 0；OpenRouter 491 条未见",
    },
    "Qoder 国际版 / 国内版 MiniMax M4 每日限免": {
        "截止说明": "12/12 24:00（北京）已结束，过 16 天 18 小时 7 分；两版活动页 302,085 / 292,881 字节（同字节、md5 变 9b74caaa / f759ba9a、未摘页）",
    },
    "fal 上线阿里 HappyWan（登录送 2 段）": {
        "量": "免费 2 段 480p｜第 22 次复核仍在、页 530,934 字节（−2,609、md5 变 630cbfc1）",
        "截止说明": "12/21 领取截止（官方页 by December 21，已过 8 天、文案未撤）；2 段仍在（第 22 次复核）",
    },
    "电信星辰 MaaS 领 10 亿 Token": {
        "截止说明": "12/15 23:59 期满已结束（已过 14 天）；AIHOT 12/29 页 54 项 / ¥703、卡册 54（全平）；官方 MaaS 页第 18 期缺口",
        "门槛": "Xing4.1-Preview 权重 11/25 已开放（apache-2.0、59 文件）、下载 −1,140",
    },
    "微信小程序云开发送 10 亿 Token": {
        "截止说明": "活动到 12/31（距今 2 天）；核实日 12/29 整批转向（未随批 14 张之一按卡片核实日保留）",
    },
    "OpenAI Skydive 假期促销": {
        "量": "60 分钟/周、Default 速度，促销期至 2027-01-02 10:00 PT（北京 1/3 02:00 · 距今 5 天）；第 11 天条款未改",
        "门槛": "帮助页 115,806（md5 变 de28fbb3）、促销页 75,636（Updated: 15 hours ago）、产品页 431,146",
    },
    "腾讯混元 Hy4.1 flash（WorkBuddy 限时免费）": {
        "量": "限时免费至 2027-01-31（媒体口径；按 12/29 距今 33 天）；第 7 天",
        "截止说明": "1/31（IT之家 12/24 14:44 逐字「限时免费至 2027 年 1 月 31 日」· 距今 33 天）",
    },
    "腾讯混元 Hy4.1 flash 开放权重": {
        "量": "220.26B 实测 / INT4 91.74B · 151 文件｜Hy4.1-flash 7,959 / 549 赞（+60）、INT4 4,322 / 63 赞（+11）；两仓合计 12,281 / 612",
        "门槛": "?author=tencent 列表 7,959/548、4,322/63（点赞滞后 1 / 0）；OpenRouter hy4.1-flash:tee $0.60/$2.40/$0.06（主行 17.1×）",
    },
    "百度 ERNIE 5.5 Flash Preview 开放权重": {
        "量": "Apache-2.0 · 280B 总参 / 14B 激活 · 1M｜下载 −836 / likes 微变",
        "门槛": "ERNIE-Preview 28,354、BF16 6,266、FP8 2,762；ERNIE-Base 5,418 / 304 止跌；?author=baidu 仍 43 仓",
    },
    "智谱 GLM-5.4 开放权重": {
        "量": "753.99B / 292 文件 / 282 分片 · GlmLoopForConditionalGeneration｜HF 16,497 下载 / 1,255 赞；OpenRouter $1.4/$4.4、1M；Devin GLM-5.4 High/Low/Max",
        "门槛": "第 6 天；?author=zai 30 条、?search=GLM-5.4 30 条（社区 27 条、首位 AtomicChat 71,260/295）；BF16 20,224/187、FP8 8,216/28、三仓合计 44,937/1,470",
    },
    "Anthropic Claude Opus 5.6 / Sonnet 5.6": {
        "门槛": "claude.ai Free 默认模型 ≠ 免费 API；定价页 1,490,893（md5 变 929acfdb）、Opus 5.6 / Sonnet 5.6 各 3 处；anthropic_news 349,867（−43、md5 变 ff4e9921、日期 December 29, 2026）；opus56 554,476（md5 变 e42fc7eb）",
    },
    "Anthropic 假期用量翻倍（合格付费档）": {
        "截止说明": "2027-01-03 16:00 PT（官方逐字 until January 3 at 4 p.m. PT）＝ 北京 1/4 08:00 · 距今 6 天",
    },
    "火山引擎 Seedance 2.6 flash 限时 8 折": {
        "截止说明": "个人档 2027-01-14 24:00、企业档 2027-01-31 24:00（官方逐字，UTC+8）· 距今 16 天",
        "门槛": "限时折扣、不是免费额度；企业档比个人档晚 17 天；方舟双份页 1,955,762 字节（−185）、时间戳 2026.12.29 11:13:42；sf_models 546,404 补「2027 年 1 月 1 日 0 点失效」",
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

HEAD = "OpenRouter 下架 5 条 12/28 到期模型（496→491）并调价 9 行；Dory2.0-4B 开源新增第四仓；AIHOT 54 项全平"
assert len(HEAD) <= 80, len(HEAD)
assert "|" not in HEAD
raw = io.open(HP, encoding="utf-8").read()
assert '"114"' not in raw
idx = raw.rindex("\n}")
add = ',\n "114": "' + HEAD + '"'
raw = raw[:idx] + add + raw[idx:]
io.open(HP, "w", encoding="utf-8", newline="\n").write(raw)
d = json.loads(io.open(HP, encoding="utf-8").read())
assert d["114"] == HEAD and len([k for k in d if k.isdigit()]) == 114
print("headline len =", len(HEAD))
