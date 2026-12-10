# -*- coding: utf-8 -*-
"""第 095 期：向《第四章表体明细附录.md》入册本期两处「定稿期压缩」。

本期 `lint_table --strict` 起手 0 处超限；是我自己修订 `4.1` 两行 `Antigravity`
读数（把 `094` 留下的 `182,873` / 旧 `md5` 换成当期实测 `188,384`）后，才各超到
`208` / `204` 字，随后压回 `196` / `168` 字。**两处压缩前原文都真实落过盘**（先由
`build095_md.py` 写入、再被 `build_site.sh` 编译进 `details.html`）。
纪律：只搬真实存在过的文本；不凭记忆补写；写入后回读断言。
"""
import io

APP = "第四章表体明细附录.md"
HEAD = "## 第 095 期（2026-12-10）"

txt = io.open(APP, encoding="utf-8").read()
assert HEAD not in txt, "095 期附录已存在，勿重复追加"

BODY = """
> **本期 `lint_table --strict` 起手 `0` 处超限**；两处超限是我把 `4.1` 两行 `Antigravity` 的旧读数（`182,873` / `md5`）换成当期实测（`188,384` / `225,733`）后撑出来的，**属修订期的压缩，不是初版压缩**。`4.2` 的 `13` 行改写与 `1` 行补入**在生成时即按 R1 口径写定**，未经「先写长、再压短」，故不入册。

**① `Google Antigravity` 免费档三个第三方模型 `11/30` 移除（`208` → `196` 字）**

原文（状态列）：

> ⚪ **已执行（第 `8` 期读数）。 `/pricing` 本期 `200`（`188,384` 字节，`094` 是 `188,276`、仍无 `</html>` 收尾），个人档逐字 `Models included: Gemini 4 Hydrogen`、`$0/month` `1` 处；`Will be removed` `0` 处** —— **三个第三方模型已不在页面**；**首页同为 `200`（`225,733` 字节，与 `094` 逐字同值）**。

压缩处：删「`094` 是 `188,276`」这一横向对照（上期值在第三章第 `5` 条已成表）。**当期 `188,384`、无 `</html>`、`Models included`、`$0/month` `1` 处、`Will be removed` `0` 处、首页 `225,733` 六件全保留。**

**② `Google Antigravity` 科研 / 安全 `6` 个月免费档（`204` → `168` 字）**

原文（状态列）：

> 🟡 **以申请通过为准（官方逐字 `free of charge for 6 months`，未给统一截止日）。 首页（`225,733`）与 `/pricing`（`188,384`）本期均 `200`、免费档仍 `1` 个模型，个人档 `$0/month` 与 `Models included: Gemini 4 Hydrogen` 均在；**周配额只写 `Baseline agent quota refreshed weekly`、无数字**。

压缩处：把「个人档 `$0/month` 与 `Models included: Gemini 4 Hydrogen` 均在」并入前一分句、去掉 `**` 强调符。**两个页字节、`1` 个模型、`$0/month`、`Models included`、`Baseline agent quota` 全部保留。**

> **本期没有其他「压缩前原文」** —— `4.1` 另有 `26` 行状态列天数本期对齐（`094` 起停在 `093` 基准、与截止列差 `2` 天），**只是数字变动、文字长度未变，不属压缩**；其余 `43` 行只在 `094` 的原文上推进读数。
"""

txt = txt.rstrip("\n") + "\n\n" + HEAD + BODY
io.open(APP, "w", encoding="utf-8", newline="\n").write(txt)

back = io.open(APP, encoding="utf-8").read()
assert HEAD in back
assert back.count(HEAD) == 1
print("appendix OK | 附录总字节 %d | 095 段已入册" % len(back.encode("utf-8")))
