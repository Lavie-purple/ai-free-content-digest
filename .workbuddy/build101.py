# -*- coding: utf-8 -*-
"""101 期 md 组装：克隆 100 第四章表体并定点推进，正文取 b101_text_a / b101_text_b。

用法：
  python build101.py            # 第 1 遍：写 md（CSV 统计留占位符 @@...@@）
  python extract_deadlines.py <md>   # 重建 deadlines.csv
  python build101.py --final    # 第 2 遍：读 CSV 填统计占位符，写最终 md
"""
import csv
import datetime
import io
import re
import sys

sys.path.insert(0, "C:/Users/lavie/WorkBuddy/automation-2026-09-14-00-49-15/.workbuddy")
import b101_text_a as TA
import b101_text_b as TB

WS = "C:/Users/lavie/WorkBuddy/automation-2026-09-14-00-49-15/"
OLD = WS + "AI免费内容与权益速递-第100期-2026-12-15.md"
NEW = WS + "AI免费内容与权益速递-第101期-2026-12-16.md"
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
    ch4 = ch4.replace("正文之后 · 12/15 12:45 复核", "正文之后 · 12/16 12:50 复核")
    ch4 = ch4.replace("[附录 099](details.html)", "[附录 100](details.html)")

    # 4.2 表头 / 表尾先换成占位符（统计数字第 2 遍填）
    old_h = "### 4.2 常驻权益本期变更（无截止日 · 本期变化 `15` 条；`65` 行中 `50` 行沿用 `099` 作对照）"
    new_h = "### 4.2 常驻权益本期变更（无截止日 · 本期变化 `@@S42_CHG@@` 条；`67` 行中 `@@S42_REST@@` 行沿用 `100` 作对照）"
    assert old_h in ch4
    ch4 = ch4.replace(old_h, new_h)

    old_foot = ("> **其余 `142` 条常驻权益本期无变化，未逐条重印** —— 全量见《[常驻权益总账](常驻权益总账.md)》（`207` 条）。"
                "**`4.2` 收录 `65` 条在跟踪的常驻权益，其中本期实质改写 `14` 条、补入 `1` 条，其余 `50` 条沿用 `099` 读数（`29` 条只推进了数字与期数、`21` 条一字未动）**；"
                "这 `65` 条与总账是同源副本，**不重复计数**。⚠️ 这 `142` 条沿用上期读数、**本期未逐个重取** —— 不写成「已复核」。")
    new_foot = ("> **其余 `142` 条常驻权益本期无变化，未逐条重印** —— 全量见《[常驻权益总账](常驻权益总账.md)》（`209` 条）。"
                "**`4.2` 收录 `67` 条在跟踪的常驻权益，其中本期实质改写 `@@S42_SUB@@` 条、补入 `2` 条，其余 `@@S42_REST@@` 条沿用 `100` 读数（`@@S42_NUM@@` 条只推进了数字与期数、`@@S42_SAME@@` 条一字未动）**；"
                "这 `67` 条与总账是同源副本，**不重复计数**。⚠️ 这 `142` 条沿用上期读数、**本期未逐个重取** —— 不写成「已复核」。")
    assert old_foot in ch4
    ch4 = ch4.replace(old_foot, new_foot)

    # 4.1 导语
    old_note = re.search(r"> ⚠️ \*\*本期是 `18` 小时 `38` 分\*\*[^\n]*\n", ch4)
    assert old_note
    new_note = ("> ⚠️ **本期是 `24` 小时 `5` 分**（窗口）：下表 **`71` 行按基准日 `12/16` 推进**，**带小时的短语保留上期小时位**（本轮不做小时级重算，见第九章已知限制）；"
                "**结构改动 `@@S41_SUB@@` 行**（`Qoder` 期数、`fal` 页字节与第 `9` 次复核、`Devin` 页字节、`Runway` 页字节与企业版计数、`AutoClaw` 周次、`Antigravity` 页读数、`微信小程序` 核实日、`电信星辰` 收口、`Hy4 flash` / `ERNIE Preview` 三仓读数、`MiniMax H3-Image` 第二版读数、`Q04` 期数）；"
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
        ("（第 `3` 期；已降季度复核）", "（第 `4` 期；已降季度复核）"),
        # fal
        ("（第 `9` 天）。 免费 `2` 段仍在页（第 `8` 次复核）", "（第 `10` 天）。 免费 `2` 段仍在页（第 `9` 次复核）"),
        ("页 `520,717` 字节（`+1,533`）仍写将来时", "页 `521,410` 字节（`+693`）仍写将来时"),
        # Devin
        ("页 `742,768` 字节（`+143`）、`through December 8` 仍 `2` 处。 `pricing` 页 `404` 第 `5` 期。",
         "页 `742,674` 字节（`−94`）、`through December 8` 仍 `2` 处。 `pricing` 页 `404` 第 `6` 期。"),
        # Q04
        ("Q04 连续第 `70` 期未决 · 高危窗口第 `61` 天", "Q04 连续第 `71` 期未决 · 高危窗口第 `62` 天"),
        ("六项关键词各 `0` 命中（第 `28` 期）", "六项关键词各 `0` 命中（第 `29` 期）"),
        # Hy4 flash
        ("（第 `35` 天）。 官方原文逐字", "（第 `36` 天）。 官方原文逐字"),
        ("三仓 `29,866` / `5,044` / `3,827`（合计 `38,737`，`+985`）、`likes 670`（`0`）—— **三仓齐涨（`+854` / `+78` / `+53`）**。",
         "三仓 `30,883` / `5,132` / `3,886`（合计 `39,901`，`+1,164`）、`likes 673`（`+3`）—— **三仓齐涨（`+1,017` / `+88` / `+59`）**。"),
        # ERNIE Preview
        ("三仓 `25,896` / `2,703` / `4,598`（合计 `33,197`，`+2,298`）、`likes 500`（`−7`）",
         "三仓 `26,638` / `2,772` / `4,781`（合计 `34,191`，`+994`）、`likes 500`（`0`）"),
        ("连续第 `3` 期缺席", "连续第 `4` 期缺席"),
        # MiniMax H3-Image
        ("第二版第 `25` 天", "第二版第 `28` 天"),
        ("`316,193` 字节", "`333,027` 字节"),
        # Runway Kling
        ("页 `1,339,484` 字节（`+20`，完整抓取；另一次 `1,196,032` 为半截、已作废）、结尾 `</html>`、数组仍 `3` 条、`Kling` `18` 处 / `November` `8` 处）。 `Kling` 过期第 `14` 天仍挂。",
         "两次均 `1,338,959` 字节（`−525`、完整抓取、结尾 `</html>`）、数组仍 `3` 条、`Kling` `18` 处 / `November` `8` 处）。 `Kling` 过期第 `15` 天仍挂。"),
        # Runway enterprise
        ("距截止 `22` 天", "距截止 `21` 天"),
        ("完整体里 `up to 2 months` `4` 处、`Sign by 12/31` `4` 处（`099` 写 `2`/`2`，纠错第 `5` 条）",
         "可见文本里 `up to 2 months` `2` 处、`Sign by 12/31` `2` 处（原始 HTML 的 desktop+mobile 双份是 `4`/`4`，`100` 期按双份写、本期改按可见文本，纠错第 `2` 条）"),
        # Antigravity 60
        ("本期为执行后第 `10` 期读数", "本期为执行后第 `11` 期读数"),
        ("⚪ **已执行（第 `10` 期读数）。 `/pricing` 恢复 `200`（`188,052` 字节）：个人档 `data-tier=\"freeAndPlus\"`、`$0/month`、`Models included` 只 `1` 个 `Gemini 4 Hydrogen`、`Baseline agent quota refreshed weekly`；`Will be removed` `0` 处** —— **三个第三方模型已不在页面**；**`ag_home` 仍 `000`，首页字节不替代定价页**。",
         "⚪ **已执行（第 `11` 期读数）。 `/pricing` 连续 `200`（`205,495` 字节）：个人档 `data-tier=\"freeAndPlus\"`、`$0/month`、`Models included` 只 `1` 个 `Gemini 4 Hydrogen`、`Baseline agent quota refreshed weekly`；页头横幅新增 `Gemini 4 Neon and Orchestrator now in Google Antigravity`（`Read post` `1` 处），付费档新增 `Neon` / `Carbon` / `Orchestrator` / `Claude 5.5`；`Will be removed` `0` 处** —— **三个第三方模型已不在页面**；**`ag_home` 恢复 `200`（`229,428` 字节），首页字节不替代定价页**。"),
        # Antigravity 61
        ("首页（`225,733`）与 `/pricing`（`188,384`）本期均 `200`", "首页（`229,428`）与 `/pricing`（`205,495`）本期均 `200`"),
        # WeChat
        ("核实日已更新为 `12/15`", "核实日已更新为 `12/16`"),
        # AutoClaw M11W4
        ("`M11W7` 整周 `0` 期、`M11W8` 首日 `404`；列表 `72,494` 字节四期同值、仍只到 `M11W4`** —— **「连续三周缺席（`11/30`–`12/13`）」成立**（`11/30`–`12/6`、`12/7`–`12/13` 两个整周 + `M11W5`）。 `M11W5` `404` 第 `24` 期。",
         "`M11W8` 第 `2` 天 `404`；列表 `72,494` 字节**五期同值**、仍只到 `M11W4`** —— **「连续三周缺席（`11/30`–`12/13`）」成立**；`M11W5` `404` 第 `25` 期。"),
    ]
    for a, b in reps41:
        if a not in ch4:
            raise SystemExit("4.1 替换未命中: " + a[:80])
        ch4 = ch4.replace(a, b)

    # 电信星辰整行改写（B → C）
    new_telecom = ("|⚪ **电信星辰 `MaaS` 领 `10` 亿 Token（**`Xing4.1-Preview` · 每账号限领一次 · 电脑端核销**）**"
                   "| **`12/15`（聚合层逐字「到 `12月15日`」· 昨天 `23:59` 已过）** "
                   "| ⚪ **已结束（`12/15` 23:59 期满，已过 `1` 天）。 `AIHOT` `12/16` 页已撤下该卡（`55` 项，`¥808`），卡册 `55` 张；三张 `12/15` 卡同批撤下（另两张：`扣子` `120` 积分、`硅基流动` `Xing4.1`）。 "
                   "`Xing4.1-Preview` 权重 `11/25` 已开放（`apache-2.0`、`59` 文件）、`19,910` 下载（`+106`）/ `1,297` 赞（`0`）；**官方 `MaaS` 页仍未核到**（第 `4` 期缺口）。 [附录 100](details.html) |")
    ch4, nsub = re.subn(r"^\|🟢 \*\*电信星辰.*$", lambda m: new_telecom, ch4, count=1, flags=re.M)
    assert nsub == 1, nsub

    # ---------- 定点改写：4.2 ----------
    reps42 = [
        # Astra
        ("🟡 **第 `4` 天。** 官方页 `586,656` 字节（`+5,156`）、整页 `Free` `0` 命中、可用性段仍只列五档；`3×` 只覆盖 `Plus`/`Pro`/`Business`；API `$8`/`$40` 未变。 `$200` 档 `2,650` 任务是聚合层口径，**未在一手页核到**。",
         "🟡 **第 `5` 天。** 官方页 `597,772` 字节（`+11,116`）、整页 `Free` `0` 命中、`Plus` `4` 处、可用性段仍只列五档；`3×` 只覆盖 `Plus`/`Pro`/`Business`；API `$8`/`$40` 未变；`openai.com/pricing` `876,007` 字节。 `$200` 档 `2,650` 任务为聚合层口径，**未在一手页核到**。"),
        # Ergo
        ("🟢 **三仓 `51,784` / `6,894` / `3,785`（合计 `62,463`，`+4,206`）、`likes` `3,350`（`+107`）**。 **解冻第 `2` 期四仓齐涨（主仓 `+8,422`）**；许可可商用，**`MaaS` 年营收超 `$20M` 须另签**。",
         "🟢 **三仓 `58,692` / `7,674` / `5,896`（合计 `72,262`，`+6,030`）、`likes` `3,472`（`+101`）**（`100` 期行内错值已在本期纠错第 `1` 条更正）。 **回补第 `4` 期三仓齐涨；另 `nvidia/Amazon-FMR-Ergo-NVFP4`（`created 12/12 03:48` 北京、`632.0B` / `659.8 GB`、`4` 下载 / `5` 赞、`license other`）是量化派生、不计入三仓**；许可可商用，**`MaaS` 年营收超 `$20M` 须另签**。"),
        # Unlimited-SVG
        ("🟢 **生效中（第 `11` 期）。 `downloads 38,963`（`+3,888`）/ `likes 3,180`（`+95`）、`19` 文件、`MIT`、单分片**。 **读数统一以落盘 JSON 为准**（`095` 纠错第 `1` 条继续）；`lastModified` 仍是 `12/1 10:09Z`。 **总参未读出，不写。**",
         "🟢 **生效中（第 `12` 期）。 `downloads 44,080`（`+5,117`）/ `likes 3,379`（`+199`）、`20` 文件、`MIT`、单分片**；`lastModified` 更新到 `12/16 03:39Z`（窗口内）。 **读数统一以落盘 JSON 为准**；**总参未读出，不写。**"),
        # AutoClaw 小红书
        ("🟢 **`M11W7` 整周 `0` 期、`M11W8` 首日 `404`**；索引页 `72,494` 字节**四期同值**、列表仍只有 `M11W1`–`M11W4`。 **「连续三周缺席（`11/30`–`12/13`）」成立**；`M11W5` `404` 第 `24` 期。",
         "🟢 **`M11W8` 第 `2` 天 `404`**；索引页 `72,494` 字节**五期同值**、列表仍只有 `M11W1`–`M11W4`。 **「连续三周缺席（`11/30`–`12/13`）」成立**；`M11W5` `404` 第 `25` 期。"),
        # OpenRouter
        ("**官方 API 目录口径 · `466/13/11`**", "**官方 API 目录口径 · `473/17/14`**"),
        ("🟢 **`469`（`+1`）：进 `1`（`deepseek/deepseek-v4.1-flash-1214`）/ 出 `0` / 留 `468`；`max_price=0` `15`、`:free` `13`、`prompt=0` `16`、`:batch 88`、`:tee 13` 五格全平（上期刚 `+2`）**。 同夜 `20` 条价目变动（`13` 条改 token 价 + `2` 条 `lyria` 按次 + `5` 条 `web_search`）；`?prompt_price=0` 返回全量、参数无效。",
         "🟢 **`473`（`+4`）：进 `5` / 出 `1` / 留 `468`；`max_price=0` `17`、`:free` `14`、`prompt=0` `18`、`:batch 89`、`:tee 13`（三格零价口径全涨、零出）**。 新增 `scaledown/toolcall-fast:free`、`google/lyria-4`、`juice/juice-1`、`qwen/qwen3.8-flash-next`、`deepseek/deepseek-v4.1-flash-1214:batch`；出 `inclusionai/ling-3.0-flash-vl`。 同抓次 `17` 条价目变动（`1214` 回官方价并补 `6` 段 `overrides`）。"),
        # OpenCode
        ("🟡 **`115,912` 字节（同值）、免费段 `11` 个唯一 `id`（不变）**。 `muse-ember-1.1-free` / `deepseek-v4.1-flash-free` / `flint-v1.1-free` 仍在；**官方 `deepseek-flash` 已切 `1214`，平台 `id` 仍叫旧名**（平台档位不跟厂商改名）。",
         "🟡 **`117,033` 字节（`+1,121`）、免费段 `11` 个唯一 `id`（不变）**。 `muse-ember-1.1-free` / `deepseek-v4.1-flash-free` / `flint-v1.1-free` 仍在；新增的是付费 `deepseek-v4.1-flash-fast` / `-ultra-fast`（逐字 `temporary and only available for a limited time`）与 `deepseek-v4.1-flash`（`60% off`）—— **免费段没有变**。"),
        # AIHOT
        ("🟡 **`58` 项（`0`）/ `¥808`（`+54`）/ 页 `193,943`**。 **项数平、金额涨：`3` 张卡补标价 / 改额（TRAE ×2、Rime），无卡进出**；「卡册」是登录用户的个人收藏、非全站计数（`433`）。",
         "🟡 **`55` 项（`−3`）/ `¥808`（`0`）/ 页 `187,627` / 卡册 `55`**。 **首次「项减额平」：撤下 `12/15` 三张到期卡（扣子 `120` 积分、电信星辰 `10` 亿、硅基流动 `Xing4.1`），无新增；被撤卡 `price: 0`、无折算标价**；今天「今天截止」只剩 `TRAE M4` 一张；「卡册」是登录用户的个人收藏、非全站计数（`433`）。"),
        # Antigravity personal
        ("🟢 **`/pricing` 恢复 `200`（`188,052` 字节）：免费档 `$0/month`、`Models included` 只 `1` 个 `Gemini 4 Hydrogen`、`Baseline agent quota refreshed weekly`**。 `ag_home` 仍 `000`，**首页字节不替代定价页读数**。",
         "🟢 **`/pricing` 连续 `200`（`205,495` 字节）：免费档 `$0/month`、`Models included` 只 `1` 个 `Gemini 4 Hydrogen`、`Baseline agent quota refreshed weekly`**；页头横幅 `Gemini 4 Neon and Orchestrator now in Google Antigravity`，付费档新增 `Neon`/`Carbon`/`Orchestrator`/`Claude 5.5`；`ag_home` 恢复 `200`（`229,428` 字节），**首页字节不替代定价页读数**。"),
        # Inkling-2-Mini
        ("🟢 **`486,022`（`+17,638`）/ `4,440` 赞（`+45`）**；同族 `Inkling-2-Mini-Base` **`created 12/9 21:59Z`、`apache-2.0`、`4,565` 下载（`+1,513`）/ `377` 赞（`+63`）**，比聚合层报道早 `3` 天。",
         "🟢 **`499,565`（`+13,543`）/ `4,517` 赞（`+77`）**；同族 `Inkling-2-Mini-Base` **`created 12/9 21:59Z`、`apache-2.0`、`5,783` 下载（`+1,218`）/ `458` 赞（`+81`）**，比聚合层报道早 `3` 天。"),
        # Hy4 flash
        ("🟢 **三仓 `29,866` / `5,044` / `3,827`（合计 `38,737`，`+985`）、`likes` `670`（`0`）**。 三仓齐涨、点赞全平。 许可 `Apache 2.0` 派生 + `§10`：对外 `MaaS` 过 `$50M` 或 `1` 亿 `MAU` 须另签。",
         "🟢 **三仓 `30,883` / `5,132` / `3,886`（合计 `39,901`，`+1,164`）、`likes` `673`（`+3`）**。 三仓齐涨、点赞微增。 许可 `Apache 2.0` 派生 + `§10`：对外 `MaaS` 过 `$50M` 或 `1` 亿 `MAU` 须另签。"),
        # Hy4
        ("🟢 **（`075` 期补登）两仓 `Hy4` / `Hy4-base` 为 `12,450` / `2,405`（合计 `14,855`，`+641`）、`likes` `211`（`−2`）**。 **`BF16` 约 `1.5TB`、`FP8` 约 `770GB` —— 开放≠可本地跑**；量化走 `AngelSlim/Hy4-GGUF`。",
         "🟢 **（`075` 期补登）两仓 `Hy4` / `Hy4-base` 为 `13,070` / `2,481`（合计 `15,551`，`+696`）、`likes` `212`（`+1`）**。 **`BF16` 约 `1.5TB`、`FP8` 约 `770GB` —— 开放≠可本地跑**；量化走 `AngelSlim/Hy4-GGUF`。"),
        # Phai-M1
        ("🟢 **（`073` 期补入）`Phai-A1` 本期未单独取；同门 `Phai-M1` `11,475`（`+50`）/ `18` 赞（`0`）** —— **下载小涨、点赞不动**；`M1` 是 `LTX-2.x Community License`，**同门两个许可不能互套**。",
         "🟢 **（`073` 期补入）`Phai-A1` 本期未单独取；同门 `Phai-M1` `11,700`（`+225`）/ `18` 赞（`0`）** —— **下载小涨、点赞不动**；`M1` 是 `LTX-2.x Community License`，**同门两个许可不能互套**。"),
        # Qwen4-Max
        ("🟡 **官方仓 `313,071`（`+22,253`）/ `9,668` 赞（`+251`）、`-FP8` `207,607`（`+11,228`）/ `1,060`（`+24`）、`unsloth` 的 `GGUF` `30,442,817`（`+1,980,106`，`limit=200` 打满）**。 **回补第 `3` 期三项齐涨；`GGUF` 合计 `83,916,338`（`+7,881,811`）破 `8,000` 万。**",
         "🟡 **官方仓 `331,870`（`+18,799`）/ `9,969` 赞（`+301`）、`-FP8` `231,550`（`+23,943`）/ `1,099`（`+39`）、`unsloth` 的 `GGUF` `31,858,394`（`+1,415,577`，`limit=200` 打满）**。 **回补第 `4` 期三项齐涨；`GGUF` 合计 `89,800,165`（`+5,883,827`）未破 `9,000` 万；另 `nvidia/Qwen4-35B-A3B-NVFP4`（`created 12/15 04:00` 北京、`39.9B` / `46.9 GB`、`7` 下载 / `58` 赞）是量化派生、不计入。**"),
        # LongCat
        ("🟢 **已公开。 `downloads` `4,942`（**`−235`**）、`likes` `142`（`0`）**。 **同门 `LongCat-2.0` 本期 `1,973`（**`−9`**）、`likes` `283`（`−2`）—— 连续第 `5` 期回算下调**；`083` 起定的规矩是「不解释、只记方向」。",
         "🟢 **已公开。 `downloads` `4,806`（**`−136`**）、`likes` `142`（`0`）**。 **同门 `LongCat-2.0` 本期 `1,993`（**`+20`**）、`likes` `283`（`0`）—— 连续第 `5` 期回算下调到此结束**；`083` 起定的规矩是「不解释、只记方向」。"),
        # ERNIE Base
        ("🟢 **`060` 期首次登记。 本期主仓 `6,313`（**`−63`**）、`BF16` `3,451`（`+82`）、`likes` `319` + `51`（`370`，`−2`）**。 **主仓连续第 2 期回算下调、`BF16` 反向小涨**；**基座权重面向训练者，不是「拿来就跑」的档**（避坑 `363`）。",
         "🟢 **`060` 期首次登记。 本期主仓 `6,234`（**`−79`**）、`BF16` `3,482`（`+31`）、`likes` `319` + `51`（`370`，`0`）**。 **主仓连续第 `3` 期回算下调、`BF16` 反向小涨**；**基座权重面向训练者，不是「拿来就跑」的档**（避坑 `363`）。"),
        # ERNIE Preview
        ("🟢 **三仓 `25,896` / `2,703` / `4,598`（合计 `33,197`，`+2,298`）、`likes` `445` + `29` + `26`（`500`，`−7`）**；`?author=baidu` 仍 `43` 仓。 `Apache-2.0`、主仓 `143` 文件。 **下载三仓齐涨、点赞三仓齐跌**。",
         "🟢 **三仓 `26,638` / `2,772` / `4,781`（合计 `34,191`，`+994`）、`likes` `445` + `29` + `26`（`500`，`0`）**；`?author=baidu` 仍 `43` 仓。 `Apache-2.0`、主仓 `143` 文件。 **下载三仓齐涨、点赞全平**。"),
        # DeepSeek 1214
        ("🟢 **`HF` `created 2026-12-12T15:40:56Z`（早于发布 `1` 天 `20` 小时）、`lastModified 2026-12-14T15:00:11Z`、`mit`、`gated false`、`downloads 0` / `likes 2,214`、`usedStorage 510,297,225,474 B`（约 `510 GB`）**。 同夜 `OpenRouter` 上架 `deepseek/deepseek-v4.1-flash-1214`（`$0.08`/`$0.10`、`max_completion 943,718`、`text+image→text`）；官方 `deepseek-flash` 价不变（闲时 `$0.15`/`$0.6`、峰时 `$0.3`/`$1.2`，缓存命中 `$0.003`/`$0.006`）。 **权重与基准表见第一章第 `1` 条**。",
         "🟢 **`HF` `created 2026-12-12T15:40:56Z`（早于发布 `1` 天 `20` 小时）、`lastModified 2026-12-14T15:00:11Z`、`mit`、`gated false`、`downloads 22,018`（`+22,018`）/ `likes 2,917`（`+703`）、`usedStorage 510,322,201,285 B`（约 `510.3 GB`）**。 `OpenRouter` 的 `deepseek/deepseek-v4.1-flash-1214` 已改为 `$0.15`/`$0.60` 并挂 `6` 段峰谷 `overrides`（`max_completion 943,718`、`text+image→text`）；官方 `deepseek-flash` 价不变（闲时 `$0.15`/`$0.6`、峰时 `$0.3`/`$1.2`，缓存命中 `$0.003`/`$0.006`）。 **权重与基准表见第一章第 `1` 条**。"),
        # MiniMax H3-Image 4.2
        ("🟠 **第二版第 `27` 天仍在架。 定价页本期迁到 `www.minimaxi.com/pricing`（`333,027` 字节），旧 `URL` 落到文档概览（`183,403`、关键词全 `0`）**；新页 `1660` **`2` 处**、`2026-11-18` **`0` 命中**。 **文案里没有任何日期 —— 不替它排日；字节不可跨页比**（避坑 `421`）。",
         "🟠 **第二版第 `28` 天仍在架。 `www.minimaxi.com/pricing` 本期 `333,027` 字节：`1660` `2` 处、`2026-11-18` `0` 命中、`4K` `14` 处、`5 折` `4` 处 / `5折` `12` 处**。 **文案里没有任何日期 —— 不替它排日；字节不可跨页比**（避坑 `421`）。"),
    ]
    for a, b in reps42:
        if a not in ch4:
            raise SystemExit("4.2 替换未命中: " + a[:80])
        ch4 = ch4.replace(a, b, 1)

    # 补入 4.2 新行（表尾）
    marker = "> **其余 `142` 条常驻权益本期无变化"
    idx = ch4.index(marker)
    assert ch4[:idx].endswith("|\n\n")
    ch4 = ch4[:idx - 1] + TB.NEW42 + "\n\n" + ch4[idx:]

    return ch4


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
    assert len(o42) == 65 and len(n42) == 67, (len(o42), len(n42))
    s42 = n42[:-2]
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
    base = datetime.date(2026, 12, 16)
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
        LEDGERONLY=str(total - 71 - 67),
    )
    def signed(n):
        return ("+%d" % n) if n > 0 else ("%d" % n if n < 0 else "0")
    tok["D_A"] = signed(int(tok["A"]) - 45)
    tok["D_B"] = signed(int(tok["B"]) - 1)
    tok["D_D"] = signed(int(tok["D"]) - 222)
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
    ch4 = ch4.replace("@@S42_CHG@@", str(dc["S42_SUB"] + 2))
    ch4 = ch4.replace("@@S42_REST@@", str(67 - dc["S42_SUB"] - 2))
    assert "@@" not in ch4, [x for x in re.findall(r"@@[A-Z0-9_]+@@", ch4)]

    foot = TB.FOOT
    tok = csv_tokens() if final else None
    if final:
        tok.update({k: str(dc[k]) for k in ("S41_SUB", "S41_NUM", "S41_SAME", "S42_SUB", "S42_NUM", "S42_SAME")})
        tok["S42_CHG"] = str(dc["S42_SUB"] + 2)
        tok["S42_REST"] = str(67 - dc["S42_SUB"] - 2)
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
