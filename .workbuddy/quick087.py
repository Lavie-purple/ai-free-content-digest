# -*- coding: utf-8 -*-
"""087 期：速查表（quick_items.csv）增量同步。

只改「087 期真的变了」的行，一条一条对原文：
  1. OpenRouter 免费档        465/10 → 468/12（出 4 进 7，免费池 10 → 12）
  2. flint-v1.0:free → v1.1:free（旧条本期出目录；别名 ~recursive/flint-latest:free 同步在架，262,144 ctx）
  3. 腾讯混元 Hy4 flash 限免   over → live，截止 `12/31`（AIHOT 卡核实日 12/3 逐字「到 12月31日」，避坑 380）
  4. Runware 4K                heygen 条目本期已摘（11/30 23:00Z 到期，过期 2 天 14 小时才摘，避坑 381）
  5. MiniMax H3-Image 五折     第二版第 14 → 15 天，页 310,966 → 313,103（+2,137）
  6. 亚马逊 Ergo 开放权重       41/1,060 → 10,312/1,838（四仓合计 15,438 / 2,015）
  7. 新增：Lumine2 开放权重（9.65B / Apache-2.0 / 12/2 建仓当天 1,208 下载 / 231 赞）
  8. 新增：particle-ai/particle-1:free（本期回归目录，1,048,576 ctx，零价）

087 期踩坑：字段里写了 `262,144` / `1,048,576` 这种带千分位逗号的数，**不套引号就会
把一行撑成 8–9 列**（csv 报列数异常）。所以本脚本按 7 元组渲染，含半角逗号或引号的
字段自动加引号并转义 —— 不手写逗号拼接。

用法：python .workbuddy/quick087.py
"""
import csv
import io
import os

WS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(WS, ".workbuddy", "data", "quick_items.csv")


def q(s):
    """按 QUOTE_MINIMAL 口径渲染一个字段。"""
    if any(c in s for c in (",", '"', "\r", "\n")):
        return '"' + s.replace('"', '""') + '"'
    return s


def line7(t):
    assert len(t) == 7, len(t)
    return ",".join(q(x) for x in t)


EDITS = [
    ("api,OpenRouter 免费档,465 个模型", (
        "api",
        "OpenRouter 免费档",
        "468 个模型（:free 12 条、零价计量 15、:batch 90）｜出 4 进 7；免费池 10 → 12"
        "（flint-v1.0:free 出，flint-v1.1:free 与别名 ~recursive/flint-latest:free 双进、particle-1:free 回归）",
        "",
        "无截止日（动态目录）；086→087 出 4 进 7，免费三项 10/13/10 → 12/15/12",
        "live",
        "只数 :free 与零价；12 条逐条验端点非空；:batch 90 条不动",
    )),

    ("api,OpenRouter recursive/flint-v1.0:free,", (
        "api",
        "OpenRouter recursive/flint-v1.1:free",
        "免费，262,144 上下文（旧 v1.0:free 本期出目录；别名 ~recursive/flint-latest:free 同步在架、同 ctx）",
        "",
        "未公布",
        "live",
        "注册",
    )),

    ("api,腾讯混元 Hy4 flash（WorkBuddy 内限免）", (
        "api",
        "腾讯混元 Hy4 flash（WorkBuddy 内限免）",
        "WorkBuddy 客户端内限免（原价 输入 0.5 元 / 输出 2 元 每百万 token）",
        "2026-12-31",
        "AIHOT 卡本期核实日 12/3、截止逐字「到 12月31日」（086 按旧读数写「11/29 已收口」，"
        "卡片不区分延期与新轮次）",
        "live",
        "限免只限 WorkBuddy 内；到期后能用的是权重，不是额度",
    )),

    ("api,Runware 4K 图像生成 5 折,", (
        "api",
        "Runware 4K 图像生成 5 折",
        "4K 档 50% OFF（促销数组 22 → 20）；heygen 条目本期已摘（11/30 23:00Z 到期、12/3 才摘，"
        "过期 2 天 14 小时）",
        "2026-11-17",
        '11/17（促销数组 `endsAt: ""2026-11-17""` 仍在册、卡片 `title` **2 → 0**、价目一个数没动；'
        "**本期已按期下架**）",
        "over",
        "`4K` 类促销只挂徽标、不动价目（官方帮助文案原话）；**判下架只能看徽标**。"
        "与 `MiniMax` 官方页（截止 11/18 00:00、未撤）**两个口径分岔**",
    )),

    ("api,MiniMax H3-Image 4K 五折（官方页）", (
        "api",
        "MiniMax H3-Image 4K 五折（官方页）",
        "第二版第 15 天仍在架：页 313,103（+2,137 字节），六个关键词与六档折后价一字未变；文案无任何日期",
        "",
        "无截止日（新版文案删掉日期：2026-11-18 / 截止 / 结束 各 0 命中）；旧版 11/18 00:00 已过期",
        "live",
        "最终交付图片宽 × 高 ≥ 1660 万像素（4096² = 1677.7 万，刚好过线）；与旧版是同一活动两个版本",
    )),

    ("oss,亚马逊 Ergo 开放权重（1.1T / 55B 激活）", (
        "oss",
        "亚马逊 Ergo 开放权重（1.1T / 55B 激活）",
        "1.1T 总参 / 55B 激活 / 1M 上下文 · MXFP4 626 GB 起 · 自有许可可商用"
        "（年营收超 $2000 万做 MaaS 须另签）｜10,312 下载 / 1,838 likes"
        "（四仓合计 15,438 / 2,015；仓 created 11/23，早官方发布 8 天）",
        "",
        "",
        "live",
        "开放权重；最小 626 GB，本地跑不起来",
    )),
]

