# -*- coding: utf-8 -*-
"""083 期：把超长状态列压到 200 字以内（lint_table R1）+ 去掉同一行的两个旧期号（R3）。

纪律（049/079/080/082 沿用）：
  ① 只改状态列，活动名一个字不动；② 色标 emoji 保留在行首 ** 之外；
  ③ 语义关键词（已撤下 / 今日截止 / 不联动）优先保留；④ 指针不动。
"""
import io
import re

WS = "C:/Users/lavie/WorkBuddy/automation-2026-09-14-00-49-15/"
MD = WS + "AI免费内容与权益速递-第083期-2026-11-29.md"
PTR = " [附录 083](details.html) |"

md = io.open(MD, encoding="utf-8").read().replace("\r\n", "\n")


def seg(t, s, e=None):
    i = t.index(s)
    j = t.index(e) if e else len(t)
    return t[i:j]


def rows(t):
    return [l for l in t.split("\n") if l.startswith("|") and not l.startswith("| 活动 |") and not l.startswith("| --- |")]


def cells(r):
    return [c.strip() for c in r.strip().strip("|").split("|")]


body_start = "### 4.1 限时动作"
body_end = "### ④ 本期第四章脚注"
rids = rows(seg(md, body_start, body_end))
assert len(rids) == 119, len(rids)
old_all = "\n".join(rids)

NEW = {
    "腾讯混元 `Hy4 flash` · `WorkBuddy` 限时免费":
        "🟠 **今日（`11/29`）为截止日。 限免只限 `WorkBuddy` 内的 `Hy4 flash`**；`TokenHub` 侧是**限时 `5` 折**。 "
        "三仓 `14,790` / `3,298` / `1,587`（**`+2,340`**）。 **到期后能用的是权重，不是本行额度**；`OpenCode` 里的 `hy4-flash-free` 是另一渠道。",
    "百度 `ERNIE 5.5 Flash Preview` 发布":
        "⚪ **已兑现（`11/23 17:00`，已过 `4` 天）。 三仓 `4,711` / `1,112` / `1,147`（`+2,102` / `+320` / `+322`）、`likes` 合计 `493`**。 "
        "`?author=baidu` 仍 `42` 仓。 **`likes : downloads` 已从 `2.68 : 1` 翻到 `0.071 : 1`**（避坑 `345`）。",
    "Runway 平台 `Kling 4.0`":
        "🔴 **本期已撤下（`Kling` 与 `25% off` 均 `0` 命中），早于文案截止日 `1` 天**。 页 `671,744` 字节（`−37.2%`），企业版横幅仍在（`2` 处）—— **同页一条撤、一条留**。 "
        "原本只在 `Standard` / `Pro` 下；**折扣不是免费**。",
    "`Google Antigravity` 免费档三个第三方模型":
        "🟠 **距截止 `1` 天。 `pricing` 页 `188,088` 字节（连续 `5` 期同字节），脚注 `Will be removed on November 30, 2026.` `13` 处**。 "
        "免费档 `5` 个模型里 `4` 个挂脚注（含 `Gemini 3.8 Flash`），**明天起只剩 `Gemini 4 Hydrogen` `1` 个**。 ⚠️ 行名沿用旧称「三个」，实际 `4` 个。",
    "OpenRouter 免费档（**官方 API 目录口径":
        "🟢 **全量 `475 → 475`（进 `1` / 出 `1`）、免费三项 `10 / 13 / 12` 不动**。 进 `glm-5.2:batch`（一夜回架）、出 `kimi-k2` 本体；"
        "`:batch` `96`、贵价 `6` 条（两条是零售降价推上去的）。 `10` 条逐条验过「端点非空 + 双零价」。",
    "`OpenCode` 免费模型清单":
        "🟡 **`110,635` 字节（连续第 `2` 期同字节）、免费段 `11` 个唯一 `id`，与上期集合差集为空**。 "
        "**「静态」只说明这一页没动，不说明上游没动** —— `Hy4 flash` 在 `WorkBuddy` 的限免今天到期，**两个渠道不联动**。",
    "`AIHOT` 的「Token 羊毛」免费额度聚合页":
        "🟡 **第 `21` 期：`¥818`（`+34`）、卡册 `70` 张（`+3`）—— 五期第一次「钱和卡同向涨」**。 "
        "**金额被单张高面值卡支配**（`50x` 一张 `¥665` ＝ 总面值 `81%`），**两个数不能互校**。",
    "OpenAI `GPT-6.2 Astra` / `GPT-6.2 Sol` 发布":
        "🟡 **名单 `Plus` / `Pro` / `Enterprise` / `Edu`，`Free` 不在其中。 `OpenRouter` 仍 `8` 条、无 `:free`（第 `12` 天）**；"
        "`chatgpt.com/pricing` 第 `13` 期读不到正文。 **`11/26` 计费修复后额度消耗加快（`40%` / `25%`），补偿一次 `banked reset`。**",
    "`Google Antigravity` 个人免费档":
        "🟢 **逐字 `$0/month`（`188,088` 字节，连续 `5` 期同字节）。 免费档 `5` 个模型、`4` 个挂 `11/30` 脚注（`13` 处）** —— 明天起剩 `1` 个。 "
        "`Baseline agent quota` **仍无数字（第 `14` 期）**。",
    "`inclusionAI` `Ling 3.2 Flash` 退出":
        "🟠 **退出免费区第 `2` 期：价目未再变（`$0.30` / `$0.90`，缓存读 `$0.06`）**。 `created` 仍 `2026-11-13 17:45Z` —— **不是新模型，是免费变体被收回**；"
        "**它是上期免费池 `11 → 10` 的唯一原因，本期无新增退出。**",
}

