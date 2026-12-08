# -*- coding: utf-8 -*-
"""第 093 期：向《第四章表体明细附录.md》入册本期唯一一处「定稿期压缩」。

本期 `lint_table --strict` 起手报 1 行超长（`Cognition Devin SWE-2.1` 状态列 255 字），
压到 200 字以内后 CLEAN。**压缩前的原文真实落过盘**（build093_md.py 的初版），
按 091 期立的「逐期入册」执行。纪律：只搬真实存在过的文本；不凭记忆补写；写入后回读断言。
"""
import io

APP = "第四章表体明细附录.md"
HEAD = "## 第 093 期（2026-12-08）"

txt = io.open(APP, encoding="utf-8").read()
assert HEAD not in txt, "093 期附录已存在，勿重复追加"

BODY = """
> **本期是 `20` 分钟窗口的增补轮**：`4.1` 只有 `3` 行新增、`68` 行沿用 `092` 逐字未改，`4.2` 未改。**所以本册只有一个压缩对象** —— `lint_table --strict` 起手报 `1` 行超长（阈值 `200` 字，只算状态列）。

**① `Cognition Devin` 的 `SWE-2.1` 限免（`255` → `176` 字）**

原文：

> 🟢 **生效中（最后一天）。 官方逐字只写 `through December 8, 2026 (Pacific time)` ＝ 北京 `12/9 15:59`；`12/9`（`PT`）起至 `2027/1/30` 按 `$0.50`/`$2.50`/`$0.05`（每百万输入 / 输出 / 缓存读）计价，之后回列表价 `$2.00`/`$10.00`/`$0.20`。 `SWE-2.1 Ultrafast` 与 `Devin cloud` 会话不参与；`SWE-2`（`11/30` 止）、`SWE-2 Flash`（`12/4 18:00 UTC` 止）已过期。

压缩处：删「每百万输入 / 输出 / 缓存读」的逐项括注（第一章第 `3` 条已给完整三档口径）、把「`SWE-2.1 Ultrafast`」压成「`Ultrafast`」、把两个已过期档的日期从状态列移出（第一章「第三件」与 `4.1` 上方声明都已写）。**两个时点（北京 `12/9 15:59` / `2027/1/30` 回列表价）、三档价、两个「不参与」全保留。**

> **本期没有其他「压缩前原文」** —— 另两条新增行（`Qoder` 双版 `M4`、`fal HappyWan`）生成时即按 R1 口径写定，未经过「先写长、再压短」；`4.1` 的 `68` 行与 `4.2` 的 `60` 行是 `092` 的逐字沿用，本期未改写，**不重复入册**。
"""

txt = txt.rstrip("\n") + "\n\n" + HEAD + BODY
io.open(APP, "w", encoding="utf-8", newline="\n").write(txt)

back = io.open(APP, encoding="utf-8").read()
assert HEAD in back
assert back.count(HEAD) == 1
print("appendix OK | 附录总字节 %d | 093 段已入册" % len(back.encode("utf-8")))
