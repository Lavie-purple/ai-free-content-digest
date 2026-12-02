# -*- coding: utf-8 -*-
"""086 期极速视图数据（quick_items.csv）：改 17 行读数 + 补入 7 行（111 → 118）。

纪律（082）：**含千分位的单元格整格加双引号** —— 否则字段数 7 → 8/9/11，
守卫（字段数分布）会拦下。用 csv 模块写，不手拼字符串。
"""
import csv
import io

WS = "C:/Users/lavie/WorkBuddy/automation-2026-09-14-00-49-15/"
P = WS + ".workbuddy/data/quick_items.csv"

rows = list(csv.DictReader(io.open(P, encoding="utf-8-sig", newline="")))
print("输入行数 =", len(rows))
assert len(rows) == 111, len(rows)
assert list(rows[0].keys()) == ["分组", "名称", "量", "截止日", "截止说明", "状态", "门槛"]

UPD = {
    "OpenRouter 免费档":
        ("量", "465 个模型（免费 10 条、:batch 90）｜出 10 进 3；免费池 10 是「出 1 进 1」（particle-1:free 出、toolcall:free 进）"),
    "OpenCode 免费模型清单":
        ("量", "10 项（2026-12-02 实读，11 → 10：beam-free 掉出；页 109,584 字节，−836）"),
    "prism-ml Ternary-Bonsai 2.5 27B（三分值 GGUF":
        ("量", "27B 基座（Qwen3.8-27B 派生）· 2-bit ternary · Apache-2.0 · 不 gated｜793,413 下载（+134,128）/ 1,167 likes"),
    "中国电信 Xing4.1-Preview 开放权重":
        ("量", "286.5B 全 BF16 · 285B 总参 / 17B 激活 · 1M 上下文 · Apache-2.0 · 59 个文件｜主仓 13,803（+2,035）/ 1,145 likes；NVFP4 仓 8,520（+6,928）"),
    "百度 ERNIE 5.5 Flash Preview 开放权重":
        ("量", "280B 总参 / 14B 激活 · 1M 上下文 · Apache-2.0 · 128 个分片｜7,295 / 1,516 / 1,636 下载（+1,336 / +219 / +289）/ 546 likes"),
    "美团 LongCat-2.5（开源 1.6T MoE）":
        ("量", "MIT · 1.6T 总参 / 48B 激活 · 1M 上下文 · 文本+图+视频 · 231 个文件｜4,527 下载（+189）/ 289 likes"),
    "腾讯混元 Hy4 flash 开放权重":
        ("量", "220.25B 实测 · 激活 11.3B + 0.43B · 1M · Tencent Hy License｜三仓 16,623 / 3,544 / 1,670（+1,204）/ 851 likes"),
    "腾讯混元 Hy4（770B）开放权重":
        ("量", "770B 总参 / 激活 49B + 视觉 1.23B · 1M 上下文 · 78 层｜三仓 5,934 / 1,475 / 1,883（+665）/ 372 likes"),
    "范式 Phai-A1-35B-1M 开放权重":
        ("量", "35.1B 全 BF16 · 1M · Apache-2.0 · 29 文件 · 底座 Qwen3.6-35B-A3B｜857 下载 / 66 likes"),
    "范式 Phai-M1 视频生成开放权重":
        ("量", "text-to-video · 34 文件 · 22B · LTX-2.x Community License（不是 Apache）｜2,045 下载 / 12 likes"),
    "百度文心 Unlimited-SVG 开放权重":
        ("量", "约 0.5B 激活 · 图片转可编辑 SVG · MIT · 单分片 · 19 文件｜206 下载（+206）/ 1,077 likes（+730）"),
    "Thinking Machines Inkling 2 Mini 开放权重":
        ("量", "26.4B 总参 / 3.4B 激活（循环层跑 3 次）· 权重约 20GB｜264,829 下载（+23,094）/ 7,207 likes（+194）"),
    "Thinking Machines Inkling 2 Mini API（OpenRouter）":
        ("量", "6 个价点：$0.02625/$0.105（Darkbloom）到 $0.15/$0.60，5.71× 连续第 6 期未变；Darkbloom status 由 -2 回 0"),
    "Google Antigravity 个人免费档":
        ("量", "$0/month · Baseline agent quota refreshed weekly（无数字，第 17 期）· 免费档 1 个模型（Gemini 4 Hydrogen）· 182,066 字节（+50）"),
    "MiniMax H3-Image 4K 五折（官方页）":
        ("量", "第二版第 14 天仍在架：页 310,966（+12 字节），六个关键词与六档折后价一字未变；文案无任何日期"),
    "智谱 AutoClaw 小红书分享活动":
        ("量", "10M Tokens（1,000 积分）· 第 3 天；每人限一次、笔记须保持公开；同站 M11W5 第 11 期 404"),
    "Runware 4K 图像生成 5 折":
        ("量", "4K 档 50% OFF（数组 22 条不变）；heygen 条目第 6 期仍未摘"),
}

