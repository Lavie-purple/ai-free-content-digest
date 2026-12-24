# -*- coding: utf-8 -*-
"""109 期：quick_items.csv 定点更新 + 新增 2 行 + headlines.json 追加 "109"。"""
import csv
import io
import json

WS = "C:/Users/lavie/WorkBuddy/automation-2026-09-14-00-49-15/"
QP = WS + ".workbuddy/data/quick_items.csv"
HP = WS + ".workbuddy/data/headlines.json"

rows = list(csv.DictReader(io.open(QP, encoding="utf-8-sig")))
fields = ["分组", "名称", "量", "截止日", "截止说明", "状态", "门槛"]
assert len(rows) in (147, 149), len(rows)
if len(rows) == 149:
    rows = rows[:147]

UPD = {
    "OpenRouter 免费档": {
        "量": "17 个零价档（:free 14 条、零价 token 18、prompt=0 18、:batch 94、:tee 21）｜490 条全量：进 2 / 出 0 / 留 488（五格全平）",
        "截止说明": "无截止日（动态目录；五格全平；pricing 19 行变动＝18 行数字＋1 行仅字段；12 处非价格字段）",
        "门槛": "490 条（+2）：进 tencent/hy4.1-flash、scaledown/toolcall-fast；零价 18 与 :free 14 逐条不变（zero diff / free diff 均空）；1214 输入 −41.2% / 输出 −78.3% / 缓存 +50.0%；hy4-flash 三项 −50.0%；kimi-k3.1-pro 输入 +30.5%；gemma-4-26b-a4b-it 三项 +17.6%；expiration_date 28→26、is_moderated 146→145",
    },
    "OpenCode 免费模型清单": {
        "量": "10 个唯一 id（2026-12-24 实读）｜页 135,702 字节（−407、md5 变）",
        "截止说明": "无截止日；免费段 11→10 个唯一 id（subq-savant-1.4-free 出池）；limited time 16→15",
        "门槛": "hy4-flash-free 的 id 未变、展示名由 Hy4 flash Free 改成 Hy4.1 flash Free（3 处）；原始 HTML -free 12→11 处；claude-opus-5-6 / claude-sonnet-5-6 各 1 处",
    },
    "Google Antigravity 个人免费档": {
        "量": "$0/month · 免费档 2 个模型（Gemini Helium + Gemini Hydrogen）· 第 19 期读数（/pricing 344,110、−685、md5 变）",
        "截止说明": "无结束日；/pricing 连续第 10 期 200；免费档段 Models included 2 个、Baseline agent quota refreshed weekly；ag_home 本期 000（0 字节）",
        "门槛": "配额仍无数字（第 31 期）；Gemini Helium 7 处、Gemini Hydrogen 7 处、Models included 6 处、$19.99 1 处；Gemini 4 Hydrogen 0 命中；可见 diff 为语言选择 / 导航",
    },
    "Google Antigravity 科研/安全 6 个月免费档": {
        "量": "官方逐字 free of charge for 6 months（起点为获批日）｜/pricing 344,110（−685、md5 变）、免费档 2 个模型",
        "门槛": "以申请通过为准，未给统一截止日；ag_home 本期 000（0 字节）；个人档 $0/month 与 Models included 两行均在",
    },
    "腾讯混元 Hy4 flash（WorkBuddy 内限免）": {
        "量": "WorkBuddy 客户端内限免（原价 输入 0.5 元 / 输出 2 元 每百万 token）｜三仓 29,200 / 3,790 / 3,135（合计 36,125，−649）/ likes 685（+5）；三仓全跌 −349 / −196 / −104",
        "截止说明": "12/31（官方公众号逐字「延期至 12月31日」· 距今 7 天）",
        "门槛": "三条边界不变：只免 Hy4 flash 本身（图片/视频任务切模型照扣积分）；每日额度分级；触顶可耗积分；三仓 lastModified 12/23 12:35–12:38Z（窗口内）",
    },
    "腾讯混元 Hy4 flash 开放权重": {
        "量": "220.25B 实测 · 激活 11.3B + 0.43B · 1M · Tencent Hy License 1.0｜三仓 29,200 / 3,790 / 3,135（合计 36,125，−649）/ likes 685（+5）；全族五仓合计 53,474（−742）",
        "门槛": "三仓全跌、likes +5（626+29+30）；许可 Apache 2.0 派生 + §10：对外 MaaS 过 $50M 或 1 亿 MAU 须另签",
    },
    "腾讯混元 Hy4（770B）开放权重": {
        "量": "770B 总参 / 激活 49B + 视觉 1.23B · 1M 上下文 · 78 层｜两仓 15,335 / 2,014（合计 17,349，−93）/ likes 215（0）",
        "门槛": "Hy4 涨 +9、Hy4-base 跌 −102；Hy4 点赞 202 连续持平；BF16 约 1.5TB、FP8 约 770GB —— 开放≠可本地跑；量化走 AngelSlim/Hy4-GGUF",
    },
    "腾讯 Hy4 flash 进入 OpenRouter 目录（付费 · 标价五折）": {
        "量": "tencent/hy4-flash · 付费 · 本期三项各 −50.0%：输入 $0.07→$0.035、输出 $0.281→$0.1405、缓存 $0.003→$0.0015",
        "门槛": "top_provider.context_length 1,048,576→524,288（模型级仍 1M）、max_completion_tokens 65,536→471,859；折后才是官方 0.5 元 / 2 元按 7.1 折算的一半；108 期误写「当时已五折」见第五章第 1 条",
    },
    "破晓智能 PHANES AI × 哈工大（深圳）TouchWAM 触觉灵巧操作模型（全栈开源）": {
        "量": "8,048 小时跨本体预训练 · 四项仿真基准 + 十项真机任务第一 · 5 仓（4 个 apache-2.0、1 个 license:other）｜TouchAnything-v2 0 下载 / 6 赞（+1）、TouchWAM-Pretrain 187（+16）/ 12 赞（0）、DexJoCo-VA 136 / 4、HandsOn 99 / 2、UniVTAC 0 / 3",
        "门槛": "后三仓首次取数；两仓 lastModified 仍 12/21 15:02Z；Infra 未核到独立仓；基准为官方自报",
    },
    "Cognition Devin SWE-2.1 限免": {
        "截止说明": "付费档无截止日（官方逐字 free with no end date）；试用档北京 12/9 15:59 转收费（已过 15 天 2 小时 8 分）；页 744,660 字节（同字节、md5 变）、through December 8 仍 2 处、no end date 6 处；pricing 404 第 14 期",
    },
    "亚马逊 Ergo 开放权重（1.1T / 55B 激活）": {
        "量": "1.1T 总参 / 55B 激活 / 1M 上下文 · MXFP4 626 GB 起 · 自有许可可商用｜三仓 82,929 / 9,605 / 8,754（合计 101,288，+3,214）/ likes 3,647（−1）",
        "门槛": "回补第 12 期三仓续涨（+2,887 / +204 / +123），likes 首次回落 −1；nvidia/Amazon-FMR-Ergo-NVFP4 738（+150）/ 9 赞（+1）是量化派生、不计入三仓；MaaS 年营收超 $20M 须另签",
    },
    "智谱 AutoClaw 小红书分享活动": {
        "量": "10M Tokens（1,000 积分）· 每人限一次、笔记须保持公开；M11W8 第 10 天 404、M11W9 第 8 天 404、索引 72,494 字节十三期同值",
        "门槛": "M11W5–M11W8 连续四周 404（11/23–12/20）；M11W5 404 第 33 期；索引列表仍只有 M11W1–M11W4",
    },
    "Thinking Machines Inkling 2 Mini 开放权重": {
        "量": "26.4B 总参 / 3.4B 激活 · 预训练基座同期开放｜Inkling-2-Mini 552,678（−12,740）/ 4,839 赞（+45，详情口径）；Base 14,564（+789）/ 696 赞（+3）",
        "门槛": "详情口径与 ?author=tmlab 列表差 9（4,839 vs 4,830）；Base 仓 created 12/9 21:59:57Z、apache-2.0",
    },
    "范式 Phai-A1-35B-1M 开放权重": {
        "量": "35.1B 全 BF16 · 1M · Apache-2.0｜Phai-A1 本期未单独取；同门 Phai-M1 14,506（+123）/ 20 赞（+1）",
        "门槛": "M1 是 LTX-2.x Community License，同门两个许可不能互套",
    },
    "美团 LongCat-2.5（开源 1.6T MoE）": {
        "量": "1.6T 总参 / 48B 激活 · 1M 上下文 · MIT｜downloads 4,116（−101）、likes 143（−2）；同门 LongCat-2.0 1,824（−29）/ likes 283（−1）",
        "门槛": "两仓同跌、点赞同降；083 起「不解释、只记方向」",
    },
    "MiniMax H3-Image 4K 五折（官方页）": {
        "量": "第二版第 36 天仍在架：页 289,188（同字节、md5 变；1660 2 处、2026-11-18 0 命中）；4K 14 处、5 折 4 / 5折 12",
    },
    "DeepSeek V4.1-Flash-1214 开放权重": {
        "量": "MIT · 763.2B 总参（safetensors 实算）· 1M｜downloads 175,509（+22,518）/ likes 4,920（+176）",
        "门槛": "OpenRouter 1214 输入 $0.034→$0.02（−41.2%）、输出 $0.46→$0.10（−78.3%）、缓存 $0.012→$0.018（+50.0%）；1214:batch −10.3% / −10.7%；官方两页逐字节同值",
    },
    "Mistral 5 Nano / Flash 开放权重（NemoChonk）": {
        "量": "Nano 95B 总参 / Flash 422B-A24B · license: other｜Nano 34,632（+4,879）/ 2,594 赞（+175）；Flash 8,832（+1,061）/ 944 赞（+58）",
        "门槛": "OpenRouter 两条未再动、is_open_weight 仍 false —— 权重免费下载、API 按量付费、未进免费池",
    },
    "Google EmbeddingGemma for Biomedicine 开放权重": {
        "量": "医疗多模态嵌入 · 文本 270M / 图文 440M / 统一 740M · 768 维 · HAI-DEF Terms｜主仓 2,017（+170）/ 377 赞（+50）；端侧 58（+16）/ 4；GGUF 3,386（+143）/ 3",
        "门槛": "第 7 天三仓续涨、主仓点赞 +50；官方博客自报 33 项基准中 32 项超基线",
    },
    "Meta Muse Glimmer 1.5 30B 开放权重": {
        "量": "30B dense · BF16 29.8B · Apache-2.0｜主仓 45,627（+9,048）/ 1,717 赞（+189）；同族 8 仓合计 1,655,525",
        "门槛": "GGUF 单仓 1,389,125 / 462（+195,278）；GGUF ÷ 主仓 ≈ 30.4×；OpenRouter meta/muse-glimmer-1.5 $0.30/$1.20 未变",
    },
    "Prime Intellect INTELLECT-4 开放权重": {
        "量": "284B MoE / 13B 激活 · MIT · 1M｜downloads 2,282（+646）/ likes 242（+32）；BF16 仓 397（+128）/ 6 赞（+1）",
        "门槛": "lastModified 12/22 17:26:06Z（北京 12/23 01:26，窗口外）；OpenRouter :free $0/$0 本期未动",
    },
    "Nex-AGI Nex-IC 开放权重": {
        "量": "半导体 IC 设计多模态 Agent · MIT · 约 749B｜Nex-IC 404（+90）/ 11 赞（0）；Nex-IC-Flash 178（+38）/ 10 赞（0）",
        "门槛": "OpenRouter nex-agi/nex-ic $0.60/$2.40、262,144 上下文本期未动",
    },
    "NVIDIA Nemotron-Labs-Cascade-3-30B-A3B 开放权重": {
        "量": "31.6B BF16 · MoE · openmdw-1.1｜downloads 14,012（+2,668）/ likes 971（+111，详情口径；列表 915）、40 文件",
        "门槛": "lastModified 12/23 22:19Z（北京 12/24 06:19，窗口内）；OpenRouter 490 条仍无对应 id",
    },
    "Anthropic Claude Opus 5.6 / Sonnet 5.6": {
        "量": "$4 / $20、$2 / $10 每百万 token｜官方逐字 Free 计划默认模型 = Sonnet 5.6；两模型 available on all paid plans",
        "门槛": "claude.ai Free 默认模型 ≠ 免费 API；定价页 1,490,893 同字节（md5 变）、Opus 5.6 / Sonnet 5.6 各 3 处、Free 46 全同",
    },
    "Moonshot Kimi K3.2 Flash": {
        "量": "首款 Flash 模型 · 1M 上下文 · 原生图/视频输入 · 公告价 $0.30 / $1.20、缓存 $0.006",
        "门槛": "官方逐字 API 与权重 in the coming weeks；本期 OpenRouter 490 与 HF 仍无 K3.2 命中；moonshot.html 367,862（+34）",
    },
    "NVIDIA Nemotron-Labs-Dory2.0-4B 开放权重": {
        "量": "4B 级 · 三仓 BF16 / NVFP4 / GGUF · license: other｜BF16 645（+643）/ 101 赞（+68）、NVFP4 339（+337）/ 23（+13）、GGUF 3,037（+3,037）/ 117（+96）",
        "门槛": "第 2 期；likes 为 ?author=nvidia 列表快照；OpenRouter 490 条未见；权重开放 ≠ 免费 API",
    },
    "Qoder 国际版 / 国内版 MiniMax M4 每日限免": {
        "截止说明": "12/12 24:00（北京）已结束，过 11 天 18 小时 7 分；两版活动页 304,124 / 294,923 字节（+3,743 / +4,263、md5 变、未摘页；可见文本 diff 为空）",
    },
    "fal 上线阿里 HappyWan（登录送 2 段）": {
        "量": "免费 2 段 480p（launch week 起 12/7，仅 fal Agent 内）｜付费计划 12/21 前入：Starter 5 / Standard 15 / Pro 100 / Max 250 段 720p，用至 1/31｜第 17 次复核仍在、页 532,728 字节（+1,380、md5 变、可见文本 diff 为空）",
        "截止说明": "12/21 领取截止（官方页 by December 21，已过 3 天、文案未撤）；250 段 720p 按 by December 21；2 段仍在（第 17 次复核）",
    },
    "电信星辰 MaaS 领 10 亿 Token": {
        "截止说明": "12/15 23:59 期满已结束（已过 9 天）；AIHOT 12/24 页 57 项（0）/ ¥811（0）、卡册 57；官方 MaaS 页第 11 期缺口",
        "门槛": "Xing4.1-Preview 权重 11/25 已开放（apache-2.0、59 文件）、18,789 下载（−1,490）/ 1,286 赞（−1）；「中国电信星辰免费领 1 亿 Token」是另一张新卡、无 validThrough",
    },
    "微信小程序云开发送 10 亿 Token": {
        "截止说明": "活动到 12/31（距今 7 天）；核实日随全页转向 12/24（上期 12/23）：卡面模型列 hy4-flash / hy4 / DeepSeek V4.1 Flash／1017 + 生图 hy-image-v3.5-preview —— 模型清单未变，活动没变",
    },
    "OpenAI Skydive 假期促销": {
        "量": "60 分钟/周、Default 速度，促销期至 2027-01-02 10:00 PT（北京 1/3 02:00 · 距今 10 天）；第 5 天条款未改",
        "门槛": "Plus（EEA/英/瑞以外）与 Business 标准席自动获得，don't need to sign up；到期失去访问、剩余分钟不保留；帮助页 115,446（+697）、促销页 75,581（−1）、产品页 431,246（+1,009）",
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
    {"分组": "api", "名称": "腾讯混元 Hy4.1 flash（WorkBuddy 限时免费）",
     "量": "220.26B 实测总参 · 1M · 首记第 1 天｜WorkBuddy 已首发接入、限时免费至 2027-01-31（IT之家转述官方公众号）",
     "截止日": "2027-01-31",
     "截止说明": "1/31（IT之家 12/24 14:44 逐字「限时免费至 2027 年 1 月 31 日」· 距 12/24 为 38 天）",
     "状态": "live",
     "门槛": "媒体口径、未取到 WorkBuddy 官方页；同稿称自动电脑操作能力已在 WorkBuddy 正式上线、OSWorld 2.1 成功率 74.9%（官方自报）"},
    {"分组": "oss", "名称": "腾讯混元 Hy4.1 flash 开放权重",
     "量": "220.26B 实测总参（safetensors）/ INT4 量化 91.74B · 1M · tencent-hy-license｜tencent/Hy4.1-flash 6 下载 / 176 赞（详情）、INT4 2 / 13；第三方 RadixArk NVFP4 4 / 2 不计入",
     "截止日": "",
     "截止说明": "无截止日（开放权重；license: other → tencent-hy-license，须读 LICENSE 原文）",
     "状态": "live",
     "门槛": "首记第 1 天；两仓 created 12/22 12:27Z（早于窗口）、lastModified 12/24 08:06Z（窗口内）；OpenRouter tencent/hy4.1-flash $0.035/$0.1405、is_open_weight true"},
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

HEAD = "腾讯混元 Hy4.1 flash 发布并开源，WorkBuddy 首发接入限时免费至 2027-01-31"
assert len(HEAD) <= 80, len(HEAD)
assert "|" not in HEAD
raw = io.open(HP, encoding="utf-8").read()
assert '"109"' not in raw
idx = raw.rindex("\n}")
add = ',\n "109": "' + HEAD + '"'
raw = raw[:idx] + add + raw[idx:]
io.open(HP, "w", encoding="utf-8", newline="\n").write(raw)
d = json.loads(io.open(HP, encoding="utf-8").read())
assert d["109"] == HEAD and len([k for k in d if k.isdigit()]) == 109
print("headline len =", len(HEAD))
