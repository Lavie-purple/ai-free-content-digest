# -*- coding: utf-8 -*-
"""100 期 md 组装：克隆 099 第四章表体并定点推进，正文取 b100_text_a / b100_text_b。

用法：
  python build100.py            # 第 1 遍：写 md（CSV 统计留占位符 @@...@@）
  python extract_deadlines.py <md>   # 重建 deadlines.csv
  python build100.py --final    # 第 2 遍：读 CSV 填统计占位符，写最终 md
"""
import csv
import datetime
import io
import re
import sys

sys.path.insert(0, "C:/Users/lavie/WorkBuddy/automation-2026-09-14-00-49-15/.workbuddy")
import b100_text_a as TA
import b100_text_b as TB

WS = "C:/Users/lavie/WorkBuddy/automation-2026-09-14-00-49-15/"
OLD = WS + "AI免费内容与权益速递-第099期-2026-12-14.md"
NEW = WS + "AI免费内容与权益速递-第100期-2026-12-15.md"
CSV_PATH = WS + ".workbuddy/data/deadlines.csv"

KEEP = re.compile(r"[^0-9A-Za-z\u4e00-\u9fff]+")


def norm(s):
    return KEEP.sub("", s)


def norm_digits(s):
    return re.sub(r"\d+", "#", s)


def table_rows(text):
    return [l for l in text.split("\n")
            if l.startswith("|") and not l.startswith("| 活动 |") and not l.startswith("| --- |")]


def section(md, start, end):
    i = md.index(start)
    j = md.index(end, i)
    return md[i:j]


