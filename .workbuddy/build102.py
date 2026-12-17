# -*- coding: utf-8 -*-
"""102 期 md 组装：克隆 101 第四章表体并定点改写，正文取 b102_text_a / b102_text_b。

用法：
  python build102.py            # 第 1 遍：写 md（CSV 统计留占位符 @@...@@）
  python extract_deadlines.py <md>   # 重建 deadlines.csv
  python build102.py --final    # 第 2 遍：读 CSV 填统计占位符，写最终 md
"""
import csv
import datetime
import io
import re
import sys

sys.path.insert(0, "C:/Users/lavie/WorkBuddy/automation-2026-09-14-00-49-15/.workbuddy")
import b102_text_a as TA
import b102_text_b as TB

WS = "C:/Users/lavie/WorkBuddy/automation-2026-09-14-00-49-15/"
OLD = WS + "AI免费内容与权益速递-第101期-2026-12-16.md"
NEW = WS + "AI免费内容与权益速递-第102期-2026-12-17.md"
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


def replace_row(text, needle, new):
    lines = text.split("\n")
    hits = [i for i, l in enumerate(lines)
            if l.startswith("|") and needle in l.split("|")[1]]
    assert len(hits) == 1, (needle, len(hits))
    lines[hits[0]] = new
    return "\n".join(lines)


