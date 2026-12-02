# -*- coding: utf-8 -*-
"""086 期表体瘦身：把 6 行超 200 字的状态列压到「结论 + 一句边界」。

纪律（052 / 075 / 084）：
  ① 活动名列与截止列一字不改；② 数字全部保留；③ 指针统一 [附录 086]；
  ④ 只切句、不切半句；⑤ 改完回读落盘文件再断言；⑥ 一轮不达标就跑第二轮。

阈值口径（049 起）：`lint_table.py` 的 R1 只算**状态列**、且剔除 markdown 链接、
再剔除空白 —— 所以这里用「含空白的原始长度 ≤ 202」留余量即可。
"""
import io

WS = "C:/Users/lavie/WorkBuddy/automation-2026-09-14-00-49-15/"
MD = WS + "AI免费内容与权益速递-第086期-2026-12-02.md"
PTR = " [附录 086](details.html) |"

NEW = {
    "inclusionAI` `Ling` 家族":
        "🟠 **（口径更正）本期 `5` 条在目录（上期实为 `6` 条，漏记 `ling-3.0-flash-vl`）：`ling-3.2-air`、`ling-3.1-flash`、`ling-3.0-flash`、`ling-3.0-flash-vl`、`lingsante-3.1-air-vl`；掉 `ling-3.2-flash`，`ling-3.0-tiny` 未回归**。",
    "腾讯混元 `Hy4 flash` · `WorkBuddy`":
        "⚪ **已收口（`11/29` 到期，已过 `3` 天）。 三仓 `16,623` / `3,544` / `1,670`（`+1,044` / `+116` / `+44`）、`likes` `851` / `31` / `25`。 限免只限 `WorkBuddy` 内；`TokenHub` 是限时 `5` 折、两渠道不联动；到期后能用的是权重**。",
    "OpenRouter 免费档（**官方 API 目录口径":
        "🟢 **全量 `472 → 465`（`−7`）：出 `10` 进 `3`；`10 / 13 / 13` 不变、`:batch` `94 → 90`。 免费池 `10` 是「出 `1` 进 `1`」（`particle-1:free` 出、`toolcall:free` 进）；`glm-5.3-flash` 零售 `$0.0356 → $0.15`、`:batch` 比值 `0.153×`**。",
    "Runway 平台 `Kling 4.0`":
        "🔴 **已到期（`expiresAt 12/1 05:00Z`＝北京 `12/1 13:00`，已过 `1` 天 `5` 小时）。 页 `1,304,607` 字节、`Kling` `18` 处、`25% off` `6` 处、`expiresAt` `3 → 2` —— 同页 `Black Friday` 到点即摘、这条仍留**（避坑 `374`）。 只在 `Standard` / `Pro`。",
    "百度 `ERNIE 5.5 Flash Preview`":
        "⚪ **已兑现（`11/23 17:00` 上线三仓，已过 `7` 天）。 三仓 `7,295` / `1,516` / `1,636`（`+1,336` / `+219` / `+289`）、`likes` `546` / `33` / `29`。 `?author=baidu` 仍 `43` 仓**；`likes : downloads` 回 `0.075 : 1`（避坑 `345`）。",
    "`Google Antigravity` 免费档三个第三方模型":
        "🔴 **已执行（第 `2` 期读数）。 免费档 `Models included` 仍是 `1` 个、`Will be removed` `0` 处、页 `182,066` 字节（`+50`）。 `Gemini 3.8 Flash` 未回来；`Baseline agent quota` 仍无数字（第 `17` 期）；三档改名保持**。",
}

for pref, st in NEW.items():
    assert "|" not in st, pref
    assert len(st) <= 202, (len(st), pref)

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
            lines[k] = "|%s| %s | %s%s" % (c[0], c[1], st, PTR)
            hit += 1
            break
print("替换行数 =", hit)
assert hit == len(NEW), hit
md = "\n".join(lines)
io.open(MD, "w", encoding="utf-8", newline="\n").write(md)

back = io.open(MD, encoding="utf-8").read()
assert back.count("附录 086") >= 90
print("OK bytes =", len(back.encode("utf-8")))
