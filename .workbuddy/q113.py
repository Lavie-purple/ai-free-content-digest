# -*- coding: utf-8 -*-
"""113 期：quick_items.csv 定点更新（不加行）+ headlines.json 追加 "113"。"""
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
        "量": "17 个零价档（:free 14 条、零价 token 18、prompt=0 18、:batch 94、:tee 27）｜496 条全量：进 0 / 出 0 / 留 496（持平）",
        "截止说明": "无截止日（动态目录；五格 17/14/18/94/27 全平；pricing 9 行变动）",
        "门槛": "496 条（0）：进 0 / 出 0；ling-3.1-flash 三项 +433.3%（$0.40/$1.20/$0.08）、nemotron-3.5-lightning 输入 +100.0%；muse-glimmer-1.5 上下文回弹 1,048,576 / 输出 943,718；expiration_date 25→26、alias 29、is_open_weight 200",
    },
    "OpenCode 免费模型清单": {
        "量": "10 个唯一 id（2026-12-28 实读）｜页 135,702 字节（同字节、md5 同值 f071490f）",
        "截止说明": "无截止日；免费段 10 个唯一 id 不变；limited time 15 处",
        "门槛": "原始 HTML -free 11 处、Free models 4 处、claude-opus-5-6 / claude-sonnet-5-6 各 1 处全同",
    },
    "Google Antigravity 个人免费档": {
        "量": "$0/month · 免费档 2 个模型（Gemini Helium + Gemini Hydrogen）｜/pricing 296,305 字节（+1,420、md5 ae014e97、可见文本同）",
        "截止说明": "无结束日；/pricing 200 复核成立（$0/month、Models included 6 处、Helium/Hydrogen 各 7 处）；ag_home 本期归零（0 字节、无旁证）",
        "门槛": "可见文本 $19.99 / From $99.99；周配额仍无数字（第 36 期）",
    },
    "Google Antigravity 科研/安全 6 个月免费档": {
        "量": "官方逐字 free of charge for 6 months（起点为获批日）｜/pricing 296,305 字节（+1,420、md5 ae014e97）",
        "截止说明": "6 个月（起点是获批日）",
        "门槛": "以申请通过为准，未给统一截止日；/pricing 复核到 $0/month 与 Models included 两行；ag_home 归零",
    },
    "腾讯混元 Hy4 flash（WorkBuddy 内限免）": {
        "量": "三仓 28,867 / 3,414 / 3,980（合计 36,261，0）/ likes 689（0）",
        "截止说明": "12/31（官方公众号逐字「延期至 12月31日」· 距今 3 天）",
        "门槛": "三仓下载、点赞、lastModified 12/23 12:35–12:38Z 全平；官方另附两条边界（图片/视频任务切模型照扣积分、每日额度分级触顶可耗积分）",
    },
    "腾讯混元 Hy4 flash 开放权重": {
        "量": "220.25B 实测 · 激活 11.3B + 0.43B · 1M｜三仓 28,867 / 3,414 / 3,980（合计 36,261，0）/ likes 689（0）；全族五仓合计 53,384（0）",
        "门槛": "likes 627+29+33=689（0）；全族点赞 909（+1）；许可 Apache 2.0 派生 + §10",
    },
    "腾讯混元 Hy4（770B）开放权重": {
        "量": "770B 总参 / 激活 49B + 视觉 1.23B · 1M 上下文｜两仓 15,313 / 1,810（合计 17,123，0）/ likes 206 + 14（220，+1）",
        "门槛": "Hy4 点赞 205→206（+1）；全族五仓 53,384（0）；BF16 约 1.5TB、FP8 约 770GB",
    },
    "腾讯 Hy4 flash 进入 OpenRouter 目录（付费 · 标价五折）": {
        "量": "tencent/hy4-flash 主行 $0.035 / $0.1405 / $0.0015 未动；hy4.1-flash:tee $0.60 / $2.40 / $0.06（停在上期 +300.0%）",
        "门槛": "top_provider.context_length 524,288、max_completion_tokens 471,859；:tee 对主行价差 17.1×",
    },
    "Cognition Devin SWE-2.1 限免": {
        "截止说明": "付费档无截止日（官方逐字 free with no end date）；试用档北京 12/9 15:59 转收费（已过 19 天 2 小时 8 分）；页 746,611 字节（同字节、md5 变 0f0ae6d8）、GLM-5.4 仍 6 处；pricing 404 第 19 期",
    },
    "Thinking Machines Inkling 2 Mini 开放权重": {
        "量": "26.4B 总参 / 3.4B 激活 · 预训练基座同期开放｜Inkling-2-Mini 504,310（0）/ 4,997 赞（+56，详情口径）",
        "门槛": "?author=tmlab 列表 4,997 与详情同值；Base 仓 17,248 / 702（0 / 0）、created 12/9 21:59:57Z、apache-2.0",
    },
    "MiniMax H3-Image 4K 五折（官方页）": {
        "量": "第二版第 41 天仍在架：页 289,188（同字节、md5 同值 71c887ff、可见文本未变）；1660 2 处、2026-11-18 0 命中；4K 14 处、5 折 4 / 5折 12",
    },
    "DeepSeek V4.1-Flash-1214 开放权重": {
        "量": "MIT · 763.2B 总参（safetensors 实算）· 1M｜downloads 235,891（0）/ likes 5,366（+102）",
        "门槛": "OpenRouter 1214 输入 $0.02 / 输出 $0.10 / 缓存 $0.018 未动；1214:batch 输入 +20.0% / 输出 +24.3%；max_completion_tokens 943,718",
    },
    "Mistral 5 Nano / Flash 开放权重（NemoChonk）": {
        "量": "Nano 95B 总参 / Flash 422B-A24B · license: other｜Nano 52,407（0）/ 3,001 赞（+106，详情；列表 2,986）、Flash 12,088（0）/ 1,081 赞（+41）",
        "门槛": "OpenRouter 两条 is_open_weight true；权重免费下载、API 按量付费、未进免费池",
    },
    "Google EmbeddingGemma for Biomedicine 开放权重": {
        "量": "医疗多模态嵌入 · 768 维 · HAI-DEF Terms｜主仓 2,565（0）/ 487 赞（+33）；16 文件",
        "门槛": "第 12 天三仓下载全平、主仓点赞 +33；官方博客自报 33 项基准中 32 项超基线",
    },
    "Meta Muse Glimmer 1.5 30B 开放权重": {
        "量": "30B dense · BF16 29.8B · Apache-2.0｜主仓 83,905（0）/ 2,232 赞（+125，详情口径）；同族 8 仓中 GGUF 2,027,049 / 573、NVFP4 37,554 / 482",
        "门槛": "?author=meta-models 列表 83,905 / 2,210（点赞滞后 22）；OpenRouter 输入 $0.29→$0.30（+3.4%）、缓存 +2.6%、上下文回弹 1,048,576 / 输出 943,718",
    },
    "Prime Intellect INTELLECT-4 开放权重": {
        "量": "284B MoE / 13B 激活 · MIT · 1M｜downloads 4,590（0）/ likes 348（+38）；BF16 840 / 10（+1）",
        "门槛": "lastModified 12/24 13:24Z（早于本期窗口）；OpenRouter :free $0/$0 未动",
    },
    "Nex-AGI Nex-IC 开放权重": {
        "量": "半导体 IC 设计多模态 Agent · MIT · 约 749B｜Nex-IC 675（0）/ 12 赞（0）；Nex-IC-Flash 282 / 10",
        "门槛": "OpenRouter nex-agi/nex-ic $0.60/$2.40、262,144 上下文本期未动；同族 Flash 为 license: other",
    },
    "NVIDIA Nemotron-Labs-Cascade-3-30B-A3B 开放权重": {
        "量": "31.6B BF16 · MoE · openmdw-1.1｜downloads 22,136（0）/ likes 1,245（+62）",
        "门槛": "lastModified 12/23 22:19Z 未变；?author=nvidia 列表 1,232（点赞滞后 13）；OpenRouter 496 条仍无对应 id",
    },
    "NVIDIA Nemotron-Labs-Dory2.0-4B 开放权重": {
        "量": "4B 级 · 三仓 BF16 / NVFP4 / GGUF · license: other｜GGUF 122,439 / 483、NVFP4 3,214 / 90、BF16 7,023 / 333（详情）",
        "门槛": "第 7 期详情：三仓合计 132,676 / 906（0 / +137）；?author=nvidia 列表点赞 468 / 89 / 325 滞后 15 / 1 / 8；OpenRouter 496 条未见",
    },
    "Qoder 国际版 / 国内版 MiniMax M4 每日限免": {
        "截止说明": "12/12 24:00（北京）已结束，过 15 天 18 小时 7 分；两版活动页 302,085 / 292,881 字节（−3,000 / −3,000、md5 变 18301c21 / 3d49535e、未摘页）",
    },
    "fal 上线阿里 HappyWan（登录送 2 段）": {
        "量": "免费 2 段 480p｜第 21 次复核仍在、页 533,543 字节（同字节、md5 变 afffe471）",
        "截止说明": "12/21 领取截止（官方页 by December 21，已过 7 天、文案未撤）；2 段仍在（第 21 次复核）",
    },
    "电信星辰 MaaS 领 10 亿 Token": {
        "截止说明": "12/15 23:59 期满已结束（已过 13 天）；AIHOT 12/28 页 54 项（−3）/ ¥703（−105）、卡册 54；官方 MaaS 页第 17 期缺口",
        "门槛": "Xing4.1-Preview 权重 11/25 已开放（apache-2.0、59 文件）、12,122 下载（0）/ 1,285 赞（0）",
    },
    "微信小程序云开发送 10 亿 Token": {
        "截止说明": "活动到 12/31（距今 3 天）；核实日 12/23（未随全页转向 12/28，连续 3 期同 12/23，属未随批 8 张之一）",
    },
    "OpenAI Skydive 假期促销": {
        "量": "60 分钟/周、Default 速度，促销期至 2027-01-02 10:00 PT（北京 1/3 02:00 · 距今 6 天）；第 10 天条款未改",
        "门槛": "帮助页 115,805（md5 变 ea27af84）、促销页 75,581（md5 变 eb4ce97b）、产品页 431,235（md5 08088c31）",
    },
    "腾讯混元 Hy4.1 flash（WorkBuddy 限时免费）": {
        "量": "限时免费至 2027-01-31（媒体口径；按 12/28 距今 34 天）；第 5 天",
        "截止说明": "1/31（IT之家 12/24 14:44 逐字「限时免费至 2027 年 1 月 31 日」· 距今 34 天）",
    },
    "腾讯混元 Hy4.1 flash 开放权重": {
        "量": "220.26B 实测 / INT4 91.74B · 151 文件｜Hy4.1-flash 6,320 / 489 赞（+57）、INT4 3,908 / 52 赞（+6）；两仓合计 10,228 / 541",
        "门槛": "?author=tencent 列表 6,320/474、3,908/49；OpenRouter hy4.1-flash:tee +300.0%（$0.60/$2.40/$0.06，主行 17.1×）",
    },
    "百度 ERNIE 5.5 Flash Preview 开放权重": {
        "量": "Apache-2.0 · 280B 总参 / 14B 激活 · 1M｜三仓合计 38,145（−624）/ likes 450（−3）",
        "门槛": "三仓同跌、likes −3；?author=baidu 仍 43 仓",
    },
    "智谱 GLM-5.4 开放权重": {
        "量": "753.99B / 292 文件 / 282 分片 · GlmLoopForConditionalGeneration｜HF 14,124 下载 / 1,129 赞；OpenRouter $1.4/$4.4、1M；Devin GLM-5.4 High/Low/Max",
        "门槛": "第 5 天；?author=zai 30 条、?search=GLM-5.4 30 条（社区 27 条、首位 AtomicChat 59,995/242）；BF16 18,256/131、FP8 6,383/25、三仓合计 38,763/1,285",
    },
    "Anthropic Claude Opus 5.6 / Sonnet 5.6": {
        "门槛": "claude.ai Free 默认模型 ≠ 免费 API；定价页 1,490,893（md5 变 0418fde9）、Opus 5.6 / Sonnet 5.6 各 3 处；anthropic_news 349,910（+43、md5 变 10a9ca43、日期 December 28, 2026）；opus56 554,476（1d5aa85f）",
    },
    "Anthropic 假期用量翻倍（合格付费档）": {
        "截止说明": "2027-01-03 16:00 PT（官方逐字 until January 3 at 4 p.m. PT）＝ 北京 1/4 08:00 · 距今 7 天",
    },
    "火山引擎 Seedance 2.6 flash 限时 8 折": {
        "截止说明": "个人档 2027-01-14 24:00、企业档 2027-01-31 24:00（官方逐字，UTC+8）· 距今 17 天",
        "门槛": "限时折扣、不是免费额度；企业档比个人档晚 17 天；方舟双份页 1,955,947 字节（−41,603）、可见 diff 含时间戳 2026.12.27 18:42:54 → 2026.12.28 19:23:35",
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

HEAD = "AIHOT 羊毛页降至 54 项 / ¥703（Out 8 进 5、真实下架 3 张）；OpenRouter 496 持平但 9 行调价"
assert len(HEAD) <= 80, len(HEAD)
assert "|" not in HEAD
raw = io.open(HP, encoding="utf-8").read()
assert '"113"' not in raw
idx = raw.rindex("\n}")
add = ',\n "113": "' + HEAD + '"'
raw = raw[:idx] + add + raw[idx:]
io.open(HP, "w", encoding="utf-8", newline="\n").write(raw)
d = json.loads(io.open(HP, encoding="utf-8").read())
assert d["113"] == HEAD and len([k for k in d if k.isdigit()]) == 113
print("headline len =", len(HEAD))
