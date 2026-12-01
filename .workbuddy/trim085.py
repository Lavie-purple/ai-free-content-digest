# -*- coding: utf-8 -*-
"""085 期表体瘦身（第二轮起）：把 9 行超 200 字的状态列压到「结论 + 一句边界」。

纪律（052 / 075 / 084）：
  ① 活动名列与截止列一字不改；② 数字全部保留；③ 指针统一 [附录 085]；
  ④ 只切句、不切半句；⑤ 改完回读落盘文件再断言；⑥ 一轮不达标就跑第二轮。
"""
import io
import re

WS = "C:/Users/lavie/WorkBuddy/automation-2026-09-14-00-49-15/"
MD = WS + "AI免费内容与权益速递-第085期-2026-12-01.md"
PTR = " [附录 085](details.html) |"

NEW = {
    "腾讯混元 `Hy4 flash` · `WorkBuddy` 限时免费":
        "⚪ **已收口（`11/29` 到期，已过 `2` 天）。 三仓 `15,579` / `3,428` / `1,626`（`+789` / `+130` / `+39`）、`likes` `846` / `31` / `25`。 到期后能用的是权重，不是本行额度**；`OpenCode` 的 `hy4-flash-free` 是另一渠道、另计期。",
    "百度 `ERNIE 5.5 Flash Preview` 发布":
        "⚪ **已兑现（`11/23 17:00` 上线三仓，已过 `6` 天）。 三仓 `5,959` / `1,297` / `1,347`（`+1,248` / `+185` / `+200`）、`likes` `512` / `33` / `29`。 `?author=baidu` 已 `43` 仓**，补进来的是 `Unlimited-SVG`，不是新 `ERNIE` 档。",
    "Runway 平台 `Kling 4.0`":
        "🔴 **已到期（`expiresAt 12/1 05:00Z` ＝ 北京 `12/1 13:00`，已过 `5` 小时）。 页 `1,307,367` 字节、`Kling` `18` 处、`25% off` `6` 处 —— 文案与 `expiresAt` 仍在页上，时点已过**；**不写「已撤下」**（避坑 `369`）。 只在 `Standard` / `Pro`；折扣不是免费。",
    "`Google Antigravity` 免费档三个第三方模型":
        "🔴 **已执行（`11/30` 条款到期后第一次读数）。 免费档 `Models included` `5` → `1`（只剩 `Gemini 4 Hydrogen`）、`Will be removed` `13` → `0` 处、页 `182,016` 字节（`−6,072`）**。 `Gemini 3.8 Flash` 也一并撤走；整张价目表同时改名，**脚注归零不能单独当证据**（避坑 `368`）。",
    "百度文心 `Unlimited-SVG` 开放权重":
        "🟢 **生效中（`12/1 17:25` 媒体发稿，仓已可用）。 `19` 文件、`MIT`、单分片；`downloads 0` / `likes 347`** —— 点赞先到、下载未记（避坑 `345`）。 总参未读出，不写；「超越 `GPT-6.2` 视觉」是媒体修辞，不抄。",
    "OpenRouter 免费档（**官方 API 目录口径":
        "🟢 **全量 `472 → 472`（`0`）、`10 / 13 / 13`**。 `:free` 第 `3` 期停 `10`；`prompt = 0` 的 `13` 条本期全双零（`084` 是 `12` 条，未留明细不指认）。 `:batch` `94`；`glm-5.2` 输出 `$5.80`；`glm-5.3-flash` 未回弹。 **未留全量 `id` 快照，不做进出断言。**",
    "`Google Antigravity` 个人免费档":
        "🟢 **逐字 `$0/month`（`182,016` 字节，`−6,072`）。 免费档 `1` 个模型、`Will be removed` `0` 处** —— `11/30` 条款已执行；三档改名，`Pro` 档含 `Claude Sonnet 5.5` / `Opus 5.5`。 `Baseline agent quota` 仍无数字（第 `16` 期）。",
    "范式（`Phai`）`Phai-A1-35B-1M`":
        "🟢 **（073 期补入）`35.1B` 全 `BF16`、`apache-2.0`、`29` 文件、`822` 下载 / `66` 赞**。 同门 `Phai-M1` `1,788` / `11`，`LICENSE` 原文是 **`LTX-2.x Community License`**（基座 `LTX-2.5`）—— 同门两个许可，不能互套。 `BF16` `70.2 GB` vs `24 GB` 显存（避坑 `316`）。",
    "`inclusionAI` `Ling` 家族":
        "🟠 **（本期改名，原「家族退出」口径过大）`:free` 摘除后 `5` 条仍在目录**：`ling-3.2-air` `$0.50/$1.00`、`ling-3.2-flash` `$0.30/$0.90`、`ling-3.1-flash`、`ling-3.0-flash`、`lingsante-3.1-air-vl`。 **只有 `ling-3.0-tiny` 撤出且未回归**；许可 `MIT` 未变。",
}

md = io.open(MD, encoding="utf-8").read()
lines = md.split("\n")
hit = 0
for k, l in enumerate(lines):
    if not l.startswith("|"):
        continue
    c = [x.strip() for x in l.strip().strip("|").split("|")]
    if len(c) != 3:
        continue
    for pref, st in NEW.items():
        if pref in c[0]:
            assert "|" not in st, pref
            lines[k] = "|%s| %s | %s%s" % (c[0], c[1], st, PTR)
            hit += 1
            break
print("替换行数 =", hit)
assert hit == len(NEW), hit
md = "\n".join(lines)
io.open(MD, "w", encoding="utf-8", newline="\n").write(md)

back = io.open(MD, encoding="utf-8").read()
assert back.count("附录 085") >= 80
print("OK bytes =", len(back.encode("utf-8")))
