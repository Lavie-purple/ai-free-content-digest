# -*- coding: utf-8 -*-
"""100 期：quick_items.csv 定点点改 + headlines.json 追加 "100"。"""
import csv
import io

WS = "C:/Users/lavie/WorkBuddy/automation-2026-09-14-00-49-15/"
QP = WS + ".workbuddy/data/quick_items.csv"
HP = WS + ".workbuddy/data/headlines.json"

rows = list(csv.DictReader(io.open(QP, encoding="utf-8-sig")))
fields = ["分组", "名称", "量", "截止日", "截止说明", "状态", "门槛"]

UPD = {
    "OpenRouter 免费档": {
        "量": "14 个免费档（:free 13 条、零价计量 15、prompt=0 16、:batch 88、:tee 13）｜469 条全量：进 1（deepseek-v4.1-flash-1214）/ 出 0 / 留 468",
        "截止说明": "无截止日（动态目录；本期集合 diff 实算，五格全平）",
        "门槛": "只数 :free 与零价（两个口径不同）；prompt=0 实算 16，含 openrouter/free 路由项；?prompt_price=0 返回全量、参数无效",
    },
    "OpenCode 免费模型清单": {
        "量": "11 个唯一 id（2026-12-15 实读）｜页 115,912 字节（同值）",
        "截止说明": "无截止日；muse-ember-1.1-free / deepseek-v4.1-flash-free / flint-v1.1-free 仍在",
        "门槛": "静态只说明页面没动；官方 deepseek-flash 已切 1214、平台 id 仍叫旧名；🟢/live 差 1 那条",
    },
    "Google Antigravity 个人免费档": {
        "量": "$0/month · 免费档 1 个模型（Gemini 4 Hydrogen）· 第 10 期读数（/pricing 恢复 200、188,052 字节）",
        "截止说明": "无结束日；11/30 移除三个第三方模型已执行（Will be removed 0 处）；/pricing 本期 200、ag_home 000",
        "门槛": "Baseline agent quota 仍无数字（第 21 期）；data-tier=freeAndPlus 本期实读；首页字节不替代定价页",
    },
    "中国电信 Xing4.1-Preview 开放权重": {
        "量": "285B 总参 / 17B 激活 · 1M 上下文 · Apache-2.0 · 59 个文件｜19,804 下载（+103）/ 1,297 likes（−2）；12/7 电信生态大会「正式发布」，权重 11/25 已开",
        "门槛": "BF16 约 573GB，本地跑不起来；免费额度走电信星辰 / 硅基流动两条渠道，均 12/15 止",
    },
    "电信星辰 MaaS 领 10 亿 Token": {
        "截止日": "2026-12-15",
        "截止说明": "12/15 今天 23:59 截止（聚合层卡面核实日 12/15、卡面「今天截止」· 到 12月15日）；硅基流动第二渠道同一日期",
        "门槛": "聚合层口径，未回一手核；卡面逐字「部分模型 · 要实名 · 仅主账号 · 每账号限一次 · 电脑端核销」；权重是 Apache-2.0，额度是另一件事",
    },
    "微信小程序云开发送 10 亿 Token": {
        "截止说明": "活动到 12/31；卡片核实日 12/15：hy4-preview 12/7 零点「转 hy4」、hy3 12/30 零点「转 hy4-flash」—— 是换模型，不是关活动",
    },
    "Qoder 国际版 / 国内版 MiniMax M4 每日限免": {
        "截止说明": "12/12 24:00（北京）已结束，过 2 天 18 小时 7 分；两版活动页 863,297 / 618,751 字节（.com −4、.cn 同值）、未摘页（第 3 期）",
        "门槛": "每日额度 00:00 重置、不结转、过期不能补领；权重仍未开；活动页已降为季度复核",
    },
    "fal 上线阿里 HappyWan（登录送 2 段）": {
        "量": "免费 2 段 480p（launch week 起 12/7，仅 fal Agent 内）｜付费计划 12/14 前入：Starter 5 / Standard 15 / Pro 100 / Max 250 段 720p，用至 1/31｜第 8 次复核仍在、页 520,717 字节（+1,533）仍写将来时",
        "截止日期": "2026-12-14",
        "截止日": "2026-12-14",
        "截止说明": "12/14 领额度截止（官方逐字 by December 14）已过 1 天；launch week 止日官方未给；领到后 1/31 前用完",
        "状态": "over",
        "门槛": "必须登录；只有 480p；首 7 天 5 折是限时价、不是免费；额度不结转；文案没改 ≠ 领取口还开",
    },
    "智谱 AutoClaw 国内站 M11W4 每周福利（100M Tokens）": {
        "量": "100M Tokens ＝ 10,000 积分（第 3 周维持 100M）",
        "截止说明": "11/29 23:59 已收口（已过 16 天）；M11W7 整周 0 期、M11W8 首日 404；索引 72,494 字节四期同值",
        "门槛": "锁客户端、导不出 API；连续三周缺席（11/30–12/13）成立；M11W5 第 24 期仍 404",
    },
    "智谱 AutoClaw 小红书分享活动": {
        "量": "10M Tokens（1,000 积分）· 每人限一次、笔记须保持公开；M11W7 整周 0 期、M11W8 首日 404、索引 72,494 字节四期同值",
        "截止说明": "无截止日（2026-11-30 起；每天 10:00 审核，积分到账起 7 天有效）；连续三周缺席（11/30–12/13）成立",
    },
    "Cognition Devin SWE-2.1 限免": {
        "截止说明": "付费档无截止日（官方逐字 free with no end date）；试用档北京 12/9 15:59 转收费；页 742,768 字节（+143）、through December 8 仍 2 处；pricing 404 第 5 期",
    },
}