NEW = [
    ("oss",
     "Lumine2 开放权重（实时键鼠 / 游戏 Agent）",
     "9.65B（Qwen3.5-9B 基座）· Apache-2.0 · 实时键鼠游戏 Agent · 配套数据集成套派生仓"
     "（EN / GGUF / MLX / W4A16）｜1,208 下载 / 231 赞（12/2 建仓当天）",
     "",
     "无结束日（权重已开放）",
     "live",
     "「实时」是训练目标、不是延迟承诺；LICENSE 是 Apache-2.0，可商用"),

    ("api",
     "OpenRouter particle-ai/particle-1:free",
     "零价档 · 1,048,576 上下文（本期回归目录；同门付费档 particle-1 为 $0.07 / $0.50 每百万）",
     "",
     "未公布",
     "live",
     "注册"),
]


def main():
    raw = io.open(P, encoding="utf-8-sig", newline="").read()
    L = raw.split("\r\n")
    if L and L[-1] == "":
        L = L[:-1]
    before = len(L)

    hit = 0
    for prefix, t in EDITS:
        idx = [i for i, l in enumerate(L) if l.startswith(prefix)]
        assert len(idx) == 1, "前缀命中 %d 行：%s" % (len(idx), prefix)
        new = line7(t)
        assert L[idx[0]] != new, "内容未变：%s" % prefix
        L[idx[0]] = new
        hit += 1

    L.extend(line7(t) for t in NEW)
    io.open(P, "w", encoding="utf-8-sig", newline="").write("\r\n".join(L) + "\r\n")

    # 复读校验：7 列、无空行
    rows = [r for r in csv.reader(io.StringIO(
        io.open(P, encoding="utf-8-sig", newline="").read())) if r and any(x.strip() for x in r)]
    bad = [(i, len(r)) for i, r in enumerate(rows, 1) if len(r) != 7]
    print("改动 %d 行 ｜新增 %d 行 ｜%d → %d 行（含表头）" % (hit, len(NEW), before, len(L)))
    print("列数异常：%s" % (bad if bad else "0 处"), "｜表头：", rows[0])
    assert not bad


if __name__ == "__main__":
    main()