def build_ch4(md):
    ch4 = section(md, "## 四、限时活动与截止时间表", "### ④ 本期第四章脚注")
    ch4 = ch4.replace("正文之后 · 12/14 18:07 复核", "正文之后 · 12/15 12:45 复核")
    ch4 = ch4.replace("[附录 098](details.html)", "[附录 099](details.html)")

    # 4.2 表头 / 表尾先换成占位符（统计数字第 2 遍填）
    old_h = "### 4.2 常驻权益本期变更（无截止日 · 本期变化 `5` 条；`64` 行中 `59` 行沿用 `098` 作对照）"
    new_h = "### 4.2 常驻权益本期变更（无截止日 · 本期变化 `@@S42_CHG@@` 条；`65` 行中 `@@S42_REST@@` 行沿用 `099` 作对照）"
    assert old_h in ch4
    ch4 = ch4.replace(old_h, new_h)

    old_foot = ("> **其余 `142` 条常驻权益本期无变化，未逐条重印** —— 全量见《[常驻权益总账](常驻权益总账.md)》（`206` 条）。"
                "**`4.2` 收录 `64` 条在跟踪的常驻权益，其中本期实质改写 `5` 条、补入 `0` 条，其余 `59` 条沿用 `098` 读数（`24` 条只推进了数字与期数、`35` 条一字未动）**；"
                "这 `64` 条与总账是同源副本，**不重复计数**。⚠️ 这 `142` 条沿用上期读数、**本期未逐个重取** —— 不写成「已复核」。")
    new_foot = ("> **其余 `142` 条常驻权益本期无变化，未逐条重印** —— 全量见《[常驻权益总账](常驻权益总账.md)》（`207` 条）。"
                "**`4.2` 收录 `65` 条在跟踪的常驻权益，其中本期实质改写 `@@S42_SUB@@` 条、补入 `1` 条，其余 `@@S42_REST@@` 条沿用 `099` 读数（`@@S42_NUM@@` 条只推进了数字与期数、`@@S42_SAME@@` 条一字未动）**；"
                "这 `65` 条与总账是同源副本，**不重复计数**。⚠️ 这 `142` 条沿用上期读数、**本期未逐个重取** —— 不写成「已复核」。")
    assert old_foot in ch4
    ch4 = ch4.replace(old_foot, new_foot)

    # 4.1 导语
    old_note = re.search(r"> ⚠️ \*\*本期是 `26` 小时 `55` 分窗口\*\*[^\n]*\n", ch4)
    assert old_note
    new_note = ("> ⚠️ **本期是 `18` 小时 `38` 分**（窗口）：下表 **`71` 行按基准日 `12/15` 推进**，**带小时的短语保留上期小时位**（本轮不做小时级重算，见第九章已知限制）；"
                "**结构改动 `@@S41_SUB@@` 行**（`Qoder` 页字节、`fal` 已过与第 `8` 次复核、`Devin` 页字节、`Runway Kling` 完整抓取、`Runway` 企业版计数、`AutoClaw M11W7`、`Antigravity` 恢复 `200`、电信星辰「今天 `23:59`」、`Hy4 flash` 三仓读数、`ERNIE Preview` 三仓读数）；"
                "**另有 `@@S41_NUM@@` 行只推进天数 / 期数**，其余 `@@S41_SAME@@` 行的行名与事件不变。\n")
    ch4 = ch4[:old_note.start()] + new_note + ch4[old_note.end():]

    # ---------- 先做全局天数推进（带小时先占位） ----------
    store = {}

    def hold_over(m):
        k = "@@OVER%d@@" % len(store)
        store[k] = "已过 `%d` 天%s" % (int(m.group(1)) + 1, m.group(2))
        return k

    ch4 = re.sub(r"已过 `(\d+)` 天((?: `\d+` 小时(?: `\d+` 分)?)?)", hold_over, ch4)

    def hold_left(m):
        k = "@@LEFT%d@@" % len(store)
        n = max(int(m.group(1)) - 1, 0)
        store[k] = "距今 `%d` 天%s" % (n, m.group(2))
        return k

    ch4 = re.sub(r"距今 `(\d+)` 天((?: `\d+` 小时(?: `\d+` 分)?)?)", hold_left, ch4)

    def bump(m):
        return "已过 `%d` 天" % (int(m.group(1)) + 1)

    ch4 = re.sub(r"已过 `(\d+)` 天", bump, ch4)

    def drop(m):
        return "距今 `%d` 天" % max(int(m.group(1)) - 1, 0)

    ch4 = re.sub(r"距今 `(\d+)` 天", drop, ch4)
    for k, v in store.items():
        ch4 = ch4.replace(k, v)

    # ---------- 定点改写：4.1 ----------
    reps41 = [
        # Qoder
        ("两版活动页字节与 `098` 逐字节相同（`863,301` / `618,751`）、`12 月 12 日` 仍 `4` 处、**无「已结束」标记、未摘页**（第 `2` 期）",
         "两版活动页 `863,297` / `618,751` 字节（`.com` `−4`、`.cn` 同值，未摘页）、`12 月 12 日` 仍 `4` 处（第 `3` 期；已降季度复核）"),
        # fal
        ("**`12/14`（付费计划内额度领取截止，官方逐字 `Everyone on a fal plan by December 14`、未给时刻 · **今天**）**",
         "**`12/14`（付费计划内额度领取截止，官方逐字 `Everyone on a fal plan by December 14`、未给时刻 · 已过 `1` 天）**"),
        ("🟢 **今天最后一天（第 `8` 天）。 免费 `2` 段仍在页（第 `7` 次复核）；`launch week` 逐字从 `12/7` 起、官方未给止日；`Starter 5` / `Standard 15` / `Pro 100` / `Max 250` 段 `720p`，须 `12/14` 前在付费计划、`1/31` 前用完。 `5` 折不是免费，额度不结转。",
         "🟠 **已过 `1` 天，页面未改（第 `9` 天）。 免费 `2` 段仍在页（第 `8` 次复核）；`launch week` 逐字从 `12/7` 起、官方未给止日；`250` 段 `720p` 按 `by December 14` 文案已过、页 `520,717` 字节（`+1,533`）仍写将来时（可见文本 `December 14` `2` 处 / `250` `3` 处 / `January 31` `2` 处）** —— **文案没改 ≠ 领取口还开**（`422` 同族）。 `5` 折不是免费，额度不结转。"),
        # Devin
        ("官方页仍写 `through December 8, 2026`（未改过去时）、`free with no end date` 仍 `6` 处；页 `742,625` 字节（与 `098` 同值）。 `pricing` 页 `404` 第 `4` 期。",
         "官方页仍写 `through December 8, 2026`（未改过去时）、`free with no end date` 仍 `6` 处；页 `742,768` 字节（`+143`）、`through December 8` 仍 `2` 处。 `pricing` 页 `404` 第 `5` 期。"),
        # Hy4 flash counts in 4.1
        ("三仓 `29,012` / `4,966` / `3,774`（合计 `37,752`，`+892`）、`likes 670`（`+5`）—— **三仓齐涨（`+2,131` / `+286` / `+1,627`）**。",
         "三仓 `29,866` / `5,044` / `3,827`（合计 `38,737`，`+985`）、`likes 670`（`0`）—— **三仓齐涨（`+854` / `+78` / `+53`）**。"),
        # ERNIE preview counts in 4.1
        ("三仓 `23,925` / `2,637` / `4,337`（合计 `30,899`，`+2,164`）、`likes 507`（`+3`）。 `?author=baidu` 仍 `43` 仓**；**另：`OpenRouter` 的 `:free` 端点连续第 `2` 期缺席",
         "三仓 `25,896` / `2,703` / `4,598`（合计 `33,197`，`+2,298`）、`likes 500`（`−7`）。 `?author=baidu` 仍 `43` 仓**；**另：`OpenRouter` 的 `:free` 端点连续第 `3` 期缺席"),
        # Runway Kling
        ("页 `1,339,464` 字节（两次同值）、结尾 `</html>`、数组仍 `3` 条）。 两次抓取与 `098` 三次同值 —— **字节不是版本号**；`Kling` 过期第 `13` 天仍挂。",
         "页 `1,339,484` 字节（`+20`，完整抓取；另一次 `1,196,032` 为半截、已作废）、结尾 `</html>`、数组仍 `3` 条、`Kling` `18` 处 / `November` `8` 处）。 `Kling` 过期第 `14` 天仍挂。"),
        # Runway enterprise
        ("🟠 **生效中（距截止 `23` 天）。 完整体里 `up to 2 months` `2` 处、`Sign by 12/31` `2` 处；三个要件仍缺两个（`up to` 是上限、`terms` 页此前 `404`）**",
         "🟠 **生效中（距截止 `22` 天）。 完整体里 `up to 2 months` `4` 处、`Sign by 12/31` `4` 处（`099` 写 `2`/`2`，纠错第 `5` 条）；三个要件仍缺两个（`up to` 是上限、`terms` 页此前 `404`）**"),
        # AutoClaw M11W4
        ("`M11W5` 第 `19` 期仍 `404`；列表 `72,494` 字节与上期逐字相同、`M11W5` / `M11W6` 命中各 `0`** —— **上周 `11/30`–`12/6` 整周 `0` 期已确认；本周 `12/7`–`12/13` 已过 `10` 天，「连续第二周」要等 `12/13 23:59` 之后才写**。",
         "`M11W7` 整周 `0` 期、`M11W8` 首日 `404`；列表 `72,494` 字节四期同值、仍只到 `M11W4`** —— **「连续三周缺席（`11/30`–`12/13`）」成立**（`11/30`–`12/6`、`12/7`–`12/13` 两个整周 + `M11W5`）。 `M11W5` `404` 第 `24` 期。"),
        # Antigravity row 61
        ("本期为执行后第 `9` 期读数", "本期为执行后第 `10` 期读数"),
        ("⚪ **已执行（第 `9` 期读数）。 `/pricing` 本期两次 `000`（断链），读数沿用 `098`（`189,387` 字节），个人档逐字 `Models included: Gemini 4 Hydrogen`、`$0/month` `1` 处；`Will be removed` `0` 处** —— **三个第三方模型已不在页面**；**首页 `225,204` 字节（`−1,532`），首页字节不替代定价页**。",
         "⚪ **已执行（第 `10` 期读数）。 `/pricing` 恢复 `200`（`188,052` 字节）：个人档 `data-tier=\"freeAndPlus\"`、`$0/month`、`Models included` 只 `1` 个 `Gemini 4 Hydrogen`、`Baseline agent quota refreshed weekly`；`Will be removed` `0` 处** —— **三个第三方模型已不在页面**；**`ag_home` 仍 `000`，首页字节不替代定价页**。"),
        # 微信小程序核实日
        ("核实日已更新为 `12/7`", "核实日已更新为 `12/15`"),
        # 电信星辰
        ("**`12/15`（聚合层逐字「到 `12月15日`」· 明天到期）**",
         "**`12/15`（聚合层逐字「到 `12月15日`」· 今天 `23:59` 到期）**"),
        ("🟢 **生效中（`AIHOT` 卡核实日 `12/2`）。 卡上逐字「部分模型 · 仅主账号 · 每账号限领一次 · 电脑端核销 · 到 `12月15日`」，还剩 `7` 天** —— 「每账号限一次」+「电脑端核销」仍会卡人。 **另：`Xing4.1-Preview` 本期在电信生态大会「正式发布」；权重 `11/25` 就已开放（`apache-2.0`、`59` 文件），**发布日与开源日差 `12` 天**（第一章第 `2` 条）。",
         "🟢 **今天截止（`AIHOT` 卡面「今天截止」、核实日 `12/15`）。 卡上逐字「部分模型 · 要实名 · 仅主账号 · 每账号限领一次 · 电脑端核销 · 到 `12月15日`」** —— 今天 `12/15` 23:59 前；「每账号限一次」+「电脑端核销」仍会卡人。 `Xing4.1-Preview` 权重 `11/25` 已开放（`apache-2.0`、`59` 文件）、`19,804` 下载（`+103`）/ `1,297` 赞（`−2`）（第一章第 `3` 条）。"),
        # 期数 / 天数定点（generic 碰不到的）
        ("Q04 连续第 `69` 期未决 · 高危窗口第 `60` 天", "Q04 连续第 `70` 期未决 · 高危窗口第 `61` 天"),
        ("生效中（第 `34` 天）", "生效中（第 `35` 天）"),
        ("第二版第 `26` 天仍在架", "第二版第 `27` 天仍在架"),
    ]
    for a, b in reps41:
        if a not in ch4:
            raise SystemExit("4.1 替换未命中: " + a[:60])
        ch4 = ch4.replace(a, b)

    # ---------- 定点改写：4.2 ----------
    reps42 = [
        ("🟡 **第 `3` 天。** 官方可用性段仍只列五档、整页 `Free` `0` 命中",
         "🟡 **第 `4` 天。** 官方页 `586,656` 字节（`+5,156`）、整页 `Free` `0` 命中、可用性段仍只列五档"),
        ("🟢 **`M11W6` 整周 `0` 期、`M11W7` 首日 `404`**；索引页 `72,494` 字节**三期同值**、列表仍只有 `M11W1`–`M11W4`。 **「连续第二周缺席（`11/30`–`12/13）」成立**；`M11W5` `404` 第 `23` 期。",
         "🟢 **`M11W7` 整周 `0` 期、`M11W8` 首日 `404`**；索引页 `72,494` 字节**四期同值**、列表仍只有 `M11W1`–`M11W4`。 **「连续三周缺席（`11/30`–`12/13`）」成立**；`M11W5` `404` 第 `24` 期。"),
        ("🟢 **`468`（`+2`）：进 `2` / 出 `0` / 留 `466`；`max_price=0` `15`、`:free` `13`、`prompt=0` `16`、`:batch 88`、`:tee 13`**。 新增 `z-ai/glm-5.3:free` 与 `~z-ai/glm-latest:free`（`1M`、`$0/$0`）—— **首次「只进不出」**；同夜 `17` 条调价（`10` 涨 `6` 跌）。",
         "🟢 **`469`（`+1`）：进 `1`（`deepseek/deepseek-v4.1-flash-1214`）/ 出 `0` / 留 `468`；`max_price=0` `15`、`:free` `13`、`prompt=0` `16`、`:batch 88`、`:tee 13` 五格全平（上期刚 `+2`）**。 同夜 `20` 条价目变动（`13` 条改 token 价 + `2` 条 `lyria` 按次 + `5` 条 `web_search`）；`?prompt_price=0` 返回全量、参数无效。"),
        ("🟡 **`115,912` 字节（同值）、免费段 `11` 个唯一 `id`（不变）**。 `muse-ember-1.1-free` / `deepseek-v4.1-flash-free` / `flint-v1.1-free` 仍在；**字节减少未带来条目变化**（避坑 `424`）。",
         "🟡 **`115,912` 字节（同值）、免费段 `11` 个唯一 `id`（不变）**。 `muse-ember-1.1-free` / `deepseek-v4.1-flash-free` / `flint-v1.1-free` 仍在；**官方 `deepseek-flash` 已切 `1214`，平台 `id` 仍叫旧名**（平台档位不跟厂商改名）。"),
        ("🟢 **`060` 期首次登记。 本期主仓 `6,376`（**`−153`**）、`BF16` `3,369`（`+63`）、`likes` `321` + `51`（`372`，`+51`）**。 **解冻期两仓同跌 —— `30` 天窗口把更早的下载滑出去了**（`382` 的口径）；**基座权重面向训练者，不是「拿来就跑」的档**（避坑 `363`）。",
         "🟢 **`060` 期首次登记。 本期主仓 `6,313`（**`−63`**）、`BF16` `3,451`（`+82`）、`likes` `319` + `51`（`370`，`−2`）**。 **主仓连续第 2 期回算下调、`BF16` 反向小涨**；**基座权重面向训练者，不是「拿来就跑」的档**（避坑 `363`）。"),
        ("🟢 **三仓 `23,925` / `2,637` / `4,337`（合计 `30,899`，`+2,164`）、`likes` `449` + `31` + `27`（`507`，`+3`）**；`?author=baidu` 仍 `43` 仓。 `Apache-2.0`、主仓 `143` 文件。 **`4.1` 与 `4.2` 的两套数本期合并为本行一套**（纠错第 `1` 条）。",
         "🟢 **三仓 `25,896` / `2,703` / `4,598`（合计 `33,197`，`+2,298`）、`likes` `445` + `29` + `26`（`500`，`−7`）**；`?author=baidu` 仍 `43` 仓。 `Apache-2.0`、主仓 `143` 文件。 **下载三仓齐涨、点赞三仓齐跌**。"),
        ("🟡 **`58` 项（`−1`）/ `¥754`（`−167`）/ 页 `193,772`**。 **首次「项减额大降」**；「卡册」是登录用户的个人收藏、非全站计数；**项数与金额不互推**（`428`）。",
         "🟡 **`58` 项（`0`）/ `¥808`（`+54`）/ 页 `193,943`**。 **项数平、金额涨：`3` 张卡补标价 / 改额（TRAE ×2、Rime），无卡进出**；「卡册」是登录用户的个人收藏、非全站计数（`433`）。"),
        ("🟢 **`/pricing` 本期两次 `000`（第 `10` 期断链）；免费档模型数沿用 `098` 的 `1` 个、标「未复核」**。 首页 `225,204` 字节（`−1,532`），**首页字节不替代定价页读数**。",
         "🟢 **`/pricing` 恢复 `200`（`188,052` 字节）：免费档 `$0/month`、`Models included` 只 `1` 个 `Gemini 4 Hydrogen`、`Baseline agent quota refreshed weekly`**。 `ag_home` 仍 `000`，**首页字节不替代定价页读数**。"),
        ("⚠️ 无额度、无次数、无开关；`Antigravity` 里只给付费 `AI Pro` / `Ultra`。",
         "⚠️ 无额度、无次数、无开关；**`Antigravity` 免费个体档本期 `Models included` 只列它 `1` 个（`$0/month`）—— `099` 的「只给付费」已更正**。"),
        ("🟢 **`468,384`（`+16,802`）/ `4,395` 赞（`+77`）**；同族 `Inkling-2-Mini-Base` **`created 12/9 21:59Z`、`apache-2.0`、`3,052` 下载（`+2,224`）/ `314` 赞（`+82`）**，比聚合层报道早 `3` 天。",
         "🟢 **`486,022`（`+17,638`）/ `4,440` 赞（`+45`）**；同族 `Inkling-2-Mini-Base` **`created 12/9 21:59Z`、`apache-2.0`、`4,565` 下载（`+1,513`）/ `377` 赞（`+63`）**，比聚合层报道早 `3` 天。"),
        ("🟢 **三仓 `29,012` / `4,966` / `3,774`（合计 `37,752`，`+892`）、`likes` `670`（`+5`）**。 **`095` 的 `4.2` 与 `096` 的 `4.1` 曾各写一套数；本期起统一引落盘 JSON**（纠错第 `1` 条）。 许可 `Apache 2.0` 派生 + `§10`：对外 `MaaS` 过 `$50M` 或 `1` 亿 `MAU` 须另签。",
         "🟢 **三仓 `29,866` / `5,044` / `3,827`（合计 `38,737`，`+985`）、`likes` `670`（`0`）**。 三仓齐涨、点赞全平。 许可 `Apache 2.0` 派生 + `§10`：对外 `MaaS` 过 `$50M` 或 `1` 亿 `MAU` 须另签。"),
        ("🟢 **（`075` 期补登）两仓 `Hy4` / `Hy4-base` 为 `11,885` / `2,329`（合计 `14,214`，`+569`）、`likes` `213`（`+7`）**。 **`BF16` 约 `1.5TB`、`FP8` 约 `770GB` —— 开放≠可本地跑**；量化走 `AngelSlim/Hy4-GGUF`。",
         "🟢 **（`075` 期补登）两仓 `Hy4` / `Hy4-base` 为 `12,450` / `2,405`（合计 `14,855`，`+641`）、`likes` `211`（`−2`）**。 **`BF16` 约 `1.5TB`、`FP8` 约 `770GB` —— 开放≠可本地跑**；量化走 `AngelSlim/Hy4-GGUF`。"),
        ("🟢 **（`073` 期补入）`Phai-A1` `967` 下载（`+27`）/ `47` 赞（`0`）；同门 `Phai-M1` `11,425`（`+273`）/ `18` 赞（`+1`）** —— **本期两仓都涨、点赞都没动**；`M1` 是 `LTX-2.x Community License`，**同门两个许可不能互套**。",
         "🟢 **（`073` 期补入）`Phai-A1` 本期未单独取；同门 `Phai-M1` `11,475`（`+50`）/ `18` 赞（`0`）** —— **下载小涨、点赞不动**；`M1` 是 `LTX-2.x Community License`，**同门两个许可不能互套**。"),
        ("🟡 **官方仓 `290,818`（`+21,432`）/ `9,417` 赞（`+422`）、`-FP8` `196,379`（`+10,251`）/ `1,036`（`+48`）、`unsloth` 的 `GGUF` `28,462,711`（`+2,185,147`，`limit=200` 打满）**。 **解冻第 `2` 期三项齐涨；`GGUF` 合计 `76,034,527`（`+7,716,140`）。**",
         "🟡 **官方仓 `313,071`（`+22,253`）/ `9,668` 赞（`+251`）、`-FP8` `207,607`（`+11,228`）/ `1,060`（`+24`）、`unsloth` 的 `GGUF` `30,442,817`（`+1,980,106`，`limit=200` 打满）**。 **回补第 `3` 期三项齐涨；`GGUF` 合计 `83,916,338`（`+7,881,811`）破 `8,000` 万。**"),
        ("🟢 **已公开。 `downloads` `5,177`（**`−139`**）、`likes` `142`（`0`）**。 **同门 `LongCat-2.0` 本期 `1,982`（**`−39`**）、`likes` `285`（`0`）—— 连续第 `4` 期回算下调**；`083` 起定的规矩是「不解释、只记方向」。",
         "🟢 **已公开。 `downloads` `4,942`（**`−235`**）、`likes` `142`（`0`）**。 **同门 `LongCat-2.0` 本期 `1,973`（**`−9`**）、`likes` `283`（`−2`）—— 连续第 `5` 期回算下调**；`083` 起定的规矩是「不解释、只记方向」。"),
    ]
    for a, b in reps42:
        if a not in ch4:
            raise SystemExit("4.2 替换未命中: " + a[:70])
        ch4 = ch4.replace(a, b, 1)

    # 补入 4.2 新行（表尾）
    marker = "> **其余 `142` 条常驻权益本期无变化"
    idx = ch4.index(marker)
    assert ch4[:idx].endswith("|\n\n")
    ch4 = ch4[:idx - 1] + TB.NEW42 + "\n\n" + ch4[idx:]

    return ch4


