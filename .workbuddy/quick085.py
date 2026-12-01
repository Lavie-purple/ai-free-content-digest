# -*- coding: utf-8 -*-
"""085 期极速视图数据（quick_items.csv）：改 6 行读数 + 1 行状态 + 补入 1 行。

纪律（082）：**含千分位的单元格整格加双引号** —— 否则字段数 7 → 8/9/11，
守卫（字段数分布）会拦下。用 csv 模块写，不手拼字符串。
"""
import csv
import io

WS = "C:/Users/lavie/WorkBuddy/automation-2026-09-14-00-49-15/"
P = WS + ".workbuddy/data/quick_items.csv"

rows = list(csv.DictReader(io.open(P, encoding="utf-8-sig", newline="")))
print("输入行数 =", len(rows))
assert len(rows) == 110, len(rows)
assert list(rows[0].keys()) == ["分组", "名称", "量", "截止日", "截止说明", "状态", "门槛"]

UPD = {
    "Google Antigravity 个人免费档":
        ("量", "$0/month · Baseline agent quota refreshed weekly（无数字，第 16 期）· 免费档 1 个模型（Gemini 4 Hydrogen）· 182,016 字节（−6,072）"),
    "Google Antigravity 免费档 11/30 撤模型":
        ("量", "已执行：免费档 5 → 1（只剩 Gemini 4 Hydrogen）；Will be removed 13 处 → 0 处；Gemini 3.8 Flash 一并撤走"),
    "百度 ERNIE 5.5 Flash Preview 开放权重":
        ("量", "280B 总参 / 14B 激活 · 1M 上下文 · Apache-2.0 · 128 个分片｜5,959 / 1,297 / 1,347 下载（+1,248 / +185 / +200）/ 512 likes"),
    "prism-ml Ternary-Bonsai 2.5 27B（三分值 GGUF":
        ("量", "27B 基座（Qwen3.8-27B 派生）· 2-bit ternary · Apache-2.0 · 不 gated｜659,285 下载（+104,919）/ 1,037 likes（破千）"),
    "中国电信 Xing4.1-Preview 开放权重":
        ("量", "286.5B 全 BF16 · 285B 总参 / 17B 激活 · 1M 上下文 · Apache-2.0 · 59 个文件｜11,768 下载（+1,463）/ 1,105 likes（仓在 XingChen-AGI）"),
    "范式 Phai-M1 视频生成开放权重":
        ("量", "text-to-video · 34 文件 · 22B · LTX-2.x Community License（不是 Apache）｜1,788 下载 / 11 likes"),
}

hit = {k: 0 for k in UPD}
for r in rows:
    for k, (field, val) in UPD.items():
        if r["名称"].startswith(k):
            r[field] = val
            hit[k] += 1
print("命中 =", hit)
for k, v in hit.items():
    assert v == 1, (k, v)

# Antigravity 撤模型那行：状态 live → over
for r in rows:
    if r["名称"].startswith("Google Antigravity 免费档 11/30 撤模型"):
        r["状态"] = "over"

NEW = {
    "分组": "oss",
    "名称": "百度文心 Unlimited-SVG 开放权重",
    "量": "约 0.5B 激活 · 图片转可编辑 SVG · MIT · 单分片 · 19 文件｜0 下载 / 347 likes（12/1 17:25 发稿）",
    "截止日": "",
    "截止说明": "",
    "状态": "live",
    "门槛": "开放权重，本地可跑；总参未读出",
}
rows.append(NEW)
assert len(rows) == 111

with io.open(P, "w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["分组", "名称", "量", "截止日", "截止说明", "状态", "门槛"],
                       quoting=csv.QUOTE_MINIMAL, lineterminator="\r\n")
    w.writeheader()
    w.writerows(rows)

back = list(csv.DictReader(io.open(P, encoding="utf-8-sig", newline="")))
assert len(back) == 111, len(back)
bad = [r for r in back if len(r) != 7 or None in r]
assert not bad, bad
print("OK quick_items =", len(back), "条")