hit = {k: 0 for k in UPD}
for r in rows:
    for k, (field, val) in UPD.items():
        if r["名称"].startswith(k):
            r[field] = val
            hit[k] += 1
print("命中 =", {k: v for k, v in hit.items() if v != 1})
for k, v in hit.items():
    assert v == 1, (k, v)

NEW = [
    {"分组": "oss", "名称": "亚马逊 Ergo 开放权重（1.1T / 55B 激活）",
     "量": "1.1T 总参 / 55B 激活 / 1M 上下文 · MXFP4 626 GB 起 · 自有许可可商用（年营收超 $2000 万做 MaaS 须另签）｜41 下载 / 1,060 likes（仓 created 11/23，早官方发布 8 天）",
     "截止日": "", "截止说明": "", "状态": "live", "门槛": "开放权重；最小 626 GB，本地跑不起来"},
    {"分组": "oss", "名称": "Google DeepMind CellGemma（单细胞扰动预测）",
     "量": "Gemma 4 E4B · Apache-2.0 · 5.64 亿细胞状态训练 · 单卡可跑｜36 下载 / 135 likes（仓 created 9/27，早 68 天）",
     "截止日": "", "截止说明": "", "状态": "live", "门槛": "开放权重；详情接口连续 3 次 429，读数取列表接口与模型卡"},
    {"分组": "oss", "名称": "Ai2 DR Tulu 2（4B 深度研究智能体）",
     "量": "Qwen3.5-4B 基座 · Apache-2.0 · 卡上挂 web / science / finance 三个数据集｜0 下载 / 15 likes（created 11/30，不到 48 小时）",
     "截止日": "", "截止说明": "", "状态": "live", "门槛": "开放权重；DR-Anything 代码仓未核到，不写「框架已开源」"},
    {"分组": "oss", "名称": "DeepSeek DeepInfer（昇腾生产级推理代码）",
     "量": "27,310 星 · Apache-2.0 · 给的是线上跑数的实测（GitHub API 7,066 字节）｜created 10/16、pushed 12/2",
     "截止日": "", "截止说明": "", "状态": "live", "门槛": "代码开源；面向昇腾平台，不是通用推理框架"},
    {"分组": "api", "名称": "Debian 推理门户（Scaleway + Inferact）",
     "量": "只给 DD / DM 的免费推理额度 · 月度配额 · 12/1 重启（Kimi-K3.1 / MiniMax-M3.1-Flash / DeepSeek-v4.1-flash-1017）",
     "截止日": "", "截止说明": "", "状态": "live", "门槛": "需 Salsa 登录 + DD/DM 身份；月度额度用完即停"},
    {"分组": "token", "名称": "电信星辰 MaaS 领 10 亿 Token",
     "量": "10 亿 Token（Xing4.1-Preview）· 每账号限领一次 · 电脑端核销",
     "截止日": "2026-12-15", "截止说明": "12/15 截止（聚合层逐字「到 12月15日」· 核实日 11/28）",
     "状态": "live", "门槛": "聚合层口径，未回一手核；权重是 Apache-2.0，额度是另一件事"},
    {"分组": "token", "名称": "微信小程序云开发送 10 亿 Token",
     "量": "10 亿 Token + 10 万张生图（生文 hy4-flash / hy4，限云开发内、需实名）",
     "截止日": "2026-12-31", "截止说明": "活动到 12/31；hy4-preview 12/7 00:00 下线，换模型要在那之前（核实日 11/30）",
     "状态": "live", "门槛": "聚合层口径，未回一手核；两个日期不是一回事"},
]
rows.extend(NEW)
assert len(rows) == 118

with io.open(P, "w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["分组", "名称", "量", "截止日", "截止说明", "状态", "门槛"],
                       quoting=csv.QUOTE_MINIMAL, lineterminator="\r\n")
    w.writeheader()
    w.writerows(rows)

back = list(csv.DictReader(io.open(P, encoding="utf-8-sig", newline="")))
assert len(back) == 118, len(back)
bad = [r for r in back if len(r) != 7 or None in r]
assert not bad, bad
from collections import Counter
print("分组 =", dict(Counter(r["分组"] for r in back)))
print("状态 =", dict(Counter(r["状态"] for r in back)))
print("OK quick_items =", len(back), "条")