def diff_counts(old_text, new_text):
    o = table_rows(old_text)
    n = table_rows(new_text)
    return o, n


def compute_diff(old_ch4, new_ch4):
    o41 = table_rows(section(old_ch4, "### 4.1 限时动作", "### 4.2 常驻权益本期变更"))
    n41 = table_rows(section(new_ch4, "### 4.1 限时动作", "### 4.2 常驻权益本期变更"))
    assert len(o41) == len(n41) == 71, (len(o41), len(n41))
    sub = num = same = 0
    changed_names = []
    for a, b in zip(o41, n41):
        if a == b:
            same += 1
        elif norm_digits(a) == norm_digits(b):
            num += 1
        else:
            sub += 1
            changed_names.append(a.split("|")[1][:26])
    o42 = table_rows(old_ch4[old_ch4.index("### 4.2 常驻权益本期变更"):])
    n42 = table_rows(new_ch4[new_ch4.index("### 4.2 常驻权益本期变更"):])
    assert len(o42) == 64 and len(n42) == 65, (len(o42), len(n42))
    s42 = n42[:-1]
    sub2 = num2 = same2 = 0
    names2 = []
    for a, b in zip(o42, s42):
        if a == b:
            same2 += 1
        elif norm_digits(a) == norm_digits(b):
            num2 += 1
        else:
            sub2 += 1
            names2.append(a.split("|")[1][:26])
    return dict(S41_SUB=sub, S41_NUM=num, S41_SAME=same, names41=changed_names,
                S42_SUB=sub2, S42_NUM=num2, S42_SAME=same2, names42=names2)


