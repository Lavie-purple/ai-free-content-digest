# -*- coding: utf-8 -*-
"""103 期：quick_items.csv 定点点改 + 追加 2 行 + headlines.json 追加 "103"。"""
import csv
import io
import json

WS = "C:/Users/lavie/WorkBuddy/automation-2026-09-14-00-49-15/"
QP = WS + ".workbuddy/data/quick_items.csv"
HP = WS + ".workbuddy/data/headlines.json"

rows = list(csv.DictReader(io.open(QP, encoding="utf-8-sig")))
fields = ["分组", "名称", "量", "截止日", "截止说明", "状态", "门槛"]

UPD = {
    "OpenRouter 免费档": {
        "量": "16 个零价档（:free 13 条、零价 token 16、prompt=0 17、:batch 88、:tee 13）｜473 条全量：进 2 / 出 1 / 留 471",
        "截止说明": "无截止日（动态目录；本期三格零价口径全平、:batch −1）",
        "门槛": "max_price=0 不等于免费（lyria-4 按次 $0.10）；:free 13；进 mistral-5-flash/-nano 均为付费档、未进免费池；出 morph-v3-fast:batch；1214 平台价 $0.034/$0.46 的 overrides 仍未回填",
    },
    "OpenCode 免费模型清单": {
        "量": "11 个唯一 id（2026-12-18 实读）｜页 129,063 字节（两期同值、md5 同）",
        "截止说明": "无截止日；11 个 -free id 不变，上期新增付费 1214 三档与 Transcription 7 + Speech 6 仍在",
        "门槛": "免费段没有变；Free models 文案仍 DeepSeek V4.1 Flash 1214 Free；转录/语音不进免费档也不进 Go",
    },
    "Google Antigravity 个人免费档": {
        "量": "$0/month · 免费档 1 个模型（Gemini 4 Hydrogen）· 第 13 期读数（/pricing 205,495 同值、ag_home 229,565 均 200）",
        "截止说明": "无结束日；页头横幅 Gemini 4 Neon and Orchestrator now in Google Antigravity；付费档仍 Neon / Carbon / Orchestrator / Claude 5.5，免费档仍 1",
        "门槛": "Baseline agent quota 仍无数字（第 25 期）；/pricing 连续第 4 期 200",
    },
    "中国电信 Xing4.1-Preview 开放权重": {
        "量": "285B 总参 / 17B 激活 · 1M 上下文 · Apache-2.0 · 59 个文件｜20,138 下载（+107）/ 1,297 likes（0）；AIHOT 12/18 页 54 项 / ¥809",
        "门槛": "BF16 约 573GB；官方 MaaS 页仍未核到（第 6 期缺口）；权重 Apache-2.0 不随活动收回",
    },
    "电信星辰 MaaS 领 10 亿 Token": {
        "截止说明": "12/15 23:59 期满已结束（已过 3 天）；AIHOT 12/18 页 54 项（0）/ ¥809（−1）、卡册 54",
        "门槛": "12/15 三张到期卡已不在页；官方 MaaS 页仍未核到（第 6 期缺口）",
    },
    "fal 上线阿里 HappyWan（登录送 2 段）": {
        "量": "免费 2 段 480p（launch week 起 12/7，仅 fal Agent 内）｜付费计划 12/21 前入：Starter 5 / Standard 15 / Pro 100 / Max 250 段 720p，用至 1/31｜第 11 次复核仍在、页 529,560 字节（−505）",
        "截止说明": "12/21 领取截止（官方改文案，距 12/18 3 天）；250 段 720p 按 by December 21；2 段仍在（第 11 次复核）",
        "门槛": "必须登录；只有 480p；首 7 天 5 折是限时价、不是免费；文案日期会改，不把它当固定截止",
    },
    "Qoder 国际版 / 国内版 MiniMax M4 每日限免": {
        "截止说明": "12/12 24:00（北京）已结束，过 5 天 18 小时 7 分；两版活动页 866,962 / 619,504 字节（.com +300、.cn 同值）",
        "门槛": "每日额度 00:00 重置、不结转、过期不能补领；权重仍未开；新档位不代表本活动复活；活动页已降为季度复核",
    },
    "智谱 AutoClaw 国内站 M11W4 每周福利（100M Tokens）": {
        "截止说明": "11/29 23:59 已收口（已过 19 天）；M11W8 第 4 天 404、M11W9 第 2 天 404；索引 72,494 字节七期同值",
        "门槛": "锁客户端、导不出 API；连续三周缺席成立；M11W5 第 27 期仍 404",
    },
    "智谱 AutoClaw 小红书分享活动": {
        "量": "10M Tokens（1,000 积分）· 每人限一次、笔记须保持公开；M11W8 第 4 天 404、M11W9 第 2 天 404、索引 72,494 字节七期同值",
    },
    "Cognition Devin SWE-2.1 限免": {
        "截止说明": "付费档无截止日（官方逐字 free with no end date）；试用档北京 12/9 15:59 转收费；页 742,668 字节（md5 变）、through December 8 仍 2 处；pricing 404 第 8 期",
    },
    "微信小程序云开发送 10 亿 Token": {
        "截止说明": "活动到 12/31；核实日随全页转向 12/18 标签：卡面模型列 hy4-flash / hy4 / DeepSeek V4.1 Flash／1017 + 生图 hy-image-v3.5-preview —— 模型清单未变，活动没变",
    },
    "MiniMax H3-Image 4K 五折（官方页）": {
        "量": "第二版第 30 天仍在架：页 287,115（+70；1660 2 处、2026-11-18 0 命中）；4K 14 处、5 折 4 / 5折 12",
    },
    "腾讯混元 Hy4 flash 开放权重": {
        "量": "220.25B 实测 · 激活 11.3B + 0.43B · 1M · Tencent Hy License｜三仓 33,065 / 5,375 / 4,036（合计 42,476，+1,200）/ likes 676（+3）",
    },
    "腾讯混元 Hy4（770B）开放权重": {
        "量": "770B 总参 / 激活 49B + 视觉 1.23B · 1M 上下文 · 78 层｜两仓 14,291 / 2,642（合计 16,933，+656）/ likes 214（+1）",
    },
    "阿里 Qwen4-35B-A3B 开放权重（35B 总参 / 3B 激活 / 1M 上下文）": {
        "量": "Apache-2.0 · 55 个文件 · 33 分片｜378,565 下载（+22,603）/ 10,387 likes（+129）；-FP8 387,543（+77,870）/ 1,139（+11）",
    },
    "Qwen4-35B-A3B 的 GGUF 量化版（unsloth 等）": {
        "量": "4-bit 量化、单文件可跑 · 社区仓 ≥ 200 个变体（limit=200 打满）｜200 条合计 102,366,702（+6,416,534，破 1 亿）；unsloth 34,959,868（+1,533,583）",
    },
    "百度文心 Unlimited-SVG 开放权重": {
        "量": "约 0.5B 激活 · 图片转可编辑 SVG · MIT · 单分片 · 20 文件｜49,907 下载（+2,893）/ 3,477 likes（+18）",
    },
    "百度 ERNIE 5.5 Flash Preview 开放权重": {
        "量": "280B 总参 / 14B 激活 · 1M 上下文 · Apache-2.0 · 143 个文件｜三仓 27,801 / 2,937 / 5,311（合计 36,049，+960）/ likes 501（0）",
    },
    "亚马逊 Ergo 开放权重（1.1T / 55B 激活）": {
        "量": "1.1T 总参 / 55B 激活 / 1M 上下文 · MXFP4 626 GB 起｜三仓 67,266 / 8,410 / 8,024（合计 83,700，+4,240）/ likes 3,535（+8）；另 nvidia/Ergo-NVFP4 210 下载（+138）/ 6 赞",
    },
    "Thinking Machines Inkling 2 Mini 开放权重": {
        "量": "26.4B 总参 / 3.4B 激活（循环层跑 3 次）· 权重约 20GB｜533,226 下载（+16,701）/ 4,592 likes（+25）；Mini-Base 8,236（+1,112）/ 523（+13）",
    },
    "面壁 MiniCPM5-15B-A2.5B 开放权重（端侧 MoE）": {
        "量": "15B 总参 / 2.5B 激活 · Apache-2.0 · 16 个文件 · 手机与 PC 本地跑｜77,309 下载（+8,268）/ 1,443 likes（+1）；官方 GGUF 仓 299,000（+19,561）",
    },
    "美团 LongCat-2.5（开源 1.6T MoE）": {
        "量": "MIT · 1.6T 总参 / 48B 激活 · 1M 上下文 · 文本+图+视频 · 231 个文件｜4,470 下载（−174）/ 143 likes（0）；同门 LongCat-2.0 1,889（−25）",
    },
    "DeepSeek V4.1-Flash-1214 开放权重": {
        "量": "MIT · 763.2B 总参（safetensors 实算）· 1M 上下文 · 85 个文件 / 48 分片 · 约 510.3 GB｜HF 66,827 下载（+22,319）/ 3,555 赞（+160）",
        "门槛": "OpenRouter 平台价 $0.034/$0.46、6 段 overrides 仍未回填；官方价目表未变（$0.15/$0.60 闲时）",
    },
    "XingChen-AGI Xing-VL2.0-Decision-20261215 开放权重": {
        "量": "Qwen3.8-27B 底座 · 图像多选决策 · 26.1B 总参 · Apache-2.0 · 52.2 GB｜30 下载（+12）/ 0 赞；README 自报 83.84（12,210 题 / 11 基准）",
    },
    "腾讯 LIVoice-Simul-4B 开放权重": {
        "量": "流式同传 · 6.3B · audio-to-audio · 15.1 GB · 27 文件 · gated: auto｜133 下载（+86）/ 14 赞（+2）",
        "截止说明": "无截止日（开放权重；created 12/14 19:42 北京，100 窗口内漏登、101 补登；lastModified 12/17 09:22Z）",
    },
    "范式 Phai-M1 视频生成开放权重": {
        "量": "LTX-2.x Community License｜12,172 下载（+291）/ 18 赞（0）；同门 Phai-A1 本期未单独取",
    },
}

