# -*- coding: utf-8 -*-
"""111 期：quick_items.csv 定点更新 + 新增 1 行 + headlines.json 追加 "111"。"""
import csv
import io
import json

WS = "C:/Users/lavie/WorkBuddy/automation-2026-09-14-00-49-15/"
QP = WS + ".workbuddy/data/quick_items.csv"
HP = WS + ".workbuddy/data/headlines.json"

rows = list(csv.DictReader(io.open(QP, encoding="utf-8-sig")))
fields = ["分组", "名称", "量", "截止日", "截止说明", "状态", "门槛"]
assert len(rows) in (150, 151), len(rows)

UPD = {
    "OpenRouter 免费档": {
        "量": "17 个零价档（:free 14 条、零价 token 18、prompt=0 18、:batch 94、:tee 22）｜491 条全量：进 2 / 出 0 / 留 489（仅 :tee +1）",
        "截止说明": "无截止日（动态目录；五格仅 :tee 21→22；pricing 15 行变动＝12 行数字＋3 行仅字段；7 处非价格字段）",
        "门槛": "491 条（+2）：进 moonshotai/kimi-k3.2-flash、tencent/hy4.1-flash:tee；零价 18 与 :free 14 逐条不变（zero diff / free diff 均空）；v4-pro-0813 三项 +100.0%、v4.1-flash 输入 −61.5% / 缓存 +800.0%、1214 输入 +100.0% / 缓存 −80.0%；is_open_weight 193→194",
    },
    "OpenCode 免费模型清单": {
        "量": "10 个唯一 id（2026-12-26 实读）｜页 135,702 字节（同字节、md5 同值 f071490f）",
        "截止说明": "无截止日；免费段 10 个唯一 id 不变；limited time 15 处",
        "门槛": "原始 HTML -free 11 处、Free models 4 处、claude-opus-5-6 / claude-sonnet-5-6 各 1 处全同",
    },
    "Google Antigravity 个人免费档": {
        "量": "上期 $0/month · 免费档 2 个模型（Gemini Helium + Gemini Hydrogen）｜本期 /pricing 000、未复核",
        "截止说明": "无结束日；/pricing 由 200 转 000（连续 11 期 200 后首断）；ag_home 恢复 200（217,905 字节，首页无定价表）",
        "门槛": "状态改 🟡；上期 Gemini Helium 7 处、Gemini Hydrogen 7 处、Models included 6 处、$19.99 1 处；ag_home 仅首页",
    },
    "Google Antigravity 科研/安全 6 个月免费档": {
        "量": "官方逐字 free of charge for 6 months（起点为获批日）｜/pricing 本期 000；ag_home 恢复 200（217,905）",
        "门槛": "以申请通过为准，未给统一截止日；/pricing 未复核，上期 $0/month 与 Models included 两行仍在",
    },
    "腾讯混元 Hy4 flash（WorkBuddy 内限免）": {
        "量": "三仓 29,157 / 3,490 / 3,998（合计 36,645，−109）/ likes 688（+3）",
        "截止说明": "12/31（官方公众号逐字「延期至 12月31日」· 距今 5 天）",
        "门槛": "Hy4-flash-base +164、Hy4-flash-FP8 −230、Hy4-flash −43；三仓 lastModified 12/23 12:35–12:38Z 未动",
    },
    "腾讯混元 Hy4 flash 开放权重": {
        "量": "220.25B 实测 · 激活 11.3B + 0.43B · 1M｜三仓 29,157 / 3,490 / 3,998（合计 36,645，−109）/ likes 688（+3）；全族五仓合计 54,035（−196）",
        "门槛": "Hy4-flash-base +164、Hy4-flash-FP8 −230、Hy4-flash −43；likes 626+29+33=688（+3）；全族点赞 907（+6）",
    },
    "腾讯混元 Hy4（770B）开放权重": {
        "量": "770B 总参 / 激活 49B + 视觉 1.23B · 1M 上下文｜两仓 15,539 / 1,851（合计 17,390，−87）/ likes 219（+3）",
        "门槛": "Hy4 涨 +19、Hy4-base 跌 −106；Hy4 点赞 205（+3）",
    },
    "腾讯 Hy4 flash 进入 OpenRouter 目录（付费 · 标价五折）": {
        "量": "tencent/hy4-flash · 付费 · 三项 $0.035 / $0.1405 / $0.0015 未再动",
        "门槛": "top_provider.context_length 524,288（模型级仍 1M）、max_completion_tokens 471,859；:tee 变体为 hy4.1-flash:tee（$0.15 / $0.60）",
    },
    "破晓智能 PHANES AI × 哈工大（深圳）TouchWAM 触觉灵巧操作模型（全栈开源）": {
        "量": "8,048 小时跨本体预训练 · 5 仓｜TouchAnything-v2 0 / 6 赞（0）、TouchWAM-Pretrain 200（+11）/ 12 赞（0）、DexJoCo-VA 151 / 4、HandsOn 107 / 2、UniVTAC 0 / 3",
        "门槛": "两仓 lastModified 仍 12/21 15:02Z；Infra 未核到独立仓；基准为官方自报",
    },
    "Cognition Devin SWE-2.1 限免": {
        "截止说明": "付费档无截止日（官方逐字 free with no end date）；试用档北京 12/9 15:59 转收费（已过 17 天 2 小时 8 分）；页 746,611 字节（同字节、md5 变 896ad326）、GLM-5.4 仍 6 处；pricing 404 第 16 期（504,315 字节）",
    },
    "亚马逊 Ergo 开放权重（1.1T / 55B 激活）": {
        "量": "1.1T 总参 / 55B 激活 / 1M 上下文 · MXFP4 626 GB 起｜三仓 89,817 / 10,598 / 9,050（合计 109,465，+5,107）/ likes 3,660（+10）",
        "门槛": "三仓续涨（+4,285 / +624 / +198）、likes 三仓齐涨；nvidia/Amazon-FMR-Ergo-NVFP4 1,010（+140）/ 10 赞（+1）是量化派生、不计入三仓",
    },
    "智谱 AutoClaw 小红书分享活动": {
        "量": "10M Tokens（1,000 积分）· M11W8 第 12 天 404、M11W9 第 10 天 404、索引 72,494 字节十五期同值（md5 311eb250）",
        "门槛": "M11W5–M11W9 连续五周 404（11/23–12/27）；M11W5 404 第 35 期；索引列表仍只有 M11W1–M11W4",
    },
    "Thinking Machines Inkling 2 Mini 开放权重": {
        "量": "26.4B 总参 / 3.4B 激活 · 预训练基座同期开放｜Inkling-2-Mini 514,241（−24,946）/ 4,893 赞（+13，详情口径）；Base 16,587（+1,368）/ 701 赞（+1）",
        "门槛": "详情口径与 ?author=tmlab 列表差 2（4,893 vs 4,891）；Base 仓 created 12/9 21:59:57Z、apache-2.0",
    },
    "范式 Phai-A1-35B-1M 开放权重": {
        "量": "35.1B 全 BF16 · 1M · Apache-2.0｜Phai-A1 本期未单独取；同门 Phai-M1 17,349（+2,801）/ 20 赞（0）",
        "门槛": "M1 是 LTX-2.x Community License，同门两个许可不能互套",
    },
    "美团 LongCat-2.5（开源 1.6T MoE）": {
        "量": "1.6T 总参 / 48B 激活 · 1M 上下文 · MIT｜downloads 4,026（−59）、likes 143（0）；同门 LongCat-2.0 1,848（+1）/ likes 283（0）",
        "门槛": "一跌一涨、点赞持平；083 起「不解释、只记方向」",
    },
    "MiniMax H3-Image 4K 五折（官方页）": {
        "量": "第二版第 38 天仍在架：页 289,188（同字节、md5 变；1660 2 处、2026-11-18 0 命中）；4K 14 处、5 折 4 / 5折 12",
    },
    "DeepSeek V4.1-Flash-1214 开放权重": {
        "量": "MIT · 763.2B 总参（safetensors 实算）· 1M｜downloads 222,338（+27,071）/ likes 5,139（+109）",
        "门槛": "OpenRouter 1214 输入 +100.0%（$0.01→$0.02）、输出 −16.7%（$0.12→$0.10）、缓存 −80.0%（$0.09→$0.018）；1214:batch +4.0% / +0.7%；max_completion_tokens 943,718",
    },
    "Mistral 5 Nano / Flash 开放权重（NemoChonk）": {
        "量": "Nano 95B 总参 / Flash 422B-A24B · license: other｜Nano 49,818（+11,090）/ 2,802 赞（+99）；Flash 11,550（+1,703）/ 996 赞（+17）",
        "门槛": "OpenRouter 两条 is_open_weight true；权重免费下载、API 按量付费、未进免费池",
    },
    "Google EmbeddingGemma for Biomedicine 开放权重": {
        "量": "医疗多模态嵌入 · 768 维 · HAI-DEF Terms｜主仓 2,461（+290）/ 426 赞（+3）；端侧 69（+10）/ 4；GGUF 4,005（+428）/ 3",
        "门槛": "第 9 天三仓续涨；官方博客自报 33 项基准中 32 项超基线",
    },
    "Meta Muse Glimmer 1.5 30B 开放权重": {
        "量": "30B dense · BF16 29.8B · Apache-2.0｜主仓 74,938（+20,637）/ 1,972 赞（+155）；同族 8 仓合计 2,107,906",
        "门槛": "GGUF 单仓 1,743,989 / 508（+170,409）；GGUF ÷ 主仓 ≈ 23.27×；OpenRouter meta/muse-glimmer-1.5 $0.30/$1.20 未变；列表 1,934 / trending 1,939",
    },
    "Prime Intellect INTELLECT-4 开放权重": {
        "量": "284B MoE / 13B 激活 · MIT · 1M｜downloads 4,118（+1,205）/ likes 280（+6）；BF16 仓 739（+243）/ 6 赞（0）",
        "门槛": "lastModified 12/24 13:24Z（北京 12/24 21:24，早于本期窗口）；OpenRouter :free $0/$0 本期未动",
    },
    "Nex-AGI Nex-IC 开放权重": {
        "量": "半导体 IC 设计多模态 Agent · MIT · 约 749B｜Nex-IC 625（+119）/ 11 赞（0）；Nex-IC-Flash 265（+37）/ 10 赞（0）",
        "门槛": "OpenRouter nex-agi/nex-ic $0.60/$2.40、262,144 上下文本期未动",
    },
    "NVIDIA Nemotron-Labs-Cascade-3-30B-A3B 开放权重": {
        "量": "31.6B BF16 · MoE · openmdw-1.1｜downloads 20,602（+4,192）/ likes 1,104（+64，详情口径；列表 1,094、trending 1,096）、40 文件（0）",
        "门槛": "lastModified 12/23 22:19Z 未变；OpenRouter 491 条仍无对应 id",
    },
    "Anthropic Claude Opus 5.6 / Sonnet 5.6": {
        "量": "$4 / $20、$2 / $10 每百万 token｜Free 计划默认模型 = Sonnet 5.6；两模型 available on all paid plans",
        "门槛": "claude.ai Free 默认模型 ≠ 免费 API；定价页 1,490,893 同字节、md5 变、Opus 5.6 / Sonnet 5.6 各 3 处、Free 46 全同；anthropic_news 349,867 同字节，可见 diff 仅日期 12/25→12/26",
    },
    "Moonshot Kimi K3.2 Flash": {
        "量": "首款 Flash 模型 · 1M 上下文 · 原生图/视频输入 · 公告价 $0.30 / $1.20、缓存 $0.006｜OpenRouter 已上线 $0.30 / $1.20、1,048,576 上下文",
        "门槛": "OpenRouter 491 条出现 moonshotai/kimi-k3.2-flash（is_open_weight false、hf_id 空）；HF 仍无 K3.2 权重仓；moonshot.html 367,871 同字节、kimi_blog 292,818（−3,998）、kimi_home 79,787（−4）",
    },
    "NVIDIA Nemotron-Labs-Dory2.0-4B 开放权重": {
        "量": "4B 级 · 三仓 BF16 / NVFP4 / GGUF · license: other｜GGUF 83,656 / 352 赞、NVFP4 2,442 / 58 赞、BF16 5,417 / 234 赞（详情）",
        "门槛": "第 4 期详情：三仓合计 91,515 / 644；?author=nvidia 列表 58,433/330、1,814/54、3,866/228 与详情不同、以详情为准；OpenRouter 491 条未见",
    },
    "Qoder 国际版 / 国内版 MiniMax M4 每日限免": {
        "截止说明": "12/12 24:00（北京）已结束，过 13 天 18 小时 7 分；两版活动页 304,193 / 294,989 字节（同字节、md5 同值 0c10e041 / 4454ecc7、未摘页；可见文本 diff 为空）",
    },
    "fal 上线阿里 HappyWan（登录送 2 段）": {
        "量": "免费 2 段 480p｜第 19 次复核仍在、页 533,513 字节（+39、md5 变、可见文本 diff 为空）",
        "截止说明": "12/21 领取截止（官方页 by December 21，已过 5 天、文案未撤）；2 段仍在（第 19 次复核）",
    },
    "电信星辰 MaaS 领 10 亿 Token": {
        "截止说明": "12/15 23:59 期满已结束（已过 11 天）；AIHOT 12/26 页 57 项（0）/ ¥808（0）、卡册 57；官方 MaaS 页第 13 期缺口",
        "门槛": "Xing4.1-Preview 权重 11/25 已开放（apache-2.0、59 文件）、13,598 下载（−3,504）/ 1,285 赞（0）；「中国电信星辰免费领 1 亿 Token」是另一张新卡、无 validThrough",
    },
    "微信小程序云开发送 10 亿 Token": {
        "截止说明": "活动到 12/31（距今 5 天）；核实日 12/23（未随全页转向 12/26，上期同 12/23）",
    },
    "OpenAI Skydive 假期促销": {
        "量": "60 分钟/周、Default 速度，促销期至 2027-01-02 10:00 PT（北京 1/3 02:00 · 距今 8 天）；第 7 天条款未改",
        "门槛": "帮助页 115,858（+416、Updated: 19 hours ago）、促销页 75,580（−1、Updated: 6 days ago）、产品页 430,522（−47）",
    },
    "腾讯混元 Hy4.1 flash（WorkBuddy 限时免费）": {
        "量": "限时免费至 2027-01-31（媒体口径；按 12/26 距今 36 天）；第 3 天",
        "截止说明": "1/31（IT之家 12/24 14:44 逐字「限时免费至 2027 年 1 月 31 日」· 距今 36 天）",
    },
    "腾讯混元 Hy4.1 flash 开放权重": {
        "量": "220.26B 实测 / INT4 91.74B · 151 文件｜Hy4.1-flash 4,769 / 376 赞、INT4 3,444 / 38 赞；两仓合计 8,213 / 414",
        "门槛": "lastModified 12/24 08:06Z 未变（早于窗口、上期误标窗口内）；?author=tencent 列表 2,967/360、2,373/35；OpenRouter hy4.1-flash 主行未动、:tee 新进",
    },
    "百度 ERNIE 5.5 Flash Preview 开放权重": {
        "量": "Apache-2.0 · 280B 总参 / 14B 激活 · 1M｜三仓 29,503 / 2,956 / 6,310（合计 38,769，−887）/ likes 453（0）",
        "门槛": "三仓同跌、likes 三仓全平；?author=baidu 仍 43 仓",
    },
    "百度文心 Unlimited-SVG 开放权重": {
        "量": "约 0.5B 激活 · MIT · 单分片｜downloads 70,068（+4,140）/ likes 3,637（+5）、20 文件",
        "门槛": "lastModified 12/16 07:41Z 未变；读数统一以落盘 JSON 为准",
    },
    "智谱 GLM-5.4 开放权重": {
        "量": "753.99B / 292 文件 / 282 分片 · GlmLoopForConditionalGeneration｜HF 11,852 下载 / 893 赞；OpenRouter $1.4/$4.4、1M；Devin GLM-5.4 High/Low/Max",
        "门槛": "第 2 天；?author=zai 30 条、?search=GLM-5.4 30 条；BF16 15,294/63、FP8 4,590/21（详情口径）",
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
    {"分组": "oss", "名称": "蚂蚁百灵 Ling-3.3-flash 开放权重",
     "量": "71 文件 · 564.47B（safetensors）· F8_E4M3 · MIT · image-text-to-text｜HF 1,283 下载 / 288 赞",
     "截止日": "",
     "截止说明": "无截止日（开放权重；MIT）",
     "状态": "live",
     "门槛": "created 2026-12-24T06:30:25Z、lastModified 12/25 16:51:22Z、usedStorage 566,702,211,967；tags 含 bailing_moe_v3_vl / fp8 / custom_code；OpenRouter inclusionai 前缀仍 4 条（不含本仓）"},
]
names = set(r["名称"] for r in rows)
for nr in NEW:
    if nr["名称"] in names:
        continue
    rows.append(nr)

with io.open(QP, "w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=fields, quoting=csv.QUOTE_MINIMAL, lineterminator="\n")
    w.writeheader()
    for r in rows:
        w.writerow({k: r.get(k, "") for k in fields})
print("quick_items =", len(rows), "行（新增", len(NEW), "行）")

HEAD = "OpenRouter 491 进 kimi-k3.2-flash 与 hy4.1-flash:tee；Antigravity /pricing 归零"
assert len(HEAD) <= 80, len(HEAD)
assert "|" not in HEAD
raw = io.open(HP, encoding="utf-8").read()
assert '"111"' not in raw
idx = raw.rindex("\n}")
add = ',\n "111": "' + HEAD + '"'
raw = raw[:idx] + add + raw[idx:]
io.open(HP, "w", encoding="utf-8", newline="\n").write(raw)
d = json.loads(io.open(HP, encoding="utf-8").read())
assert d["111"] == HEAD and len([k for k in d if k.isdigit()]) == 111
print("headline len =", len(HEAD))