def csv_tokens():
    rows = list(csv.DictReader(io.open(CSV_PATH, encoding="utf-8-sig")))
    from collections import Counter
    total = len(rows)
    states = Counter(r["状态"] for r in rows)
    colors = Counter()
    base = datetime.date(2026, 12, 15)
    buckets = Counter()
    for r in rows:
        t = r["状态原文"].strip()
        m = re.match(r"^(🟢|🟡|⚠️|⚠|🟠|⚪|🔴)", t)
        key = m.group(1) if m else ""
        if key == "⚠️":
            key = "⚠"
        colors[key] += 1
        due = r["截止日期"]
        if not due:
            buckets["D"] += 1
            continue
        d = datetime.date.fromisoformat(due)
        if r["状态"] == "over" and t.startswith("⚪"):
            buckets["C"] += 1
        elif d < base:
            buckets["A"] += 1
        elif d <= base + datetime.timedelta(days=14):
            buckets["B"] += 1
        else:
            buckets["E"] += 1
    tok = dict(
        TOTAL=str(total),
        A=str(buckets["A"]), B=str(buckets["B"]), C=str(buckets["C"]),
        D=str(buckets["D"]), E=str(buckets["E"]),
        GREEN=str(colors["🟢"]), YELLOW=str(colors["🟡"]), WARN=str(colors["⚠"]),
        ORANGE=str(colors["🟠"]), WHITE=str(colors["⚪"]), RED=str(colors["🔴"]),
        EMPTY=str(colors[""]),
        LIVE=str(states["live"]), PENDING=str(states["pending"]), UNCLEAR=str(states["unclear"]),
        SWITCH=str(states["switch"]), OVER=str(states["over"]), CRIT=str(states["crit"]),
        GDIFF=str(colors["🟢"] - states["live"]),
        LEDGERONLY=str(total - 71 - 65),
    )
    def signed(n):
        return ("+%d" % n) if n > 0 else ("%d" % n if n < 0 else "0")
    tok["D_A"] = signed(int(tok["A"]) - 44)
    tok["D_B"] = signed(int(tok["B"]) - 2)
    tok["D_D"] = signed(int(tok["D"]) - 221)
    return tok