def build_ch4(md):
    ch4 = section(md, "## 四、限时活动与截止时间表", "### ④ 本期第四章脚注")
    ch4 = ch4.replace("正文之后 · 12/16 12:50 复核", "正文之后 · 12/17 17:45 复核")
    ch4 = ch4.replace("[附录 100](details.html)", "[附录 101](details.html)")
    ch4 = ch4.replace("### 4.1 限时动作（有确切截止日 · 71 条）",
                      "### 4.1 限时动作（有确切截止日 · 72 条）")

    # 4.2 表头 / 表尾先换成占位符（统计数字第 2 遍填）
    old_h = "### 4.2 常驻权益本期变更（无截止日 · 本期变化 `18` 条；`67` 行中 `49` 行沿用 `100` 作对照）"
    new_h = "### 4.2 常驻权益本期变更（无截止日 · 本期变化 `@@S42_CHG@@` 条；`69` 行中 `@@S42_REST@@` 行沿用 `101` 作对照）"
    assert old_h in ch4
    ch4 = ch4.replace(old_h, new_h)

    old_foot = ("> **其余 `142` 条常驻权益本期无变化，未逐条重印** —— 全量见《[常驻权益总账](常驻权益总账.md)》（`209` 条）。"
                "**`4.2` 收录 `67` 条在跟踪的常驻权益，其中本期实质改写 `16` 条、补入 `2` 条，其余 `49` 条沿用 `100` 读数（`28` 条只推进了数字与期数、`21` 条一字未动）**；"
                "这 `67` 条与总账是同源副本，**不重复计数**。⚠️ 这 `142` 条沿用上期读数、**本期未逐个重取** —— 不写成「已复核」。")
    new_foot = ("> **其余 `142` 条常驻权益本期无变化，未逐条重印** —— 全量见《[常驻权益总账](常驻权益总账.md)》（`211` 条）。"
                "**`4.2` 收录 `69` 条在跟踪的常驻权益，其中本期实质改写 `@@S42_SUB@@` 条、补入 `2` 条，其余 `@@S42_REST@@` 条沿用 `101` 读数（`@@S42_NUM@@` 条只推进了数字与期数、`@@S42_SAME@@` 条一字未动）**；"
                "这 `69` 条与总账是同源副本，**不重复计数**。⚠️ 这 `142` 条沿用上期读数、**本期未逐个重取** —— 不写成「已复核」。")
    assert old_foot in ch4
    ch4 = ch4.replace(old_foot, new_foot)

    # 4.1 导语
    old_note = re.search(r"> ⚠️ \*\*本期是 `24` 小时 `5` 分\*\*[^\n]*\n", ch4)
    assert old_note
    new_note = ("> ⚠️ **本期是 `24` 小时 `55` 分**（窗口）：下表 **`72` 行按基准日 `12/17` 推进**，**带小时的短语保留上期小时位**（本轮不做小时级重算，见第九章已知限制）；"
                "**结构改写 `@@S41_SUB@@` 行**（`Qoder` 页字节与 Ultimate 档、`fal` 领取日改 `12/21`、`Devin` 的 pricing 期数、`Runway` 页字节与 `Kling` 天数、"
                "`Antigravity` 第 `12` 期读数、`微信小程序` 核实日与模型清单、`电信星辰` 已过天数、`Hy4 flash` / `ERNIE Preview` 三仓读数、`MiniMax H3-Image` 第二版读数、`Q04` 期数）；"
                "**另有 `@@S41_NUM@@` 行只推进天数 / 期数**，其余 `@@S41_SAME@@` 行的行名与事件不变；**表尾新补 `1` 行（七牛云 `Conatus`）**。\n")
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

    # ---------- 整行改写：4.1 ----------
    ch4 = replace_row(ch4, "`Qoder` 国际版 / 国内版", (
        "|⚪ **`Qoder` 国际版 / 国内版 `MiniMax M4` 每日限免（**活动 `12/8 01:00`–`12/12 24:00`（北京）· 每日专属额度内按 `0×` 计费、不消耗任何 `Credits` · 超额按限时 `8` 折 `0.16×` 续用**）**"
        "| **`12/12` 24:00（官方逐字「至 2026 年 12 月 12 日 24:00」· 已过 `4` 天 `18` 小时 `7` 分）** "
        "| ⚪ **已结束（`12/13 00:00` 收口，已过 `4` 天 `18` 小时 `7` 分）。 两版活动页 `866,662` / `619,504` 字节（`.com` `+3,365`、`.cn` `+753`，**不再同值**、未摘页）、`12 月 12 日` 各 `2` 处、`已结束` `8` / `4` 处；`.com` 新增「极致（`Ultimate`）」档与 `限时免费` `17 → 19`、`折扣` `2 → 4`（另一档的限时免费，不是本活动复活）；每日额度 `00:00` 重置不结转、过期不能补领。 [附录 101](details.html) |"
    ))
    ch4 = replace_row(ch4, "`fal` 上线阿里 `HappyWan`", (
        "|🟢 **`fal` 上线阿里 `HappyWan`（**`Wan 3.0` 之后的新视频模型 · 单次最长 `45` 秒一致视频 / 最多 `70` 个参考 · 登录送 `2` 段 `480p` · 首 `7` 天 `5` 折**）**"
        "| **`12/21`（付费计划内额度领取截止，官方页本期改文案 `Everyone on a fal plan by December 21`、未给时刻 · 距今 `4` 天；`101` 期按旧文案 `December 14` 写）** "
        "| 🟢 **生效中（领取日顺延一周，第 `11` 天）。 免费 `2` 段仍在页（第 `10` 次复核）；`launch week` 逐字从 `12/7` 起、官方未给止日；`250` 段 `720p` 文案从 `by December 14` 改成 `by December 21`（`to use by January 31` 不变）、页 `530,065` 字节（`+8,655`）**（可见文本 `December 14` `0` 处 / `December 21` `2` 处 / `250` `3` 处 / `January 31` `2` 处）—— **文案日期会改，不是关活动**（避坑 `441`）。 `5` 折不是免费，额度不结转。 [附录 101](details.html) |"
    ))
    ch4 = replace_row(ch4, "`Cognition Devin` 的 `SWE-2.1` 限免", (
        "|⚪ **`Cognition Devin` 的 `SWE-2.1` 限免（**付费档 `Pro`/`Max`/`Teams` **无截止日** · 试用档已到期**）**"
        "| **`12/9` 15:59（仅试用档 · 已过 `8` 天 `2` 小时 `8` 分；付费档无截止日）** "
        "| ⚪ **试用档已收口（`12/8 23:59 PT` ＝ 北京 `12/9` 15:59）。 官方页仍写 `through December 8, 2026`（未改过去时）、`free with no end date` 仍 `6` 处；页 `742,674` 字节（同值、md5 变）、`through December 8` 仍 `2` 处。 `pricing` 页 `404` 第 `7` 期。 [附录 101](details.html) |"
    ))
    ch4 = replace_row(ch4, "腾讯混元 `Hy4 flash` · `WorkBuddy`", (
        "|🟠 **腾讯混元 `Hy4 flash` · `WorkBuddy` 限时免费（**`220.25B` 实测总参（含 `64B` Engram）/ 激活 `11.3B` + `0.43B` / `1M` 上下文 · 官方口径「`11/30` 前」**）**"
        "| **`12/31`（官方公众号逐字「延期至 `12月31日`」· 距今 `14` 天）** "
        "| 🟢 **生效中（第 `37` 天）。 官方原文逐字「延期至 `12月31日`」，另附两条边界：图片/视频任务切模型照扣积分、每日额度分级触顶可耗积分**。 三仓 `32,039` / `5,268` / `3,969`（合计 `41,276`，`+1,375`）、`likes 673`（`0`）—— **三仓齐涨（`+1,156` / `+136` / `+83`）**。 [附录 101](details.html) |"
    ))
    ch4 = replace_row(ch4, "百度 `ERNIE 5.5 Flash Preview` 发布", (
        "|🟢 **百度 `ERNIE 5.5 Flash Preview` 发布（**`280B` 总参 / `14B` 激活 / `1M` 上下文 · 官方逐字「权重将于 `11月25日前` 开源」· 同日在 `OpenRouter` 出现 `:free` 零价条目**）**"
        "| **`11/25` 前（官方逐字 `权重将于11月25日前开源` —— 是「前」不是「当天」· 已过 `24` 天）** "
        "| ⚪ **已兑现（`11/23 17:00` 上线三仓，已过 `24` 天）。 三仓 `27,206` / `2,840` / `5,043`（合计 `35,089`，`+898`）、`likes` `501`（`+1`）。 `?author=baidu` 仍 `43` 仓**；**另：`OpenRouter` 的 `:free` 端点连续第 `5` 期缺席，基座仍 `$0.28`/`$1.13`（第一章第 `1` 条）**。 [附录 101](details.html) |"
    ))
    ch4 = replace_row(ch4, "MiniMax `H3-Image` `4K` 生图限时", (
        "|🟠 **MiniMax `H3-Image` `4K` 生图限时 `5` 折（**官方定价页横幅逐字「4K 生图限时 5 折」· 要求最终交付图片宽 × 高 ≥ 1660 万像素**）**"
        "| **`11/18 00:00`（北京 · 旧版逐字「即日起至 2026 年 11 月 18 日 00:00」· 已过 `29` 天）** "
        "| ⚪ **旧版已过期（`11/18 00:00` 到期）；现行版本是第二版（无截止日、`1660` 万像素门槛），见 `4.2`。 本行只记「旧版过期」。** 第二版第 `29` 天、页 **`287,045` 字节（`−45,982`；`www.minimaxi.com/pricing` 撤下 `MiniMax M4` 横幅与音乐模型段，`4K` 促销口径未变：`1660` `2` 处、`2026-11-18` `0` 命中、`4K` `14` 处、`5 折` `4` / `5折` `12`）**；**横幅撤 ≠ 折扣停**。 截止日不跨版本。 [附录 101](details.html) |"
    ))
    ch4 = replace_row(ch4, "Runway 平台 `Kling 4.0` 五折", (
        "|🟠 **Runway 平台 `Kling 4.0` 五折（**`promoBanners` 数组第三条 · 逐字 `25% off on every plan through November 30`**）**"
        "| **`11/30`（官方逐字 `through November 30` · 已过 `16` 天 `10` 小时 `12` 分）** "
        "| 🟠 **已过 `16` 天 `10` 小时 `12` 分仍挂（两次均 `1,339,039` 字节（`+80`、完整抓取、结尾 `</html>`）、数组仍 `3` 条、`Kling` `18` 处 / `November` `8` 处）。 `Kling` 过期第 `16` 天仍挂。 [附录 101](details.html) |"
    ))
    ch4 = replace_row(ch4, "Runway 企业版「最多", (
        "|🟠 **Runway 企业版「最多 `2` 个月用量免费」（**官方横幅逐字 `Enterprises get up to 2 months of usage free. Sign by 12/31.`**）**"
        "| **`12/31`（官方逐字 `Sign by 12/31`；`expiresAt 2027-01-01T05:00:00Z` ＝ 北京 `1/1 13:00` · 距今 `14` 天）** "
        "| 🟠 **生效中（距截止 `14` 天；`101` 期写 `21` 是自相矛盾，本期纠错第 `3` 条）。 可见文本里 `up to 2 months` `2` 处、`Sign by 12/31` `2` 处（原始 HTML 双份 `4`/`4`）；三个要件仍缺两个（`up to` 是上限、`terms` 页此前 `404`）**。 [附录 101](details.html) |"
    ))
    ch4 = replace_row(ch4, "免费档三个第三方模型", (
        "|🟠 **`Google Antigravity` 免费档三个第三方模型 `11/30` 移除（`Claude Sonnet 4.6` / `Claude Opus 4.6` / `GPT-OSS-120B`）**"
        "| **`11/30`（官方脚注逐字 `Will be removed on November 30, 2026.` · 已过 `17` 天，本期为执行后第 `12` 期读数）** "
        "| ⚪ **已执行（第 `12` 期读数）。 `/pricing` 连续第 `3` 期 `200`（`205,495` 字节同值、md5 变）：个人档 `data-tier=\"freeAndPlus\"`、`$0/month`、`Models included` 只 `1` 个 `Gemini 4 Hydrogen`、`Baseline agent quota refreshed weekly`；页头横幅 `Gemini 4 Neon and Orchestrator now in Google Antigravity`（`Read post` `1` 处），付费档仍列 `Neon` / `Carbon` / `Orchestrator` / `Claude 5.5`；`Will be removed` `0` 处** —— **三个第三方模型已不在页面**；**`ag_home` `229,536`（`+108`）**，首页字节不替代定价页。 [附录 101](details.html) |"
    ))
    ch4 = replace_row(ch4, "科研 / 安全 6 个月免费档", (
        "| 🟡 **`Google Antigravity` 科研 / 安全 6 个月免费档（**官方逐字 `for 6 months` · **本报告至今唯一一条「官方明写期限 + 明写条件」的免费额度**）** "
        "| **6 个月（官方逐字 `free of charge for 6 months` · 起点是获批日，非固定日历日）** "
        "| 🟡 **以申请通过为准（官方逐字 `free of charge for 6 months`，未给统一截止日）。 首页（`229,536`）与 `/pricing`（`205,495`）本期均 `200`、免费档仍 `1` 个模型；个人档 `$0/month` 与 `Models included: Gemini 4 Hydrogen` 均在，周配额只写 `Baseline agent quota refreshed weekly`。 [附录 101](details.html)** |"
    ))
    ch4 = replace_row(ch4, "微信小程序（云开发）送", (
        "|🟢 **微信小程序（云开发）送 `10` 亿 Token + `10` 万张生图（**聚合层逐字 · 限云开发内、需实名 · 生文 `hy4-flash`/`hy4`/`DeepSeek V4.1 Flash／1017`、生图 `hy-image-v3.5-preview`**）**"
        "| **`12/31`（聚合层逐字「到 `12月31日`」· 距今 `14` 天）** "
        "| 🟢 **生效中（`AIHOT` 羊毛页仍在，核实日仍为 `12/16`、未进 `41` 张 `12月17日核实` 名单）。 卡面本期列 `生文：hy4-flash、hy4、DeepSeek V4.1 Flash／1017`、`生图：hy-image-v3.5-preview`，`hy4-preview` `0` 命中 —— **模型清单换了，活动到 `12/31` 没变**。 [附录 101](details.html) |"
    ))
    ch4 = replace_row(ch4, "电信星辰 `MaaS` 领", (
        "|⚪ **电信星辰 `MaaS` 领 `10` 亿 Token（**`Xing4.1-Preview` · 每账号限领一次 · 电脑端核销**）**"
        "| **`12/15`（聚合层逐字「到 `12月15日`」· 已过 `2` 天）** "
        "| ⚪ **已结束（`12/15` 23:59 期满，已过 `2` 天）。 `AIHOT` `12/17` 页 `54` 项（`−1`）/ `¥810`（`+2`），卡册 `54` 张；`12/15` 三张到期卡已不在页。 `Xing4.1-Preview` 权重 `11/25` 已开放（`apache-2.0`、`59` 文件）、`20,031` 下载（`+121`）/ `1,297` 赞（`0`）；**官方 `MaaS` 页仍未核到**（第 `5` 期缺口）。 [附录 101](details.html) |"
    ))

    # 4.1 内联小改：老混元 / Q04
    for a, b in [
        ("Q04 连续第 `71` 期未决 · 高危窗口第 `62` 天", "Q04 连续第 `72` 期未决 · 高危窗口第 `63` 天"),
        ("六项关键词各 `0` 命中（第 `29` 期）", "六项关键词各 `0` 命中（第 `30` 期）"),
    ]:
        if a not in ch4:
            raise SystemExit("4.1 替换未命中: " + a[:80])
        ch4 = ch4.replace(a, b)

    # ---------- 整行改写：4.2 ----------
    ch4 = replace_row(ch4, "OpenAI `GPT-6.3 Astra` 发布", (
        "|🟡 **OpenAI `GPT-6.3 Astra` 发布（`Plus`/`Pro`/`Business`/`Edu`/`Enterprise`，**无 `Free`** · `1.05M` 上下文 · 原生音视频输入**）**"
        "| **无截止日（模型发布；无免费档配额）** "
        "| 🟡 **第 `6` 天。** 官方页 `609,066` 字节（`+11,294`）、整页 `Free` / `free` `0` 命中、`Plus` 原始 HTML `4` 处 / 可见文本 `2` 处、`Pro` `10` 处；可用性段仍只列五档；`3×` 只覆盖 `Plus`/`Pro`/`Business`；API `$8`/`$40` 未变；`openai.com/pricing` `891,654` 字节（`+15,647`，出现 `Skydive` `1` 处）。 `$200` 档 `2,650` 任务为聚合层口径，**未在一手页核到**。 [附录 101](details.html) |"
    ))
    ch4 = replace_row(ch4, "亚马逊 `Ergo` 开放权重", (
        "|🟢 **亚马逊 `Ergo` 开放权重（**`1.1T` 总参 / `55B` 激活 / `1M` 上下文 · `MXFP4` `626 GB` 起 · 自有许可可商用**）**"
        "| **无截止日（开放权重；三档精度同时公开）** "
        "| 🟢 **三仓 `63,730` / `8,026` / `7,704`（合计 `79,460`，`+7,198`）、`likes` `3,527`（`+55`）**。 **回补第 `5` 期三仓齐涨（`+5,038` / `+352` / `+1,808`）；另 `nvidia/Amazon-FMR-Ergo-NVFP4`（`created 12/12 03:48` 北京、`632.0B` / `659.8 GB`、`72` 下载（`+68`）/ `5` 赞（`0`）、`license other`）是量化派生、不计入三仓**；许可可商用，**`MaaS` 年营收超 `$20M` 须另签**。 [附录 101](details.html) |"
    ))
    ch4 = replace_row(ch4, "百度文心 `Unlimited-SVG` 开放权重", (
        "|🟢 **百度文心 `Unlimited-SVG` 开放权重（**约 `0.5B` 激活 · 图片转可编辑 `SVG` · `MIT` · 单分片 · 本地可跑**）**"
        "| **无截止日（开放权重，无活动期；建仓与更新时间只写在状态列）** "
        "| 🟢 **生效中（第 `13` 期）。 `downloads 47,014`（`+2,934`）/ `likes 3,459`（`+80`）、`20` 文件、`MIT`、单分片**；`lastModified` `12/16 07:41Z`（较 `101` 期 `03:39Z` 又更新）、`created 11/25 03:40Z`、`safetensors.total 3,336,106,240`、`usedStorage 13,357,741,436 B`。 **读数统一以落盘 JSON 为准**；**总参未读出，不写。** [附录 101](details.html) |"
    ))
    ch4 = replace_row(ch4, "智谱 `AutoClaw` 小红书分享活动", (
        "|🟢 **智谱 `AutoClaw` 小红书分享活动（**关注官方号 ＋ 发帖 · `10M` Tokens 档**）**"
        "| **未公布（按周发放）** "
        "| 🟢 **`M11W8` 第 `3` 天 `404`、`M11W9` 首日 `404`**；索引页 `72,494` 字节**六期同值**、列表仍只有 `M11W1`–`M11W4`。 **「连续三周缺席（`11/30`–`12/13`）」成立**；`M11W5` `404` 第 `26` 期。 [附录 101](details.html) |"
    ))
    ch4 = replace_row(ch4, "`OpenRouter` 免费档", (
        "|🟢 **`OpenRouter` 免费档（**官方 API 目录口径 · `472/16/13`**）**"
        "| 未公布（动态目录） "
        "| 🟢 **`472`（`−1`）：进 `1` / 出 `2` / 留 `470`；`max_price=0` `16`、`:free` `13`、`prompt=0` `17`、`:batch 89`、`:tee 13`（三格零价口径各 `−1`、`:batch`/`:tee` 平）**。 进 `meta/muse-ember-1.1`（`$0.07`/`$0.35`）；出 `meta/muse-ember-1.1:free` 与 `qwen/qwen3.8-flash-next`（`101` 期刚进）。 同抓次 `20` 条价目变动（`1214` 到 `$0.034`/`$0.46` 并删 `6` 段 `overrides`）。 [附录 101](details.html) |"
    ))
    ch4 = replace_row(ch4, "`OpenCode` 免费模型清单", (
        "|🟡 **`OpenCode` 免费模型清单（`Free models` 段 `11` 条）**"
        "| **未公布（`limited time` 均无结束日）** "
        "| 🟡 **`129,063` 字节（`+12,030`）、免费段 `11` 个唯一 `id`（不变）**。 `Free models` 文案改为 `DeepSeek V4.1 Flash 1214 Free is free on OpenCode for a limited time.`；新增付费 `deepseek-v4.1-flash-1214` / `-fast` / `-ultra-fast` 与 `Transcription` `7` + `Speech` `6` = `13` 个付费模型（官方逐字 `They aren't chat models, so they never appear in /models, and the free tier and Go don't include them.`）—— **免费段没有变**。 [附录 101](details.html) |"
    ))
    ch4 = replace_row(ch4, "百度开源 `ERNIE-5.5-Flash-Base`", (
        "|🟢 **百度开源 `ERNIE-5.5-Flash-Base`（**060 期首次登记 · `FP8` 与 `BF16` 双仓库 · `280B` 总参 / `14B` 激活 · `33.5T` tokens · `43` 层 · `128K` 训练上下文 / `1M` 推理上下文 · **未经中训练与后训练的 `Base` 权重**）**"
        "| **无结束日（`license:other` 自定义许可，无活动期）** "
        "| 🟢 **`060` 期首次登记。 本期主仓 `6,082`（**`−152`**）、`BF16` `3,414`（`−68`）、`likes` `319` + `51`（`370`，`0`）**。 **主仓连续第 `4` 期回算下调、`BF16` 本期同向下跌**；**基座权重面向训练者，不是「拿来就跑」的档**（避坑 `363`）。 [附录 101](details.html) |"
    ))
    ch4 = replace_row(ch4, "百度 `ERNIE-5.5-Flash-Preview` 开放权重", (
        "|🟢 **百度 `ERNIE-5.5-Flash-Preview` 开放权重（**`Apache-2.0` · `280B` 总参 / `14B` 激活 · `1M` 上下文 · `062` 期补登**）**"
        "| **无结束日（`Apache-2.0` 开放权重；建仓时点见状态列）** "
        "| 🟢 **三仓 `27,206` / `2,840` / `5,043`（合计 `35,089`，`+898`）、`likes` `446` + `29` + `26`（`501`，`+1`）**；`?author=baidu` 仍 `43` 仓。 `Apache-2.0`、主仓 `143` 文件。 **下载三仓齐涨、点赞主仓微增**。 [附录 101](details.html) |"
    ))
    ch4 = replace_row(ch4, "`AIHOT` 的「Token 羊毛」", (
        "|🟡 **`AIHOT` 的「Token 羊毛」免费额度聚合页（**第三方聚合层 · 逐项标注核实日**）**"
        "| **未公布（动态页面）** "
        "| 🟡 **`54` 项（`−1`）/ `¥810`（`+2`）/ 页 `185,455` / 卡册 `54`**。 **撤 `6`（`4` 张同名重算：`Rime` `¥335 → ¥336`、`Nace Drex` 两张与 `Zed` 各 `¥33 → ¥34`；真撤 `2` 张 `TRAE`：`Kuka-T` 与 `MiniMax M4` 卡）/ 新增 `5`（`4` 张重算 + `七牛云 Conatus 每天免费用 1 亿 Token`、`12月31日`、`12月17日核实`）**；`今天截止` `0` 张、`41` 张标 `12月17日核实`；`4` 张卡各 `+1` 而总额只 `+2`，**只引页面自报**（避坑 `442`）；「卡册」是登录用户的个人收藏、非全站计数（`433`）。 [附录 101](details.html) |"
    ))
    ch4 = replace_row(ch4, "`Google Antigravity` 个人免费档", (
        "|🟢 **`Google Antigravity` 个人免费档（**官方定价页逐字 `$0/month` · 本期模型数未读出**）**"
        "| **未公布（长期免费档）** "
        "| 🟢 **`/pricing` 连续第 `3` 期 `200`（`205,495` 字节同值、md5 变）：免费档 `$0/month`、`Models included` 只 `1` 个 `Gemini 4 Hydrogen`、`Baseline agent quota refreshed weekly`**；页头横幅 `Gemini 4 Neon and Orchestrator now in Google Antigravity`，付费档仍 `Neon`/`Carbon`/`Orchestrator`/`Claude 5.5`；`ag_home` `229,536`（`+108`），**首页字节不替代定价页读数**。 [附录 101](details.html) |"
    ))
    ch4 = replace_row(ch4, "`thinkingmachines/Inkling-2-Mini` 开放权重", (
        "|🟢 **`thinkingmachines/Inkling-2-Mini` 开放权重（**`26.4B` 总参 / `3.4B` 激活 · 预训练基座同期开放**）**"
        "| **无截止日（开放权重）** "
        "| 🟢 **`516,525`（`+16,960`）/ `4,567` 赞（`+50`）**；同族 `Inkling-2-Mini-Base` **`created 12/9 21:59Z`、`apache-2.0`、`7,124` 下载（`+1,341`）/ `510` 赞（`+52`）**，比聚合层报道早 `3` 天。 [附录 101](details.html) |"
    ))
    ch4 = replace_row(ch4, "腾讯混元 `Hy4 flash` 开放权重", (
        "|🟢 **腾讯混元 `Hy4 flash` 开放权重（**`220.25B` 实测 · 激活 `11.3B` + `0.43B` · `1M` · `Tencent Hy License 1.0`**）"
        "| **无截止日（权重永久开放；许可证 `§10` 有商用门槛，不是时间门槛）** "
        "| 🟢 **三仓 `32,039` / `5,268` / `3,969`（合计 `41,276`，`+1,375`）、`likes` `673`（`0`）**。 三仓齐涨、点赞全平。 许可 `Apache 2.0` 派生 + `§10`：对外 `MaaS` 过 `$50M` 或 `1` 亿 `MAU` 须另签。 [附录 101](details.html) |"
    ))
    ch4 = replace_row(ch4, "腾讯混元 `Hy4`（旗舰", (
        "|🟢 **腾讯混元 `Hy4`（旗舰 · 非 `flash`）开放权重（**`770B` 总参 / 激活 `49B` + 视觉 `1.23B` · `1M` · `78` 层 · `256` 路由专家取 `top-8` ＋ `1` 共享 · `Tencent Hy License`**）"
        "| **无截止日（权重永久开放；`license: other` → `Tencent Hy License`，须读 `LICENSE` 原文）** "
        "| 🟢 **（`075` 期补登）两仓 `Hy4` / `Hy4-base` 为 `13,702` / `2,575`（合计 `16,277`，`+726`）、`likes` `213`（`+1`）**。 **`BF16` 约 `1.5TB`、`FP8` 约 `770GB` —— 开放≠可本地跑**；量化走 `AngelSlim/Hy4-GGUF`。 [附录 101](details.html) |"
    ))
    ch4 = replace_row(ch4, "范式（`Phai`）`Phai-A1-35B-1M`", (
        "|🟢 **范式（`Phai`）`Phai-A1-35B-1M` 开放权重（**`35.1B` 全 `BF16` · `1M` · `Apache-2.0` · 底座 `Qwen3.6-35B-A3B`**）**"
        "| **无截止日（权重永久开放）** "
        "| 🟢 **（`073` 期补入）`Phai-A1` 本期未单独取；同门 `Phai-M1` `11,881`（`+181`）/ `18` 赞（`0`）** —— **下载小涨、点赞不动**；`M1` 是 `LTX-2.x Community License`，**同门两个许可不能互套**。 [附录 101](details.html) |"
    ))
    ch4 = replace_row(ch4, "阿里 `Qwen4-Max` 发布", (
        "|🟡 **阿里 `Qwen4-Max` 发布（**`2.4T` 主干 / 每 token 激活 `71B` + `328B` `N-Gram Embedding` · `1M` 上下文 · 原生视觉 · `$1.5` / `$4.5` 每百万 token**）**"
        "| **无截止日（付费旗舰；小尺寸 `Qwen4` 已开源 —— 型号与许可证见状态列）** "
        "| 🟡 **官方仓 `355,962`（`+24,092`）/ `10,258` 赞（`+289`）、`-FP8` `309,673`（`+78,123`）/ `1,128`（`+29`）、`unsloth` 的 `GGUF` `33,426,285`（`+1,567,891`，`limit=200` 打满）**。 **回补第 `5` 期三项齐涨；`GGUF` 合计 `95,950,168`（`+6,150,003`）破 `9,000` 万（`93.9×`）；另 `nvidia/Qwen4-35B-A3B-NVFP4`（`created 12/15 04:00` 北京、`39.9B` / `46.9 GB`、`505` 下载（`+498`）/ `147` 赞（`+89`））是量化派生、不计入。** [附录 101](details.html) |"
    ))
    ch4 = replace_row(ch4, "美团 `LongCat-2.5` 以 `MIT` 公开权重", (
        "|🟢 **美团 `LongCat-2.5` 以 `MIT` 公开权重（**`1.6T` 总参 / `48B` 激活 · `1M` 上下文 · 文本 + 图 + 视频 · `231` 个文件**）"
        "| **无截止日（开放权重，官方未给回收 / 下线日）** "
        "| 🟢 **已公开。 `downloads` `4,644`（**`−162`**）、`likes` `143`（`+1`）**。 **同门 `LongCat-2.0` 本期 `1,914`（**`−79`**）、`likes` `283`（`0`）—— 上期刚回正（`+20`），本期又转跌**；`083` 起定的规矩是「不解释、只记方向」。 [附录 101](details.html) |"
    ))
    ch4 = replace_row(ch4, "`MiniMax H3-Image` `4K` 五折 · 第二版", (
        "|🟠 **`MiniMax H3-Image` `4K` 五折 · 第二版（**新文案无截止日 · 新增「宽 × 高 ≥ `1660` 万像素」门槛**）**"
        "| **无截止日（新版文案整句删掉日期：`2026-11-18` / `截止` / `结束` 各 `0` 命中）** "
        "| 🟠 **第二版第 `29` 天仍在架。 `www.minimaxi.com/pricing` 本期 `287,045` 字节（`−45,982`，撤下 `MiniMax M4` 横幅与音乐模型段）：`1660` `2` 处、`2026-11-18` `0` 命中、`4K` `14` 处、`5 折` `4` 处 / `5折` `12` 处**。 **横幅撤 ≠ 折扣停；文案里没有任何日期 —— 不替它排日；字节不可跨页比**（避坑 `421`）。 [附录 101](details.html) |"
    ))
    ch4 = replace_row(ch4, "DeepSeek `V4.1-Flash-1214` 开放权重", (
        "|🟢 **DeepSeek `V4.1-Flash-1214` 开放权重（**`MIT` · `763.2B` 总参（`safetensors` 实算）· `1M` 上下文 · `85` 个文件 / `48` 分片**）**"
        "| **无截止日（开放权重；官方未给回收日）** "
        "| 🟢 **`HF` `created 2026-12-12T15:40:56Z`（早于发布 `1` 天 `20` 小时）、`lastModified 2026-12-14T15:00:11Z`、`mit`、`gated false`、`downloads 44,508`（`+22,490`）/ `likes 3,395`（`+478`）、`usedStorage 510,322,201,285 B`（约 `510.3 GB`）**。 `OpenRouter` 的 `deepseek/deepseek-v4.1-flash-1214` 平台价降到 `$0.034`/`$0.46`（缓存读 `$0.003 → $0.009`、`6` 段峰谷 `overrides` 已删）；官方 `deepseek-flash` 价不变（闲时 `$0.15`/`$0.6`、峰时 `$0.3`/`$1.2`，缓存命中 `$0.003`/`$0.006`）。 **权重与基准表见第一章第 `1` 条**。 [附录 101](details.html) |"
    ))
    ch4 = replace_row(ch4, "`XingChen-AGI` `Xing-VL2.0-Decision-20261215`", (
        "|🟢 **`XingChen-AGI` `Xing-VL2.0-Decision-20261215`（**`Qwen3.8-27B` 底座 · 图像多选决策模型 · `26.1B` 总参 · `Apache-2.0`**）**"
        "| **无截止日（开放权重；官方未给回收日）** "
        "| 🟢 **`created 2026-12-15T12:16:47Z`（北京 `12/15 20:16`，窗口内）、`lastModified 12/15 12:30Z`、`zero-shot-classification`、`48` 文件、`usedStorage 52,224,546,216 B`（约 `52.2 GB`）、`downloads 18`（`+18`）/ `likes 0`**。 "
        "README 自报 `Decision Index 0.3 Public Vision Suite` **`83.84`**（`12,210` 题 / `11` 个基准；`self-reported`，私有集另行评测）；**只做图像多选分类（`1–255` 个选项），不生成文本、坐标或检测框**。 "
        "**权重与边界见第一章第 `3` 条**。 [附录 101](details.html) |"
    ))
    ch4 = replace_row(ch4, "腾讯 `LIVoice-Simul-4B`", (
        "|🟢 **腾讯 `LIVoice-Simul-4B`（**流式同传 · `6.3B` · `audio-to-audio` · `gated: auto`**）**"
        "| **无截止日（开放权重；官方未给回收日）** "
        "| 🟢 **`created 2026-12-14T11:42:36Z`（北京 `12/14 19:42`，`100` 期窗口内漏登、本期补登）、`lastModified 12/17 09:22Z`、`BF16` `6,318,465,280` 参、`usedStorage 15,069,027,174 B`、`27` 文件、`audio-to-audio`、`gated: auto`、`downloads 47`（`+47`）/ `likes 12`（`+7`）**。 "
        "卡头 `license: apache-2.0`，基座标签含 `Qwen/Qwen3.5-4B` / `Qwen3-0.6B` / `Voxtral-Mini-4B-Realtime-2602`；**README 本期 `401`（gated 未申请），只记仓元数据、不引文案**。 [附录 101](details.html) |"
    ))

    # 补入 4.1 新行（表尾：电信星辰之后）
    lines = ch4.split("\n")
    hits = [i for i, l in enumerate(lines) if l.startswith("|") and "电信星辰 `MaaS` 领" in l.split("|")[1]]
    assert len(hits) == 1, hits
    lines.insert(hits[0] + 1, TB.NEW41)
    ch4 = "\n".join(lines)

    # 补入 4.2 新行（表尾）
    marker = "> **其余 `142` 条常驻权益本期无变化"
    idx = ch4.index(marker)
    assert ch4[:idx].endswith("|\n\n")
    ch4 = ch4[:idx - 1] + TB.NEW42 + "\n\n" + ch4[idx:]

    return ch4