hits = {k: 0 for k in NEW}
for i, r in enumerate(rids):
    c = cells(r)
    if len(c) != 3:
        continue
    for prefix, st in NEW.items():
        if c[0].startswith(prefix) or prefix in c[0]:
            nm = c[0]
            if prefix == "OpenRouter 免费档（**官方 API 目录口径":
                nm = "🟢 **OpenRouter 免费档（**官方 API 目录口径 · `475/13/10`**）**"
            if prefix == "`inclusionAI` `Ling 3.2 Flash` 退出":
                nm = ("🟠 **`inclusionAI` `Ling 3.2 Flash` 退出 `OpenRouter` 免费区（**`:free` 摘除第 `2` 期 · "
                      "价 `$0.30 / $0.90` 未变 · 权重仓 `Ling-3.2-air` `MIT`**）**")
            rids[i] = "|%s| %s | %s%s" % (nm, c[1], st, PTR)
            hits[prefix] += 1

for k, v in hits.items():
    assert v == 1, (k, v)

# R3：同一行两个旧期号 → 改「上期 / 第 N 期」
old42 = [r for r in rids if "美团 `LongCat-2.5`" in cells(r)[0]]
assert len(old42) == 1
c = cells(old42[0])
st = c[2].replace("（069 期补登）", "（已公开）").replace("按 082 期约定改口", "按上期约定改口")
assert "082 期" not in st and "069 期" not in st
rids[rids.index(old42[0])] = "|%s| %s | %s" % (c[0], c[1], st)

# 逐行替换（表格中间夹着 4.2 的表头，不能整块 replace）
lines = md.split("\n")
pool = list(rids)
done = 0
for i, l in enumerate(lines):
    if not l.startswith("|") or l.startswith("| 活动 |") or l.startswith("| --- |"):
        continue
    c = cells(l)
    if len(c) != 3:
        continue
    for k, cand in enumerate(pool):
        if cand is None:
            continue
        if cells(cand)[0] == c[0] and cells(cand)[1] == c[1]:
            if cand != l:
                lines[i] = cand
                done += 1
            pool[k] = None
            break
assert done >= 11, done
md2 = "\n".join(lines)
assert md2 != md
io.open(MD, "w", encoding="utf-8", newline="\n").write(md2)

back = io.open(MD, encoding="utf-8").read()
rb = rows(seg(back, body_start, body_end))
assert len(rb) == 119
print("trimmed; rows =", len(rb), "bytes =", len(back.encode("utf-8")))