def main():
    final = "--final" in sys.argv
    md = io.open(OLD, encoding="utf-8").read().replace("\r\n", "\n")
    old_ch4 = section(md, "## 四、限时活动与截止时间表", "### ④ 本期第四章脚注")
    ch4 = build_ch4(md)
    dc = compute_diff(old_ch4, ch4)
    print("diff 4.1:", dc["S41_SUB"], dc["S41_NUM"], dc["S41_SAME"], dc["names41"])
    print("diff 4.2:", dc["S42_SUB"], dc["S42_NUM"], dc["S42_SAME"], dc["names42"])

    ch4 = ch4.replace("@@S41_SUB@@", str(dc["S41_SUB"]))
    ch4 = ch4.replace("@@S41_NUM@@", str(dc["S41_NUM"]))
    ch4 = ch4.replace("@@S41_SAME@@", str(dc["S41_SAME"]))
    ch4 = ch4.replace("@@S42_SUB@@", str(dc["S42_SUB"]))
    ch4 = ch4.replace("@@S42_NUM@@", str(dc["S42_NUM"]))
    ch4 = ch4.replace("@@S42_SAME@@", str(dc["S42_SAME"]))
    ch4 = ch4.replace("@@S42_CHG@@", str(dc["S42_SUB"] + 1))
    ch4 = ch4.replace("@@S42_REST@@", str(65 - dc["S42_SUB"] - 1))
    assert "@@" not in ch4, [x for x in re.findall(r"@@[A-Z0-9_]+@@", ch4)]

    foot = TB.FOOT
    tok = csv_tokens() if final else None
    if final:
        tok.update({k: str(dc[k]) for k in ("S41_SUB", "S41_NUM", "S41_SAME", "S42_SUB", "S42_NUM", "S42_SAME")})
        tok["S42_CHG"] = str(dc["S42_SUB"] + 1)
        tok["S42_REST"] = str(65 - dc["S42_SUB"] - 1)
        for k, v in tok.items():
            foot = foot.replace("@@%s@@" % k, v)
        left = re.findall(r"@@[A-Z0-9_]+@@", foot)
        assert not left, left
        print("CSV tokens:", tok)

    out = (TA.HEADER + TA.SUMMARY + TA.CH1 + TA.CH2 + TA.CH3
           + TB.CH5 + TB.CH6 + TB.CH7 + TB.CH8 + TB.CH9 + ch4 + foot)
    io.open(NEW, "w", encoding="utf-8", newline="\n").write(out)
    print("written", len(out.encode("utf-8")), "bytes", "final" if final else "pass1")


if __name__ == "__main__":
    main()