hit = set()
for r in rows:
    if r["名称"] in UPD:
        hit.add(r["名称"])
        for k, v in UPD[r["名称"]].items():
            if k == "截止日期":
                continue
            r[k] = v
assert hit == set(UPD), (set(UPD) - hit)

NEW = {
    "分组": "oss",
    "名称": "DeepSeek V4.1-Flash-1214 开放权重",
    "量": "MIT · 763.2B 总参（safetensors 实算）· 1M 上下文 · 85 个文件 / 48 分片 · 约 510 GB｜HF 新仓 0 下载 / 2,214 赞（12/14 建仓）",
    "截止日": "",
    "截止说明": "无截止日（MIT 开放权重；权重 12/14 上 HF，API 同日起由该版本服务）",
    "状态": "live",
    "门槛": "OpenRouter 同日上架 deepseek/deepseek-v4.1-flash-1214（$0.08 / $0.10）；官方价目表价不变；510 GB 能下不等于个人能跑",
}
ex = [r for r in rows if r["名称"] == NEW["名称"]]
if ex:
    ex[0].update(NEW)
else:
    rows.append(NEW)

with io.open(QP, "w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=fields, quoting=csv.QUOTE_MINIMAL, lineterminator="\n")
    w.writeheader()
    for r in rows:
        w.writerow({k: r.get(k, "") for k in fields})
print("quick_items =", len(rows), "行")

HEAD = "DeepSeek 发布 V4.1-Flash-1214：MIT 开源 763B 权重、API 价不变，OpenRouter 同日 $0.08/$0.10 上架"
assert len(HEAD) <= 80, len(HEAD)
assert "|" not in HEAD
raw = io.open(HP, encoding="utf-8").read()
assert '"100"' not in raw
idx = raw.rindex('\n}')
add = ',\n "100": "' + HEAD + '"'
raw = raw[:idx] + add + raw[idx:]
io.open(HP, "w", encoding="utf-8", newline="\n").write(raw)
import json
d = json.loads(io.open(HP, encoding="utf-8").read())
assert d["100"] == HEAD and len([k for k in d if k.isdigit()]) == 100
print("headline len =", len(HEAD))
