# -*- coding: utf-8 -*-
"""第 094 期：向《第四章表体明细附录.md》入册本期两处「定稿期压缩」。

本期 `lint_table --strict` 起手报 1 行超长（`OpenRouter 免费档` 222 字），另有一行
`Cognition Devin` 在初版里 291 字（同一版超限），两处压缩前的原文都真实落过盘。
纪律：只搬真实存在过的文本；不凭记忆补写；写入后回读断言。
"""
import io

APP = "第四章表体明细附录.md"
HEAD = "## 第 094 期（2026-12-09）"

txt = io.open(APP, encoding="utf-8").read()
assert HEAD not in txt, "094 期附录已存在，勿重复追加"

BODY = """
> **本期 `4.1` 只有 `1` 行结构改动（`Devin`），`4.2` 改 `13` 行、补 `1` 行。** 压缩对象 `2` 处：`4.1` 的 `Devin` 行（初版 `291` 字 → `250` 字）与 `4.2` 的 `OpenRouter` 行（初版 `261` 字 → `201` 字）。

**① `Cognition Devin` 的 `SWE-2.1` 限免（`291` → `250` 字）**

原文：

> ⚪ **试用档已收口（`12/8 23:59 PT` ＝ 北京 `12/9 15:59`）。 官方页本期改成两句：`free with no end date … on Pro, Max, and Teams plans` ＋ `On trial plans, it is free through December 8, 2026 (Pacific time)`；试用档 `12/9`–`2027/1/30` 按 `$0.50`/`$2.50`/`$0.05`，之后回列表价。 `Ultrafast` 与 `cloud` 会话不参与。 [附录 094](details.html)

压缩处：删「本期改成两句」这层叙述（第一章第 `2` 条已完整给两段原文），把 `12/9`–`2027/1/30` 的日期区间与「之后回列表价」合并为一句。**两个时点、三档价、两个「不参与」全保留。**

**② `OpenRouter` 免费档（`261` → `201` 字）**

原文：

> 🟢 **`475`（`+5`）：`max_price=0` `14`、`:free` `12`、`prompt=0` `15`；`:batch` `92`（`+2`）、`:tee` `9 → 13`（`+4`）**。 **`max_price=0` 是「一进一出」：`muse-ember-1.1:free` 进、`tinsel-alpha` 出**；`glm-5.3-flash` **`$0.042`/`$0.184`（第 `5` 次调价，输出 `+134.7%`）**。 [附录 094](details.html)

压缩处：删 `:batch` / `:tee` 的括号增量（六格读数与增量在第三章第 `1` 条成表）、把「是『一进一出』」压成「一进一出」、把 `glm-5.3-flash` 缩成 `glm`、删「输出 `+134.7%`」（第一章头条已给）。**六格数字与「一进一出」的两个人名全保留。**

> **本期没有其他「压缩前原文」** —— `4.2` 另 `12` 行在生成时即按 R1 口径写定，未经过「先写长、再压短」；`4.1` 其余 `70` 行只在 `092`/`093` 的原文上推进天数，**不重复入册**。
"""

txt = txt.rstrip("\n") + "\n\n" + HEAD + BODY
io.open(APP, "w", encoding="utf-8", newline="\n").write(txt)

back = io.open(APP, encoding="utf-8").read()
assert HEAD in back
assert back.count(HEAD) == 1
print("appendix OK | 附录总字节 %d | 094 段已入册" % len(back.encode("utf-8")))
