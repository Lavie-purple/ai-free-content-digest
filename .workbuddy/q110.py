# -*- coding: utf-8 -*-
"""110 期：quick_items.csv 定点更新 + 新增 1 行 + headlines.json 追加 "110"。"""
import csv
import io
import json

WS = "C:/Users/lavie/WorkBuddy/automation-2026-09-14-00-49-15/"
QP = WS + ".workbuddy/data/quick_items.csv"
HP = WS + ".workbuddy/data/headlines.json"

rows = list(csv.DictReader(io.open(QP, encoding="utf-8-sig")))
fields = ["分组", "名称", "量", "截止日", "截止说明", "状态", "门槛"]
assert len(rows) in (150, 149), len(rows)

UPD = {
    "OpenRouter 免费档": {
        "量": "17 个零价档（:free 14 条、零价 token 18、prompt=0 18、:batch 94、:tee 21）｜489 条全量：进 0 / 出 1 / 留 489（五格全平）",
        "截止说明": "无截止日（动态目录；五格全平；pricing 11 行变动＝11 行数字＋0 行仅字段；6 处非价格字段）",
        "门槛": "489 条（−1）：出 thinkingmachines/inkling-small（expiration_date 2026-12-24）；零价 18 与 :free 14 逐条不变（zero diff / free diff 均空）；glm-5.3 输入 +481.4% / 缓存 −100.0%；1214 输入 −50.0% / 输出 +20.0% / 缓存 +400.0%；gemma-4-31b-it 输入 −65.5% / 输出 −71.2%；expiration_date 26→25、is_moderated 145→143、is_open_weight 194→193",
    },
    "OpenCode 免费模型清单": {
        "量": "10 个唯一 id（2026-12-25 实读）｜页 135,702 字节（同字节、md5 同值）",
        "截止说明": "无截止日；免费段 10 个唯一 id 不变；limited time 15 处",
        "门槛": "hy4-flash-free 维持展示名 Hy4.1 flash Free；原始 HTML -free 11 处；claude-opus-5-6 / claude-sonnet-5-6 各 1 处",
    },
    "Google Antigravity 个人免费档": {
        "量": "$0/month · 免费档 2 个模型（Gemini Helium + Gemini Hydrogen）· 第 20 期读数（/pricing 344,110、0、md5 变）",
        "截止说明": "无结束日；/pricing 连续第 11 期 200；免费档段 Models included 2 个、Baseline agent quota refreshed weekly；ag_home 仍 000（0 字节）",
        "门槛": "配额仍无数字（第 32 期）；Gemini Helium 7 处、Gemini Hydrogen 7 处、Models included 6 处、$19.99 1 处；同字节、md5 变",
    },
    "Google Antigravity 科研/安全 6 个月免费档": {
        "量": "官方逐字 free of charge for 6 months（起点为获批日）｜/pricing 344,110（0、md5 变）、免费档 2 个模型",
        "门槛": "以申请通过为准，未给统一截止日；ag_home 仍 000（0 字节）；个人档 $0/month 与 Models included 两行均在",
    },
    "腾讯混元 Hy4 flash（WorkBuddy 内限免）": {
        "量": "WorkBuddy 客户端内限免（原价 输入 0.5 元 / 输出 2 元 每百万 token）｜三仓 29,200 / 3,720 / 3,834（合计 36,754，+629）/ likes 685（0）",
        "截止说明": "12/31（官方公众号逐字「延期至 12月31日」· 距今 6 天）",
        "门槛": "三条边界不变；三仓 lastModified 12/23 12:35–12:38Z（未动）",
    },
    "腾讯混元 Hy4 flash 开放权重": {
        "量": "220.25B 实测 · 激活 11.3B + 0.43B · 1M · Tencent Hy License 1.0｜三仓 29,200 / 3,720 / 3,834（合计 36,754，+629）/ likes 685（0）；全族五仓合计 54,231（+757）",
        "门槛": "Hy4-flash-base +699、Hy4-flash-FP8 −70、Hy4-flash 持平；likes 625+29+31=685（0）",
    },
    "腾讯混元 Hy4（770B）开放权重": {
        "量": "770B 总参 / 激活 49B + 视觉 1.23B · 1M 上下文 · 78 层｜两仓 15,520 / 1,957（合计 17,477，+128）/ likes 216（+1）",
        "门槛": "Hy4 涨 +185、Hy4-base 跌 −57；Hy4 点赞 202 连续持平",
    },
    "腾讯 Hy4 flash 进入 OpenRouter 目录（付费 · 标价五折）": {
        "量": "tencent/hy4-flash · 付费 · 本期三项未再动：输入 $0.035、输出 $0.1405、缓存 $0.0015",
        "门槛": "top_provider.context_length 524,288（模型级仍 1M）、max_completion_tokens 471,859；折后才是官方 0.5 元 / 2 元按 7.1 折算的一半",
    },
    "破晓智能 PHANES AI × 哈工大（深圳）TouchWAM 触觉灵巧操作模型（全栈开源）": {
        "量": "8,048 小时跨本体预训练 · 四项仿真基准 + 十项真机任务第一 · 5 仓（4 个 apache-2.0、1 个 license:other）｜TouchAnything-v2 0 下载 / 6 赞（0）、TouchWAM-Pretrain 189（+2）/ 12 赞（0）、DexJoCo-VA 139 / 4、HandsOn 99 / 2、UniVTAC 0 / 3",
        "门槛": "两仓 lastModified 仍 12/21 15:02Z；Infra 未核到独立仓；基准为官方自报",
    },
    "Cognition Devin SWE-2.1 限免": {
        "截止说明": "付费档无截止日（官方逐字 free with no end date）；试用档北京 12/9 15:59 转收费（已过 16 天 2 小时 8 分）；页 746,611 字节（+1,951、md5 变）、through December 8 仍 2 处、no end date 6 处；pricing 404 第 15 期",
    },
    "亚马逊 Ergo 开放权重（1.1T / 55B 激活）": {
        "量": "1.1T 总参 / 55B 激活 / 1M 上下文 · MXFP4 626 GB 起 · 自有许可可商用｜三仓 85,532 / 9,974 / 8,852（合计 104,358，+3,070）/ likes 3,650（+3）",
        "门槛": "回补第 13 期三仓续涨（+2,603 / +369 / +98），likes +3；nvidia/Amazon-FMR-Ergo-NVFP4 870（+132）/ 9 赞（0）是量化派生、不计入三仓；MaaS 年营收超 $20M 须另签",
    },
    "智谱 AutoClaw 小红书分享活动": {
        "量": "10M Tokens（1,000 积分）· 每人限一次、笔记须保持公开；M11W8 第 11 天 404、M11W9 第 9 天 404、索引 72,494 字节十四期同值",
        "门槛": "M11W5–M11W9 连续五周 404（11/23–12/27）；M11W5 404 第 34 期；索引列表仍只有 M11W1–M11W4",
    },
    "Thinking Machines Inkling 2 Mini 开放权重": {
        "量": "26.4B 总参 / 3.4B 激活 · 预训练基座同期开放｜Inkling-2-Mini 539,187（−13,491）/ 4,880 赞（+41，详情口径）；Base 15,219（+655）/ 700 赞（+4）",
        "门槛": "详情口径与 ?author=tmlab 列表差 1（4,880 vs 4,879）；Base 仓 created 12/9 21:59:57Z、apache-2.0",
    },
    "范式 Phai-A1-35B-1M 开放权重": {
        "量": "35.1B 全 BF16 · 1M · Apache-2.0｜Phai-A1 本期未单独取；同门 Phai-M1 14,548（+42）/ 20 赞（0）",
        "门槛": "M1 是 LTX-2.x Community License，同门两个许可不能互套",
    },
    "美团 LongCat-2.5（开源 1.6T MoE）": {
        "量": "1.6T 总参 / 48B 激活 · 1M 上下文 · MIT｜downloads 4,085（−31）、likes 143（0）；同门 LongCat-2.0 1,847（+23）/ likes 283（0）",
        "门槛": "一跌一涨、点赞持平；083 起「不解释、只记方向」",
    },
    "MiniMax H3-Image 4K 五折（官方页）": {
        "量": "第二版第 37 天仍在架：页 289,188（同字节、md5 变；1660 2 处、2026-11-18 0 命中）；4K 14 处、5 折 4 / 5折 12",
    },
    "DeepSeek V4.1-Flash-1214 开放权重": {
        "量": "MIT · 763.2B 总参（safetensors 实算）· 1M｜downloads 195,267（+19,758）/ likes 5,030（+110）",
        "门槛": "OpenRouter 1214 输入 $0.02→$0.01（−50.0%）、输出 $0.10→$0.12（+20.0%）、缓存 $0.018→$0.09（+400.0%）；1214:batch $0.025 / $0.15；max_completion_tokens 262,144",
    },
    "Mistral 5 Nano / Flash 开放权重（NemoChonk）": {
        "量": "Nano 95B 总参 / Flash 422B-A24B · license: other｜Nano 38,728（+4,096）/ 2,703 赞（+109）；Flash 9,847（+1,015）/ 979 赞（+35）",
        "门槛": "OpenRouter 两条 is_open_weight true（109 期误写 false）；权重免费下载、API 按量付费、未进免费池",
    },
    "Google EmbeddingGemma for Biomedicine 开放权重": {
        "量": "医疗多模态嵌入 · 文本 270M / 图文 440M / 统一 740M · 768 维 · HAI-DEF Terms｜主仓 2,171（+154）/ 423 赞（+46）；端侧 59（+1）/ 4；GGUF 3,577（+191）/ 3",
        "门槛": "第 8 天三仓续涨、主仓点赞 +46；官方博客自报 33 项基准中 32 项超基线",
    },
    "Meta Muse Glimmer 1.5 30B 开放权重": {
        "量": "30B dense · BF16 29.8B · Apache-2.0｜主仓 54,301（+8,674）/ 1,817 赞（+100）；同族 8 仓合计 1,881,333",
        "门槛": "GGUF 单仓 1,573,580 / 502（+184,455）；GGUF ÷ 主仓 ≈ 29.0×；OpenRouter meta/muse-glimmer-1.5 $0.30/$1.20 未变",
    },
    "Prime Intellect INTELLECT-4 开放权重": {
        "量": "284B MoE / 13B 激活 · MIT · 1M｜downloads 2,913（+631）/ likes 274（+32）；BF16 仓 496（+99）/ 6 赞（0）",
        "门槛": "lastModified 12/24 13:24Z（北京 12/24 21:24，窗口内）；OpenRouter :free $0/$0 本期未动",
    },
    "Nex-AGI Nex-IC 开放权重": {
        "量": "半导体 IC 设计多模态 Agent · MIT · 约 749B｜Nex-IC 506（+102）/ 11 赞（0）；Nex-IC-Flash 228（+50）/ 10 赞（0）",
        "门槛": "OpenRouter nex-agi/nex-ic $0.60/$2.40、262,144 上下文本期未动",
    },
    "NVIDIA Nemotron-Labs-Cascade-3-30B-A3B 开放权重": {
        "量": "31.6B BF16 · MoE · openmdw-1.1｜downloads 16,410（+2,398）/ likes 1,040（+69，详情口径；列表 1,018）、40 文件（0）",
        "门槛": "lastModified 12/23 22:19Z 未变；OpenRouter 489 条仍无对应 id",
    },
    "Anthropic Claude Opus 5.6 / Sonnet 5.6": {
        "量": "$4 / $20、$2 / $10 每百万 token｜官方逐字 Free 计划默认模型 = Sonnet 5.6；两模型 available on all paid plans",
        "门槛": "claude.ai Free 默认模型 ≠ 免费 API；定价页 1,490,893 同字节、md5 变、Opus 5.6 / Sonnet 5.6 各 3 处、Free 46 全同；anthropic_news 349,867 同字节，可见 diff 仅日期",
    },
    "Moonshot Kimi K3.2 Flash": {
        "量": "首款 Flash 模型 · 1M 上下文 · 原生图/视频输入 · 公告价 $0.30 / $1.20、缓存 $0.006",
        "门槛": "官方逐字 API 与权重 in the coming weeks；本期 OpenRouter 489 与 HF 仍无 K3.2 命中；moonshot.html 367,871（+9）、kimi_home 79,791（+126）",
    },
    "NVIDIA Nemotron-Labs-Dory2.0-4B 开放权重": {
        "量": "4B 级 · 三仓 BF16 / NVFP4 / GGUF · license: other｜GGUF 26,381 / 285 赞、NVFP4 951 / 47 赞、BF16 1,970 / 210 赞（详情）",
        "门槛": "第 3 期补抓详情；三仓合计 29,302 / 542；?author=nvidia 列表 likes 260 / 43 / 188 与详情不同、以详情为准；OpenRouter 489 条未见",
    },
    "Qoder 国际版 / 国内版 MiniMax M4 每日限免": {
        "截止说明": "12/12 24:00（北京）已结束，过 12 天 18 小时 7 分；两版活动页 304,193 / 294,989 字节（+69 / +66、md5 变、未摘页；可见文本 diff 为空）",
    },
    "fal 上线阿里 HappyWan（登录送 2 段）": {
        "量": "免费 2 段 480p（launch week 起 12/7，仅 fal Agent 内）｜付费计划 12/21 前入：Starter 5 / Standard 15 / Pro 100 / Max 250 段 720p，用至 1/31｜第 18 次复核仍在、页 533,474 字节（+746、md5 变、可见文本 diff 为空）",
        "截止说明": "12/21 领取截止（官方页 by December 21，已过 4 天、文案未撤）；250 段 720p 按 by December 21；2 段仍在（第 18 次复核）",
    },
    "电信星辰 MaaS 领 10 亿 Token": {
        "截止说明": "12/15 23:59 期满已结束（已过 10 天）；AIHOT 12/25 页 57 项（0）/ ¥808（−3）、卡册 57；官方 MaaS 页第 12 期缺口",
        "门槛": "Xing4.1-Preview 权重 11/25 已开放（apache-2.0、59 文件）、17,102 下载（−1,687）/ 1,285 赞（−1）；「中国电信星辰免费领 1 亿 Token」是另一张新卡、无 validThrough",
    },
    "微信小程序云开发送 10 亿 Token": {
        "截止说明": "活动到 12/31（距今 6 天）；核实日随全页转向 12/25（上期 12/24）",
    },
    "OpenAI Skydive 假期促销": {
        "量": "60 分钟/周、Default 速度，促销期至 2027-01-02 10:00 PT（北京 1/3 02:00 · 距今 9 天）；第 6 天条款未改",
        "门槛": "帮助页 115,442（−4、Updated: yesterday）、促销页 75,581（同字节、Updated: 5 days ago）、产品页 430,569（−677）",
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
    {"分组": "oss", "名称": "智谱 GLM-5.4 开放权重",
     "量": "753.99B（safetensors）/ 292 文件 / 282 分片 · GlmLoopForConditionalGeneration · mxfp8 · arXiv 2602.15763｜HF 4,275 下载 / 797 赞；OpenRouter $1.4/$4.4、1M；Devin GLM-5.4 High/Low/Max",
     "截止日": "",
     "截止说明": "无截止日（开放权重；license: other 须读原文）",
     "状态": "live",
     "门槛": "首记第 1 天；?author=zai 25 条、?search=GLM-5.4 40 条（含 13 个社区 GGUF）；OpenRouter z-ai/glm-5.4 为付费行、不在 :free 14 池"},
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

HEAD = "OpenRouter 出 inkling-small 降至 489；智谱 GLM-5.4 开放权重与 Devin 同步上线"
assert len(HEAD) <= 80, len(HEAD)
assert "|" not in HEAD
raw = io.open(HP, encoding="utf-8").read()
assert '"110"' not in raw
idx = raw.rindex("\n}")
add = ',\n "110": "' + HEAD + '"'
raw = raw[:idx] + add + raw[idx:]
io.open(HP, "w", encoding="utf-8", newline="\n").write(raw)
d = json.loads(io.open(HP, encoding="utf-8").read())
assert d["110"] == HEAD and len([k for k in d if k.isdigit()]) == 110
print("headline len =", len(HEAD))
