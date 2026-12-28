# -*- coding: utf-8 -*-
"""112 期：quick_items.csv 定点更新（不加行）+ headlines.json 追加 "112"。"""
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
        "量": "17 个零价档（:free 14 条、零价 token 18、prompt=0 18、:batch 94、:tee 27）｜496 条全量：进 7 / 出 2 / 留 489（7 进全为 :tee）",
        "截止说明": "无截止日（动态目录；五格仅 :tee 22→27；pricing 14 行变动）",
        "门槛": "496 条（+5）：进 deepseek/deepseek-v3.2:tee、meta/muse-glimmer-1.5:tee、mistralai/mistral-nemo:tee、openai/gpt-oss-120b:tee、qwen/qwen3-30b-a3b-instruct-2507:tee、qwen/qwen3-coder-next:tee、qwen/qwen3-vl-30b-a3b-instruct:tee；出 moonshotai/kimi-k3:tee、~moonshotai/kimi-latest:tee；is_open_weight 194→200、alias 30→29",
    },
    "OpenCode 免费模型清单": {
        "量": "10 个唯一 id（2026-12-27 实读）｜页 135,702 字节（同字节、md5 同值 f071490f）",
        "截止说明": "无截止日；免费段 10 个唯一 id 不变；limited time 15 处",
        "门槛": "原始 HTML -free 11 处、Free models 4 处、claude-opus-5-6 / claude-sonnet-5-6 各 1 处全同",
    },
    "Google Antigravity 个人免费档": {
        "量": "$0/month · 免费档 2 个模型（Gemini Helium + Gemini Hydrogen）｜/pricing 恢复 200（294,885 字节、md5 ada31642、完整）",
        "截止说明": "无结束日；/pricing 由 000 恢复 200，免费档 $0/month 复核成立；ag_home 227,860（md5 f79e154a）",
        "门槛": "状态改回 🟢；可见文本 $19.99 / From $99.99；Models included 2 个模型；Free trials may receive lower quota entitlements",
    },
    "Google Antigravity 科研/安全 6 个月免费档": {
        "量": "官方逐字 free of charge for 6 months（起点为获批日）｜/pricing 恢复 200（294,885 字节、md5 ada31642）",
        "截止说明": "6 个月（起点是获批日）",
        "门槛": "以申请通过为准，未给统一截止日；/pricing 复核到 $0/month 与 Models included 两行",
    },
    "腾讯混元 Hy4 flash（WorkBuddy 内限免）": {
        "量": "三仓 28,867 / 3,414 / 3,980（合计 36,261，−384）/ likes 689（+1）",
        "截止说明": "12/31（官方公众号逐字「延期至 12月31日」· 距今 4 天）",
        "门槛": "Hy4-flash-base / Hy4-flash-FP8 / Hy4-flash 三仓续跌；三仓 lastModified 未动；全族五仓合计 53,384（−651）",
    },
    "腾讯混元 Hy4 flash 开放权重": {
        "量": "220.25B 实测 · 激活 11.3B + 0.43B · 1M｜三仓 28,867 / 3,414 / 3,980（合计 36,261，−384）/ likes 689（+1）；全族五仓合计 53,384（−651）",
        "门槛": "likes 627+29+33=689（+1）；全族点赞 908（+1）",
    },
    "腾讯混元 Hy4（770B）开放权重": {
        "量": "770B 总参 / 激活 49B + 视觉 1.23B · 1M 上下文｜两仓 17,123 / likes 219（全族五仓 53,384，−651）",
        "门槛": "Hy4 两仓合计 17,123（−267）；全族点赞 908（+1）",
    },
    "腾讯 Hy4 flash 进入 OpenRouter 目录（付费 · 标价五折）": {
        "量": "tencent/hy4-flash 主行 $0.035 / $0.1405 / $0.0015 未动；hy4.1-flash:tee $0.60 / $2.40 / $0.06（三项 +300.0%）",
        "门槛": "top_provider.context_length 524,288、max_completion_tokens 471,859；:tee 对主行价差 17.1×",
    },
    "Cognition Devin SWE-2.1 限免": {
        "截止说明": "付费档无截止日（官方逐字 free with no end date）；试用档北京 12/9 15:59 转收费（已过 18 天 2 小时 8 分）；页 746,611 字节（同字节、md5 变 83632bbd）、GLM-5.4 仍 6 处；pricing 404 第 17 期",
    },
    "Thinking Machines Inkling 2 Mini 开放权重": {
        "量": "26.4B 总参 / 3.4B 激活 · 预训练基座同期开放｜Inkling-2-Mini 504,310（−9,931）/ 4,941 赞（+48，详情口径）",
        "门槛": "?author=tmlab 列表 4,941 与详情同值；Base 仓 created 12/9 21:59:57Z、apache-2.0",
    },
    "MiniMax H3-Image 4K 五折（官方页）": {
        "量": "第二版第 40 天仍在架：页 289,188（同字节、md5 同值 bea0b546、clientVersion 0.0.4616 未变）；1660 2 处、2026-11-18 0 命中；4K 14 处、5 折 4 / 5折 12",
    },
    "DeepSeek V4.1-Flash-1214 开放权重": {
        "量": "MIT · 763.2B 总参（safetensors 实算）· 1M｜downloads 235,891（+13,553）/ likes 5,264（+125）",
        "门槛": "OpenRouter 1214 输入 $0.02 / 输出 $0.10 / 缓存 $0.018 站稳；max_completion_tokens 943,718",
    },
    "Mistral 5 Nano / Flash 开放权重（NemoChonk）": {
        "量": "Nano 95B 总参 / Flash 422B-A24B · license: other｜Nano 52,407（+2,589）/ 2,895 赞（+93，详情口径；列表 2,868）",
        "门槛": "OpenRouter 两条 is_open_weight true；权重免费下载、API 按量付费、未进免费池",
    },
    "Google EmbeddingGemma for Biomedicine 开放权重": {
        "量": "医疗多模态嵌入 · 768 维 · HAI-DEF Terms｜主仓 2,565（+104）/ 454 赞（+28）；16 文件",
        "门槛": "第 10 天主仓续涨；官方博客自报 33 项基准中 32 项超基线",
    },
    "Meta Muse Glimmer 1.5 30B 开放权重": {
        "量": "30B dense · BF16 29.8B · Apache-2.0｜主仓 83,905（+8,967）/ 2,107 赞（+135，详情口径）；同族 8 仓合计 2,269,467 / likes 3,247",
        "门槛": "GGUF 单仓 1,864,719 / 548；GGUF ÷ 主仓 22.22×；OpenRouter meta/muse-glimmer-1.5:tee 本期新进（$0.30/$1.20）；?search 列表 74,938 / 2,085",
    },
    "Prime Intellect INTELLECT-4 开放权重": {
        "量": "284B MoE / 13B 激活 · MIT · 1M｜downloads 4,590（+472）/ likes 310",
        "门槛": "lastModified 12/24 13:24Z（早于本期窗口）；OpenRouter :free $0/$0 未动",
    },
    "Nex-AGI Nex-IC 开放权重": {
        "量": "半导体 IC 设计多模态 Agent · MIT · 约 749B｜Nex-IC 675（+50）/ 12 赞（+1）",
        "门槛": "OpenRouter nex-agi/nex-ic $0.60/$2.40、262,144 上下文本期未动",
    },
    "NVIDIA Nemotron-Labs-Cascade-3-30B-A3B 开放权重": {
        "量": "31.6B BF16 · MoE · openmdw-1.1｜downloads 22,136（+1,534）/ likes 1,183",
        "门槛": "lastModified 12/23 22:19Z 未变；OpenRouter 496 条仍无对应 id",
    },
    "NVIDIA Nemotron-Labs-Dory2.0-4B 开放权重": {
        "量": "4B 级 · 三仓 BF16 / NVFP4 / GGUF · license: other｜GGUF 122,439 / 425 赞、NVFP4 3,214 / 64 赞、BF16 7,023 / 280 赞（详情）",
        "门槛": "第 6 期详情：三仓合计 132,676 / 769；?author=nvidia 列表已追平（122,439/425、3,214/64、7,023/280）；OpenRouter 496 条未见",
    },
    "Qoder 国际版 / 国内版 MiniMax M4 每日限免": {
        "截止说明": "12/12 24:00（北京）已结束，过 14 天 18 小时 7 分；两版活动页 305,085 / 295,881 字节（+892 / +892、md5 变 b60fe729 / 7df6fb72、未摘页）",
    },
    "fal 上线阿里 HappyWan（登录送 2 段）": {
        "量": "免费 2 段 480p｜第 21 次复核仍在、页 533,543 字节（+30、md5 变 d2e831f7）",
        "截止说明": "12/21 领取截止（官方页 by December 21，已过 6 天、文案未撤）；2 段仍在（第 21 次复核）",
    },
    "电信星辰 MaaS 领 10 亿 Token": {
        "截止说明": "12/15 23:59 期满已结束（已过 12 天）；AIHOT 12/27 页 57 项（0）/ ¥808（0）、卡册 57；官方 MaaS 页第 14 期缺口",
        "门槛": "Xing4.1-Preview 权重 11/25 已开放（apache-2.0、59 文件）、12,122 下载（−1,476）/ 1,285 赞（0）",
    },
    "微信小程序云开发送 10 亿 Token": {
        "截止说明": "活动到 12/31（距今 4 天）；核实日 12/23（未随全页转向 12/27，属未随批 11 张之一）",
    },
    "OpenAI Skydive 假期促销": {
        "量": "60 分钟/周、Default 速度，促销期至 2027-01-02 10:00 PT（北京 1/3 02:00 · 距今 7 天）；第 9 天条款未改",
        "门槛": "帮助页 115,805（Updated: 2 days ago）、促销页 75,581（Updated: 7 days ago）、产品页 431,235（可见 diff 为空）",
    },
    "腾讯混元 Hy4.1 flash（WorkBuddy 限时免费）": {
        "量": "限时免费至 2027-01-31（媒体口径；按 12/27 距今 35 天）；第 4 天",
        "截止说明": "1/31（IT之家 12/24 14:44 逐字「限时免费至 2027 年 1 月 31 日」· 距今 35 天）",
    },
    "腾讯混元 Hy4.1 flash 开放权重": {
        "量": "220.26B 实测 / INT4 91.74B · 151 文件｜Hy4.1-flash 6,320 / 432 赞、INT4 3,908 / 46 赞；两仓合计 10,228 / 478",
        "门槛": "?author=tencent 列表 4,769/424、3,444/44；OpenRouter hy4.1-flash:tee +300.0%（$0.60/$2.40/$0.06，主行 17.1×）",
    },
    "百度 ERNIE 5.5 Flash Preview 开放权重": {
        "量": "Apache-2.0 · 280B 总参 / 14B 激活 · 1M｜三仓合计 38,145（−624）/ likes 451（−2）",
        "门槛": "三仓同跌、likes −2；?author=baidu 仍 43 仓",
    },
    "智谱 GLM-5.4 开放权重": {
        "量": "753.99B / 292 文件 / 282 分片 · GlmLoopForConditionalGeneration｜HF 14,124 下载 / 1,004 赞；OpenRouter $1.4/$4.4、1M；Devin GLM-5.4 High/Low/Max",
        "门槛": "第 4 天；?author=zai 30 条、?search=GLM-5.4 30 条（社区 27 条、首位 AtomicChat 37,926/199）；BF16 18,256/102、FP8 6,383/23、三仓合计 38,763/1,129",
    },
    "Anthropic Claude Opus 5.6 / Sonnet 5.6": {
        "门槛": "claude.ai Free 默认模型 ≠ 免费 API；定价页 1,490,893（md5 3ae3d6f1）、Opus 5.6 / Sonnet 5.6 各 3 处；anthropic_news 349,867 同字节、可见日期 12/27；opus56 554,476（1d5aa85f）",
    },
    "Anthropic 假期用量翻倍（合格付费档）": {
        "截止说明": "2027-01-03 16:00 PT（官方逐字 until January 3 at 4 p.m. PT）＝ 北京 1/4 08:00 · 距今 8 天",
    },
    "火山引擎 Seedance 2.6 flash 限时 8 折": {
        "截止说明": "个人档 2027-01-14 24:00、企业档 2027-01-31 24:00（官方逐字，UTC+8）· 距今 18 天",
        "门槛": "限时折扣、不是免费额度；企业档比个人档晚 17 天；方舟双份页 1,997,550 字节，可见 diff 仅时间戳 2026.12.24 15:20:47 → 2026.12.27 18:42:54",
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

HEAD = "OpenRouter 496 七进二出全为 :tee；Antigravity /pricing 恢复 200 复核成立"
assert len(HEAD) <= 80, len(HEAD)
assert "|" not in HEAD
raw = io.open(HP, encoding="utf-8").read()
assert '"112"' not in raw
idx = raw.rindex("\n}")
add = ',\n "112": "' + HEAD + '"'
raw = raw[:idx] + add + raw[idx:]
io.open(HP, "w", encoding="utf-8", newline="\n").write(raw)
d = json.loads(io.open(HP, encoding="utf-8").read())
assert d["112"] == HEAD and len([k for k in d if k.isdigit()]) == 112
print("headline len =", len(HEAD))