def compute_diff(old_ch4, new_ch4):
    o41 = table_rows(section(old_ch4, "### 4.1 限时动作", "### 4.2 常驻权益本期变更"))
    n41 = table_rows(section(new_ch4, "### 4.1 限时动作", "### 4.2 常驻权益本期变更"))
    assert len(o41) == 71 and len(n41) == 72, (len(o41), len(n41))
    s41 = n41[:71]
    sub = num = same = 0
    changed_names = []
    for a, b in zip(o41, s41):
        if a == b:
            same += 1
        elif norm_digits(a) == norm_digits(b):
            num += 1
        else:
            sub += 1
            changed_names.append(a.split("|")[1][:26])
    o42 = table_rows(old_ch4[old_ch4.index("### 4.2 常驻权益本期变更"):])
    n42 = table_rows(new_ch4[new_ch4.index("### 4.2 常驻权益本期变更"):])
    assert len(o42) == 67 and len(n42) == 69, (len(o42), len(n42))
    s42 = n42[:67]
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
    base = datetime.date(2026, 12, 17)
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
        LEDGERONLY=str(total - 72 - 69),
    )

    def signed(n):
        return ("+%d" % n) if n > 0 else ("%d" % n if n < 0 else "0")

    tok["D_A"] = signed(int(tok["A"]) - 45)
    tok["D_B"] = signed(int(tok["B"]) - 0)
    tok["D_C"] = signed(int(tok["C"]) - 9)
    tok["D_D"] = signed(int(tok["D"]) - 220)
    tok["D_E"] = signed(int(tok["E"]) - 6)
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
    ch4 = ch4.replace("@@S42_REST@@", str(69 - dc["S42_SUB"] - 2))
    assert "@@" not in ch4, [x for x in re.findall(r"@@[A-Z0-9_]+@@", ch4)]

    foot = TB.FOOT
    tok = csv_tokens() if final else None
    if final:
        tok.update({k: str(dc[k]) for k in ("S41_SUB", "S41_NUM", "S41_SAME", "S42_SUB", "S42_NUM", "S42_SAME")})
        tok["S42_CHG"] = str(dc["S42_SUB"] + 2)
        tok["S42_REST"] = str(69 - dc["S42_SUB"] - 2)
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