hit = set()
for r in rows:
    if r["名称"] in UPD:
        hit.add(r["名称"])
        for k, v in UPD[r["名称"]].items():
            r[k] = v
assert hit == set(UPD), (set(UPD) - hit)

NEW = [
    {
        "分组": "oss",
        "名称": "Mistral 5 Nano / Flash 开放权重（NemoChonk）",
        "量": "Nano 95B 总参 / 7B 激活、Flash 422B / 24B 激活 · 1M 上下文 · 多模态 + agentic + reasoning + coding · 与 NVIDIA 联合 · Mistral Ecosystem Open-Weight 5（改版 MIT）｜HF 两仓 downloads 0、created 12/16 13:27–13:29Z",
        "截止日": "",
        "截止说明": "无截止日（开放权重；license: other 须读原文，模型托管商 / 大营收公司须另签）",
        "状态": "live",
        "门槛": "权重免费下载、API 按量付费（OpenRouter mistral-5-flash $0.105/$0.30、mistral-5-nano $0.0525/$0.15，is_open_weight: false）；未进免费池；仓 created 早于官方公告约 1 天属补登（避坑 443）",
    },
    {
        "分组": "oss",
        "名称": "Google EmbeddingGemma for Biomedicine 开放权重",
        "量": "医疗多模态嵌入 · 文本 270M / 图文 440M / 统一 740M（含 300M 音频编码器）· 768 维 · 8192 上下文 · HAI-DEF Terms｜google/embeddinggemma-biomed 109 下载 / 31 赞，LiteRT / GGUF 端侧仓 0 下载",
        "截止日": "",
        "截止说明": "无截止日（开放权重；license: other → HAI-DEF Terms，须读原文）",
        "状态": "live",
        "门槛": "HF / Gemini / Kaggle 可下、LiteRT-LM / GGUF / Ollama 支持；官方自报 33 项基准 32 项超基线、未复现；权重免费 ≠ API 免费",
    },
]
for n in NEW:
    ex = [r for r in rows if r["名称"] == n["名称"]]
    if ex:
        ex[0].update(n)
    else:
        rows.append(n)

with io.open(QP, "w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=fields, quoting=csv.QUOTE_MINIMAL, lineterminator="\n")
    w.writeheader()
    for r in rows:
        w.writerow({k: r.get(k, "") for k in fields})
print("quick_items =", len(rows), "行")

HEAD = "Mistral 5 开源双雄（权重免费/API 付费）；OpenRouter 全量 473、免费三格全平；GGUF 破 1 亿；AIHOT 54 项/¥809"
assert len(HEAD) <= 80, len(HEAD)
assert "|" not in HEAD
raw = io.open(HP, encoding="utf-8").read()
assert '"103"' not in raw
idx = raw.rindex("\n}")
add = ',\n "103": "' + HEAD + '"'
raw = raw[:idx] + add + raw[idx:]
io.open(HP, "w", encoding="utf-8", newline="\n").write(raw)
d = json.loads(io.open(HP, encoding="utf-8").read())
assert d["103"] == HEAD and len([k for k in d if k.isdigit()]) == 103
print("headline len =", len(HEAD))
