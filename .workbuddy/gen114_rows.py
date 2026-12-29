# -*- coding: utf-8 -*-
"""生成 b114_rows.py：113 期 4.1/4.2 全行跳期 + 本期实质改写行覆盖（114 期最终值）。"""
import io
import re
import sys

sys.path.insert(0, "C:/Users/lavie/WorkBuddy/automation-2026-09-14-00-49-15/.workbuddy")
import rowtools114 as T

r41o, r42o = T.load_rows()
r41 = [T.bump(r) for r in r41o]
r42 = [T.bump(r) for r in r42o]


def patch(rows, idx, pairs):
    s = rows[idx - 1]
    for old, new in pairs:
        assert s.count(old) == 1, (idx, old[:50], s.count(old))
        s = s.replace(old, new)
    rows[idx - 1] = s


def setrow(rows, idx, text):
    rows[idx - 1] = text


# ---------------- 4.1 整行覆盖 ----------------
setrow(r41, 1,
    "|⚪ **`Qoder` 国际版 / 国内版 `MiniMax M4` 每日限免（**活动 `12/8 01:00`–`12/12 24:00`（北京）· 每日专属额度内按 `0×` 计费、不消耗任何 `Credits` · 超额按限时 `8` 折 `0.16×` 续用**）**"
    "| **`12/12` 24:00（官方逐字「至 2026 年 12 月 12 日 24:00」· 已过 `16` 天 `18` 小时 `7` 分）** "
    "| ⚪ **已结束（`12/13 00:00` 收口，已过 `16` 天 `18` 小时 `7` 分）。 两版活动页 `302,085` / `292,881` 字节（同字节、`md5` 变 `9b74caaa` / `f759ba9a`，`.cn` 版同值 `b62b1218`、可见文本相同、未摘页）；`qoder_events` 仍 `404`（`117,404` 字节响应体）；每日额度 `00:00` 重置不结转、过期不能补领。 [附录 114](details.html) |")

setrow(r41, 2,
    "|🟢 **`fal` 上线阿里 `HappyWan`（**`Wan 3.0` 之后的新视频模型 · 单次最长 `45` 秒一致视频 / 最多 `70` 个参考 · 登录送 `2` 段 `480p` · 首 `7` 天 `5` 折**）**"
    "| **`12/21`（付费计划内额度领取截止，官方页逐字 `Everyone on a fal plan by December 21`、未给时刻 · 已过 `8` 天、文案未撤；`101` 期按旧文案 `December 14` 写）** "
    "| 🟢 **生效中（领取日已过、页未改，第 `8` 天）。 免费 `2` 段仍在页（第 `22` 次复核）；`250` 段 `720p` 文案 `by December 21` 未撤（`to use by January 31` 不变）、页 `530,934` 字节（`−2,609`、`md5` 变 `630cbfc1`、可见文本相同；`December 21` `4` / `January 31` `4` / `250` `12` / `480p` `7` / `Muse Video 2` `8` 处 全同）**。 `5` 折不是免费，额度不结转。 [附录 114](details.html) |")

setrow(r41, 3,
    "|⚪ **`Cognition Devin` 的 `SWE-2.1` 限免（**付费档 `Pro`/`Max`/`Teams` **无截止日** · 试用档已到期**）**"
    "| **`12/9` 15:59（仅试用档 · 已过 `21` 天 `2` 小时 `8` 分；付费档无截止日）** "
    "| ⚪ **试用档已收口（`12/8 23:59 PT` ＝ 北京 `12/9` 15:59）。 官方页仍写 `through December 8, 2026`（未改过去时）、`free with no end date` 仍 `6` 处、`no end date` 仍 `6` 处；页 `746,611` 字节（同字节、`md5` 变 `0d655f20`）、`GLM-5.4` 仍 `6` 处 / `MODEL_PROVIDER_ZAI` 仍 `31` 处。 `pricing` 页 `404` 第 `20` 期（`504,315` 字节响应体、`md5 6cefdd44`）；`changelog` 仍 `404`（`581,948`、`md5 494c0479`）。 [附录 114](details.html) |")

setrow(r41, 5,
    "|🟠 **腾讯混元 `Hy4 flash` · `WorkBuddy` 限时免费（**`220.25B` 实测总参（含 `64B` Engram）/ 激活 `11.3B` + `0.43B` / `1M` 上下文 · 官方口径「`11/30` 前」**）**"
    "| **`12/31`（官方公众号逐字「延期至 `12月31日`」· 距今 `2` 天）** "
    "| 🟢 **生效中（第 `50` 天）。 官方原文逐字「延期至 `12月31日`」，另附两条边界：图片/视频任务切模型照扣积分、每日额度分级触顶可耗积分**。 三仓 `28,588` / `3,291` / `3,999`（合计 `35,878`，`−383`）、`likes` `627` + `30` + `33`（`690`，`+1`）—— 三仓下载两跌一涨、`lastModified 12/23 12:35–12:38Z` 全平。 [附录 114](details.html) |")

setrow(r41, 9,
    "|🟠 **Runway 平台 `Kling 4.0` 五折（**`promoBanners` 数组第三条 · 逐字 `Kling 4.0 is 25% off on every plan through November 30.`**）**"
    "| **`11/30`（官方逐字 `through November 30` · 已过 `29` 天 `10` 小时 `12` 分）** "
    "| 🟠 **已到期但横幅仍在页（已过 `29` 天 `10` 小时 `12` 分）。** 第一份 `pricing` 完整（`1,510,266` 字节、`md5` 变 `b52469c3`、完整到 `</html>`、可见文本同）：`promoBanners` `1` 个数组 `3` 条，第三条 key `sanity:promo-banner-kling-4-discount`、`expiresAt 2026-12-01T05:00:00Z`（已过）；页内 `Kling` `21` / `Kling 4.0` `5` / `Kling 4.5` `5` / `Seedance` `22` / `25% off` `6`。** 第二份 `pricing2` 仅 `600,456` 字节（`−909,810`、无 `</html>` 结尾）为半截响应、整次作废**（避坑 `468`），本行只用第一份。 只写「横幅数据未摘、活动期已过」，不写「续期」。 [附录 114](details.html) |")

setrow(r41, 10,
    "|🟠 **Runway 企业版「最多 `2` 个月用量免费」（**官方横幅逐字 `Enterprises get up to 2 months of usage free. Sign by 12/31.`**）**"
    "| **`12/31`（官方逐字 `Sign by 12/31`；`expiresAt 2026-12-23T16:10:00Z` ＝ 北京 12 月 23 日 00:10 · 距今 `2` 天）** "
    "| 🟠 **横幅仍在页、`expiresAt` 已过 `6` 天（距原截止 `2` 天）。** 第一份完整件 `promoBanners` 第一条 key `sanity:b0c6d551…`、`allPages`、逐字 `Enterprises get up to 2 months of usage free. Sign by 12/31. [See terms](https://runway.com/code-terms/enterprise-bonus-terms)`、`expiresAt 2026-12-23T16:10:00Z`（`2 months` `2` 处 = desktop+mobile）；同批第二条为 `how-i-ai` 25% 邀请码、第三条为 `Kling 4.0`。 **`expiresAt` 已过但文案未撤、`terms` 页一手仍缺**。 [附录 114](details.html) |")

setrow(r41, 11,
    "|🔴 **`Runway` `Black Friday 44%`（**年付首年省 `44%` · 官方横幅逐字 `Black Friday: save 44% on your first year vs. a monthly plan. Ends Dec 1.`**）**"
    "| **`expiresAt 2026-12-02T08:00:00Z`（＝北京 `12/2 16:00`；文案日 `Ends Dec. 1.` · 已过 `27` 天 `23` 小时 `12` 分）** "
    "| 🔴 **已到期并被摘除（`expiresAt 12/2 08:00Z` ＝ 北京 `12/2 16:00`，已过 `27` 天 `23` 小时 `12` 分）。** 第一份 `pricing` 完整（`1,510,266` 字节、`md5 b52469c3`）：`Black Friday` 仍 `0` 命中、`promoBanners` 三条里无此条；`44%` `4` 处**全是 CSS 宽度 / 渐变**，**不是促销文案** —— **摘除是单向的，多期没有回来**（避坑 `481`）。 [附录 114](details.html) |")

setrow(r41, 60,
    "|🟠 **`Google Antigravity` 免费档三个第三方模型 `11/30` 移除（`Claude Sonnet 4.6` / `Claude Opus 4.6` / `GPT-OSS-120B`）**"
    "| **`11/30`（官方脚注逐字 `Will be removed on November 30, 2026.` · 已过 `29` 天，本期为执行后第 `25` 期读数）** "
    "| ⚪ **已执行（第 `25` 期读数）。 `/pricing` `311,663` 字节（`+15,358`、`md5` 变 `1ad53cfd`、完整、可见文本 diff 仅 `Buy Team Standard/Premium → Get Team Standard/Premium` 两词与新增 `Antigravity Mobile` 段）：个人档 `data-tier=freeAndPlus`、`$0/month`、`Models included` `2` 个（`Gemini Helium` + `Gemini Hydrogen`）、`Baseline agent quota refreshed weekly`；`Gemini Helium` `7` 处 / `Gemini Hydrogen` `7` 处 / `Models included` `6` 处；`Will be removed` `0` 处、`Gemini 4 Hydrogen` `0` 命中** —— **三个第三方模型已不在页面**；**`ag_home` 本期恢复 `247,048` 字节（`Gemini Helium` `3` / `$0/month` `1` / `Models included` `0`，首页无定价表）**，不能作旁证。 [附录 114](details.html) |")

setrow(r41, 61,
    "|🟡 **`Google Antigravity` 科研 / 安全 6 个月免费档（**官方逐字 `for 6 months` · **本报告至今唯一一条「官方明写期限 + 明写条件」的免费额度**）**"
    "| **6 个月（官方逐字 `free of charge for 6 months` · 起点是获批日，非固定日历日）** "
    "| 🟡 **以申请通过为准（官方逐字 `free of charge for 6 months`，未给统一截止日）。 `/pricing` `311,663` 字节（`+15,358`、`md5` 变 `1ad53cfd`、完整、可见文本新增移动端段）：免费档 `$0/month`、`Models included` `6` 处、`Gemini Helium` `7` / `Gemini Hydrogen` `7`、`Baseline agent quota refreshed weekly` 均复核成立；新增 `Antigravity Mobile` `6` 处（`Android` `14` / `iOS` `4` / `Google Play` `3` / `App Store` `2`），周配额仍无数字（第 `37` 期）；`ag_home` 本期恢复 `247,048` 字节。 [附录 114](details.html)** |")

setrow(r41, 70,
    "|🟢 **微信小程序（云开发）送 `10` 亿 Token + `10` 万张生图（**聚合层逐字 · 限云开发内、需实名 · 生文 `hy4-flash`/`hy4`/`DeepSeek V4.1 Flash／1017`、生图 `hy-image-v3.5-preview`**）**"
    "| **`12/31`（聚合层逐字「到 `12月31日`」· 距今 `2` 天）** "
    "| 🟢 **生效中（`AIHOT` 羊毛页仍在，核实日 `12/29`）。 页 `54` 项（`0`）/ `¥703`（`0`）；卡面列 `生文：hy4-flash、hy4、DeepSeek V4.1 Flash／1017`、`生图：hy-image-v3.5-preview`，`hy4-preview` `0` 命中 —— **模型清单未变，活动到 `12/31` 没变**。 [附录 114](details.html) |")

setrow(r41, 71,
    "|⚪ **电信星辰 `MaaS` 领 `10` 亿 Token（**`Xing4.1-Preview` · 每账号限领一次 · 电脑端核销**）**"
    "| **`12/15`（聚合层逐字「到 `12月15日`」· 已过 `15` 天）** "
    "| ⚪ **已结束（`12/15` 23:59 期满，已过 `15` 天）。 `AIHOT` `12/29` 页 `54` 项（`0`）/ `¥703`（`0`），卡册 `54` 张；`12/15` 三张到期卡仍不在页。 `Xing4.1-Preview` 权重 `11/25` 已开放（`apache-2.0`、`59` 文件）、`10,982` 下载（`−1,140`）/ `1,285` 赞（`0`）；**官方 `MaaS` 页仍未核到**（第 `18` 期缺口）。 「中国电信星辰免费领 `1` 亿 Token」是另一张新卡、无 `validThrough`，不与本行合并。 [附录 114](details.html) |")

setrow(r41, 73,
    "|🟢 **`OpenAI` `Skydive` 假期促销（**`ChatGPT Plus`（EEA / 英国 / 瑞士以外）· `ChatGPT Business` 标准席 · 每周最多 `60` 分钟 `Default` 速度 · 自动灰度**）**"
    "| **`2027-01-02 10:00 PT`（官方帮助中心逐字 `until January 2, 2027, at 10 a.m. PT` ＝ 北京 `1/3 02:00` · 距今 `5` 天）** "
    "| 🟢 **生效中（`60` 分钟/周、`Default` 速度，促销期至 `2027-01-02 10:00 PT`；第 `11` 天条款未改）。 `ChatGPT Plus`（EEA / 英国 / 瑞士以外）与 `ChatGPT Business` 标准席自动获得，`don't need to sign up, make a purchase, or click the offer`；`Pro 100 / 200 / 500` 与 `Business Premium` 本来就有；未升级者到期失去访问、剩余分钟不保留；`macOS 26` 或更高 / Windows。 帮助页 `115,806`（`+1`、`md5` 变 `de28fbb3`；`January 2, 2027` `2` / `10 a.m. PT` `2` / `automatically` `4` / `60 minutes` `2`）、促销页 `75,636`（`+55`、`md5 8d159eb0`，可见文本 diff 仅 `Updated: 8 days ago → 15 hours ago`；`January 2, 2027` `4` / `10 a.m. PT` `4` / `automatically` `2`）、产品页 `431,146`（`−89`、`md5 c016249e`）；`pricing` `864,789`（`+89`、`md5 3cff6248`、`Free` `2` / `Skydive` `2` / `free` `9`）、`openai_index_astra` `583,859`（`−215`、`md5 62b53ff8`）**。 [附录 114](details.html) |")

setrow(r41, 74,
    "|🟢 **`Anthropic` 假期用量翻倍（**合格 `Pro` / `Max` / `Ultra` / `Team` 与按席位 `Enterprise` · `up to twice the usage` · 另送一次可存限额重置**）**"
    "| **`2027-01-03 16:00 PT`（官方逐字 `until January 3 at 4 p.m. PT` ＝ 北京 `1/4 08:00` · 距今 `6` 天）** "
    "| 🟢 **生效中（首记 · 第 `7` 天）；仅合格付费档、`Free` 不在名单。** 官方逐字 `up to twice the usage on eligible Pro, Max, Ultra, Team, and seat-based Enterprise plans from today (December 21) until January 3 at 4 p.m. PT`；账号 / 组织在 `December 21 at 10 a.m. PT` 前创建即自动获得、无需报名；`most users … will also get one free banked reset … to be used by December 24 at 11:59 p.m. PT`；`Max` `1` 张 / `Ultra` `2` 张 `guest passes`、订阅满 `31` 天、仅网页付费、EU / UK 等不可用。 定价页 `1,490,893`（同字节、`md5` 变 `929acfdb`；`Opus 5.6` / `Sonnet 5.6` 各 `3`、`Free` `46` 同）、新闻页 `349,867`（`−43`、`md5` 变 `ff4e9921`、日期 `December 29, 2026`）、`opus56` 页 `554,476`（同字节、`md5` 变 `e42fc7eb`）、`anthropic_engineering` `349,120`（`−43`、`md5 4b62015a`）。 **这是付费档权益、不是免费额度**（避坑 `462`）。 [附录 114](details.html) |")

setrow(r41, 75,
    "|🟢 **`火山引擎`（方舟）`Seedance 2.6 flash` 限时优惠（**所有分辨率按刊例价 `8` 折计费 · 以 `480p` 为例最低约 `0.24` 元 / 秒 · 页面时间戳 `2026.12.29 11:13:42`**）**"
    "| **`1/14` 24:00（个人档 · UTC+8；官方逐字「个人用户：2026 年 12 月 22 日 21:00 至 2027 年 1 月 14 日 24:00」· 企业档至 2027 年 1 月 31 日 24:00 · 距今 `16` 天）** "
    "| 🟢 **生效中（首记 · 第 `7` 天）。** 官方逐字 `Seedance 2.6 flash 开启限时优惠活动，所有分辨率均按刊例价 8 折计费。以 480p 为例，最低降至约 0.24 元 / 秒。`；页面逐字 `活动时间（采用 UTC+8 时区）：企业用户：2026 年 12 月 22 日 21:00 至 2027 年 1 月 31 日 24:00。个人用户：2026 年 12 月 22 日 21:00 至 2027 年 1 月 14 日 24:00。`；页 `1,955,762` 字节（`−185`、`md5` 变 `efb9a190` / `4a321b3d`，与免费页同字节不同 `md5`），可见文本 diff 仅页面时间戳 `2026.12.28 19:23:35 → 2026.12.29 11:13:42` 与 `XX 元/次 → ** 元/次` 占位符；页内 `8折` `12` 处、`2027 年 1 月 14 日` `2` 处。 **这是限时折扣、不是免费额度**（避坑 `441`）。 [附录 114](details.html) |")

setrow(r41, 76,
    "|🟢 **腾讯混元 `Hy4.1 flash` · `WorkBuddy` 限时免费（**`220.26B` 实测总参（`safetensors`）· 与开源同日上线 · 媒体口径「限免至 `2027-01-31`」**）**"
    "| **`1/31`（`IT之家` `12/24 14:44` 逐字「限时免费至 2027 年 1 月 31 日」· 距今 `33` 天、截止日 `1/31`）** "
    "| 🟢 **生效中（首记 · 第 `6` 天）。** `IT之家` `12/24 14:44`（转述「腾讯 Workbuddy 公众号」）逐字「Workbuddy 已首发接入，限时免费至 2027 年 1 月 31 日」；同日 `12:49` 稿写「已接入 WorkBuddy（IT之家注：限免至 2027 年 1 月 31 日）」。 **媒体口径、未取到 WorkBuddy 官方页**；同稿称自动电脑操作能力已在 WorkBuddy 正式上线、OSWorld 2.1 成功率 `74.9%`（官方自报）。 `sf_models` `546,404`（`+766`、`md5 e3b27426`，旧 API Key 失效公告补为「`2027 年 1 月 1 日 0 点失效`」）；`HF` 两仓 `7,959` / `549` 与 `4,322` / `63`（合计 `12,281` / `612`）。 [附录 114](details.html) |")

# ---------------- 4.1 定点改写 ----------------
patch(r41, 7, [
    ("`OpenRouter` 全量 `496` 条内", "`OpenRouter` 全量 `491` 条内"),
    ("三仓 `29,503` / `2,956` / `6,310`（合计 `38,769`，`−887`）、`likes` `415` + `21` + `17`（`453`，`0`）",
     "三仓 `28,354` / `2,762` / `6,266`（合计 `37,382`，`−763`）、`likes` `412` + `21` + `17`（`450`，`−3`）"),
])

patch(r41, 72, [
    ("`AIHOT` `12/17` 新卡 `七牛云 Conatus 每天免费用 1 亿 Token`，`12月17日核实`、`到 12月31日`",
     "`AIHOT` 卡 `七牛云 Conatus 每天免费用 1 亿 Token`，本期核实日 `12/29`、`到 12月31日`"),
])

# ---------------- 4.2 整行覆盖 ----------------
setrow(r42, 16,
    "|🟢 **`OpenRouter` 免费档（**官方 API 目录口径 · `491/17/14/18`**）**| 未公布（动态目录） | 🟢 **`491`（`−5`）：进 `0` / 出 `5` / 留 `491`；`max_price=0` `17`、`:free` `14`、`prompt=0` `18`、`:batch` `94 → 93`、`:tee` `27`。** 出的 `5` 条 `expiration_date` 全为 `2026-12-28`（到期下架）：`anthropic/claude-opus-4.1:batch`、`google/gemini-2.5-pro-preview`、`google/gemini-3-pro-image-preview`、`google/gemini-3.1-flash-image-preview`、`google/gemini-3.1-flash-lite-preview`；**零价 `18` 与 `:free 14` 逐条不变（`zero diff` / `free diff` 均空）**；同抓次 `pricing` 字典 `9` 行变动（`8` 行数字 ＋ `1` 行仅字段 `meta/muse-wonder` 新增 `web_search $0.0025`）：`deepseek-v4.1-flash-1214` 输入 `$0.02 → $0.015`（`−25.0%`）/ 输出 `$0.10 → $0.06`（`−40.0%`）/ 缓存 `$0.018 → $0.0003`（`−98.3%`）、`1214:batch` 输入 `$0.024 → $0.038`（`+58.3%`）/ 输出 `$0.143 → $0.135`（`−5.6%`）/ 缓存 `$0.001 → $0.002`（`+100.0%`）、`qwen3-235b-a22b-2507` 输入 `$0.14 → $0.09`（`−35.7%`）/ 输出 `$0.8 → $0.55`（`−31.2%`）/ 缓存 `$0.05 →` 删除、`qwen3-coder-30b-a3b-instruct` 输入 `$0.15 → $0.07`（`−53.3%`）/ 输出 `$0.6 → $0.28`（`−53.3%`）、`dolphin-mistral-24b-venice-edition` 输入 `$0.20 → $0.10` / 输出 `$0.90 → $0.45`、`gemma-4-31b-it` 三项 `−47%` 上下、`inkling-2-small` 输入 `$0.15 → $0.19`（`+26.7%`）/ 输出 `$0.5 → $1.5`（`+200.0%`）/ 缓存删除，别名 `~deepseek-flash-latest` 随主行；另 `9` 处非价格字段（`1214` 与别名 `max_completion_tokens 943,718 → 393,216`、`qwen3-235b` `235,929 → 16,384`、`step-5` 上下文 `1,000,000 → 1,048,576` / 最大输出 `64,000 → 943,718`、`inkling-2-small` 上下文 `1,048,576 → 262,144` / 最大输出 `943,718 → 40,960`、`muse-wonder` 与 `qwen3-coder-30b` 的 `is_moderated` 互转）；全量 `alias` `29`、`is_open_weight` `200` 持平，`expiration_date` `26 → 21`（`−5`）、`is_moderated` `143 → 142`；`:free 14` 名单未动。 [附录 114](details.html) |")

setrow(r42, 21,
    "|🟡 **`OpenCode` 免费模型清单（`Free models` 段 `10` 条）**| **未公布（`limited time` 均无结束日）** | 🟡 **`136,479` 字节（`+777`、`md5` 变 `f2815e69`）**、免费段 `10` 个唯一 `id` 与 `113` 期逐条不变（`hy4-flash-free` 等 `10` 条）。 原始 HTML `-free` `11` 处、`limited time` `15` 处、`Free models` `4` 处、`claude-opus-5-6` / `claude-sonnet-5-6` 各 `1` 处 全同。 可见文本 diff 新增两条**付费**条目 `SubQ Savant 1.5`（`subq-savant-1.5`，`$0.10` / `$0.50` / `$0.01`）与 `SubQ Savant 1.4`（`$0.10` / `$0.50` / `$0.01`），附数据说明「不用于模型训练，留存 `30` 天」——**进的是付费清单、不是免费池**。 [附录 114](details.html) |")

setrow(r42, 37,
    "|🟡 **`AIHOT` 的「Token 羊毛」免费额度聚合页（**第三方聚合层 · 逐项标注核实日**）**| 未公布（动态页面） | 🟡 **`54` 项（`0`）/ `¥703`（`0`）/ 页 `198,525`（`+1,069`、`md5 0927d0b9`）/ 卡册 `54`**。 描述改为「截至12月29日，共 54 项免费大模型额度（可折算 ¥703），其中 32 项能通过 API 调用」；**集合比对 `113`/`114` 的 `Offer`：`in` `0`、`out` `0`（逐条不变）**；核实日 `12/29` `40` 张（字符串 `40` 次）、`12/28` `8` 张、`12/27` `2` 张，其余 `4` 张（`12/24` / `12/25` / `12/11` / `12/5` 各 `1`）；`dateModified 2026-12-29T04:41:00.054Z`；**只引页面自报折算，不配平**。 [附录 114](details.html)  |")

setrow(r42, 39,
    "|🟢 **`Google Antigravity` 个人免费档（**官方定价页逐字 `$0/month` · 免费档 `Models included` `2` 个模型**）**| 未公布（长期免费档） | 🟢 **已复核（`/pricing` `311,663` 字节、`+15,358`、`md5` 变 `1ad53cfd`、完整）：`$0/month` `1` 处、`Models included` `6` 处、`Gemini Helium` `7` / `Gemini Hydrogen` `7`、`Baseline agent quota refreshed weekly` `1`、`$19.99` `1`、`freeAndPlus` `1`；可见文本 diff 仅 `Buy Team … → Get Team …` 两词与新增 `Antigravity Mobile` 段（`Android` `14` / `iOS` `4` / `Google Play` `3` / `App Store` `2`）；`Gemini 4 Hydrogen` `0`、`Will be removed` `0`**；**`ag_home` 本期恢复 `247,048` 字节（`Gemini Helium` `3` / `$0/month` `1`）**。 **周配额仍无数字（第 `37` 期）。** [附录 114](details.html)  |")

setrow(r42, 78,
    "|🟢 **`NVIDIA` `Nemotron-Labs-Dory2.0-4B` 开放权重（**`4B` 级 · 四仓 `BF16` / `NVFP4` / `GGUF` / `NVFP4-GGUF` · `license: other` · `108` 期首见**）**| **无截止日（开放权重；`license: other` 须读原文）** | 🟢 **生效中（第 `8` 期）。** 三仓详情（本期重取）：`…-GGUF` `148,800` / `565` 赞（`+26,361` / `+82`；`created 12/22 16:14:25Z`、`lastModified 12/28 19:37:49Z`、`13` 文件、`license other`）；`…-NVFP4` `3,765` / `132` 赞（`+551` / `+42`；`created 12/20 00:57:35Z`、`lastModified 12/28 19:39:56Z`、`22` 文件）；`…-BF16` `8,549` / `390` 赞（`+1,526` / `+57`；`created 12/20 00:56:37Z`、`lastModified 12/28 19:39:54Z`、`21` 文件）；三仓合计 `161,114` / `1,087`（`+28,438` / `+181`）。 **本期新增第 `4` 仓 `…-NVFP4-GGUF`**（`created 12/28 18:57:24Z`、`lastModified 12/28 19:18:10Z`、`0` 下载 / `3` 赞、`13` 文件、`license other`）；四仓合计 `161,114` / `1,090`；**`?author=nvidia` 列表点赞 `541` / `118` / `373` / `3` 分别滞后 `24` / `14` / `17` / `0`（下载已相等）**。 [附录 114](details.html)  |")

setrow(r42, 79,
    "|🟢 **腾讯混元 `Hy4.1 flash` 开放权重（**`220.26B` 实测总参（`safetensors`）/ `INT4` 量化 `91.74B` · `151` 个文件 · `1M` 上下文（`OpenRouter`）· `Tencent Hy License`**）**| **无截止日（开放权重；`license: other` → `tencent-hy-license`，须读 `LICENSE` 原文）** | 🟢 **生效中（首记 · 第 `6` 天）。** `HF` 两仓：`tencent/Hy4.1-flash`（`created 12/22 12:27:47Z`、`lastModified 12/24 08:06:30Z`（**本期未变**）、`downloads 7,959` / `likes 549`（`+1,639` / `+60`；详情口径；`?author=tencent` 列表 `7,959` / `548` 下载追平、点赞滞后 `1`）、`151` 文件、`safetensors.total 220,257,630,765`、`image-text-to-text`、`gated false`）；`tencent/Hy4.1-flash-INT4`（`created 12/22 12:28:13Z`、`lastModified 12/24 08:06:46Z`、`4,322` / `63`（`+414` / `+11`）、`151` 文件、`91,736,046,125`）；两仓合计 `12,281` / `612`（`+2,053` / `+71`）。 `OpenRouter` `tencent/hy4.1-flash` `$0.035` / `$0.1405`、`1M`、`is_open_weight true` 未动。 [附录 114](details.html) |")

setrow(r42, 80,
    "|🟢 **智谱 `zai-org/GLM-5.4` 开放权重（**首个 `Loop Transformer` 旗舰 · `GlmLoopForConditionalGeneration` / `model_type glm_loop` · `292` 文件 / `282` 分片 · `mxfp8` · `arXiv 2602.15763`**）| **无截止日（开放权重；`license: other` 须读原文）** | 🟢 **生效中（首记 · 第 `6` 天）。 主仓 `downloads 16,497`（`+2,373`）/ `likes 1,255`（`+126`）、`created 12/1 12:44:53Z`、`lastModified 12/23 15:32:13Z`、`753,985,860,610`、`gated false`；`BF16` `20,224`（`+1,968`）/ `187`（`+56`）、`FP8` `8,216`（`+1,833`）/ `28`（`+3`），三仓合计 `44,937` / `1,470`（`+6,174` / `+185`）；`?author=zai` `30` 条、主仓列表 `16,497` / `1,191`、`BF16` `150`、`FP8` `27`、`?search=GLM-5.4` `30` 条（社区 `27` 条，首位 `AtomicChat/…Uncensored-GSQ-RCO-GGUF` `71,260` / `295`）；`OpenRouter` `$1.4` / `$4.4`、`1M`；`Devin` 已上 `GLM-5.4` High/Low/Max。 [附录 114](details.html) |")

# ---------------- 4.2 定点改写 ----------------
patch(r42, 1, [
    ("发布页 `584,074` 字节（`+27`）", "发布页 `583,859` 字节（`−215`）"),
    ("`openai.com/pricing` `864,700` 字节（同字节、`md5 d320ef2f`，`Free` `2` 处、`Skydive` `2` 处、`free` `9` 处）",
     "`openai.com/pricing` `864,789` 字节（`+89`、`md5 3cff6248`，`Free` `2` 处、`Skydive` `2` 处、`free` `9` 处）"),
])

patch(r42, 2, [
    ("本期 `?author=PHANES-AI` 取回 `5` 仓：`TouchAnything-v2` `0` / `6` 赞（`0`）、`TouchWAM-Pretrain` `200`（`+11`）/ `12` 赞（`0`）、`TouchWAM-DexJoCo-VA` `151` / `4`、`TouchWAM-HandsOn` `107` / `2`、`TouchWAM-UniVTAC` `0` / `3`；",
     "本期 `?author=PHANES-AI` 取回 `6` 仓：`TouchAnything-v2` `0` / `6` 赞（`0`）、`TouchWAM-Pretrain` `209`（`+9`）/ `12` 赞（`0`）、`TouchWAM-DexJoCo-VA` `155` / `4`、`TouchWAM-HandsOn` `111` / `2`、`TouchWAM-UniVTAC` `0` / `3`、`TouchWAM-Bench2Dex` `0` / `0`（新仓）；"),
])

patch(r42, 4, [
    ("`md5` 变 `0f0ae6d8`", "`md5` 变 `0d655f20`"),
])

patch(r42, 5, [
    ("三仓 `91,157` / `10,732` / `9,117`（合计 `111,006`，`+1,541`）、`likes` `3,459` + `157` + `46`（`3,662`，`+2`）**。 **回补第 `18` 期三仓续涨（`+1,340` / `+134` / `+67`），`likes` 仅主仓 `+2`；另 `nvidia/Amazon-FMR-Ergo-NVFP4`（`1,095`（`+85`）/ `10` 赞（`0`）、`46` 文件、`632,030,853,888`、`license other`）",
     "三仓 `92,935` / `10,881` / `9,198`（合计 `113,014`，`+2,008`）、`likes` `3,464` + `157` + `46`（`3,667`，`+5`）**。 **三仓续涨（`+1,778` / `+149` / `+81`），`likes` 主仓 `+5`；另 `nvidia/Amazon-FMR-Ergo-NVFP4`（`1,157`（`+62`）/ `10` 赞（`0`）、`46` 文件、`632,030,853,888`、`license other`）"),
])

patch(r42, 9, [
    ("`downloads 72,180`（`+2,112`）/ `likes 3,653`（`+5`）", "`downloads 74,096`（`+1,916`）/ `likes 3,666`（`+13`）"),
])

patch(r42, 10, [
    ("索引页 `72,494` 字节**十六期同值、`md5` 同值 `311eb250`**", "索引页 `72,494` 字节**十七期同值、`md5` 变 `1bec256a`**"),
    ("（`11/23`–`12/28`，按 `M11W9` = `12/21`–`12/27` 反推）", "（`11/23`–`12/29`，按 `M11W9` = `12/21`–`12/27` 反推）"),
])

patch(r42, 33, [
    ("本期主仓 `5,400`（`0`，**连续第 `14` 期下调后止跌**）、`BF16` `3,281`（`−15`）、`likes` `304` + `48`（`352`，`0`）**。 **`BF16` 续跌 `−15`、主仓与点赞持平**；",
     "本期主仓 `5,418`（`+18`）、`BF16` `3,288`（`+7`）、`likes` `304` + `48`（`352`，`0`）**。 **主仓与 `BF16` 双回涨、点赞持平**；"),
])

patch(r42, 34, [
    ("三仓 `29,022` / `2,840` / `6,283`（合计 `38,145`，`−624`）、`likes` `412` + `21` + `17`（`450`，`−3`）**；`?author=baidu` 仍 `43` 仓。 `Apache-2.0`、主仓 `143` 文件。 **三仓同跌、`likes` 主仓 `−1` / `BF16` `−1` / `FP8` `−1`**。",
     "三仓 `28,354` / `2,762` / `6,266`（合计 `37,382`，`−763`）、`likes` `412` + `21` + `17`（`450`，`0`）**；`?author=baidu` 仍 `43` 仓。 `Apache-2.0`、主仓 `143` 文件。 **三仓续跌（`−668` / `−78` / `−17`）、`likes` 三项全平**。"),
])

patch(r42, 46, [
    ("`504,310`（`0`）/ `4,997` 赞（`+56`，详情口径；`?author=tmlab` 列表 `4,997` 与详情同值）",
     "`484,567`（`−19,743`）/ `5,052` 赞（`+55`，详情口径；`?author=tmlab` 列表 `5,052`）"),
    ("`17,248` 下载（`0`）/ `702` 赞（`0`，详情口径；列表 `702`）",
     "`17,795` 下载（`+547`）/ `705` 赞（`+3`，详情口径；列表 `705`）"),
])

patch(r42, 50, [
    ("三仓 `28,867` / `3,414` / `3,980`（合计 `36,261`，`0`）、`likes` `627` + `29` + `33`（`689`，`0`）**。 **三仓下载、点赞全平；全族五仓合计 `53,384`（`0`）、likes `909`（`+1`）；三仓 `lastModified 12/23 12:35–12:38Z` 未动**。",
     "三仓 `28,588` / `3,291` / `3,999`（合计 `35,878`，`−383`）、`likes` `627` + `30` + `33`（`690`，`+1`）**。 **三仓下载两跌一涨、likes `+1`；全族五仓合计 `53,084`（`−300`）、likes `911`（`+2`）；三仓 `lastModified 12/23 12:35–12:38Z` 未动**。"),
])

patch(r42, 51, [
    ("两仓 `Hy4` / `Hy4-base` 为 `15,313` / `1,810`（合计 `17,123`，`0`）、`likes` `206` + `14`（`220`，`+1`）**。 **`Hy4` 点赞 `205 → 206`（`+1`）；",
     "两仓 `Hy4` / `Hy4-base` 为 `15,421` / `1,785`（合计 `17,206`，`+83`）、`likes` `207` + `14`（`221`，`+1`）**。 **`Hy4` 下载 `+108` / 点赞 `+1`；"),
])

patch(r42, 52, [
    ("`Phai-M1` `17,349`（`+2,801`）/ `20` 赞（`0`）", "`Phai-M1` `17,340`（`+52`）/ `20` 赞（`0`）"),
])

patch(r42, 55, [
    ("小尺寸 `Qwen4` 官方仓 `567,520`（`0`）/ `12,041` 赞（`+141`）、`-FP8` `531,937`（`0`）/ `1,159`（`+3`）、`unsloth` 的 `GGUF` `46,486,217`（`0`）/ `4,971`（`+72`，`limit=200` 打满）**。 **回补第 `18` 期三项点赞齐涨、下载全平；`GGUF` 合计 `146,988,594`（`+103,114`、`81.89×`、进 `16` / 出 `16` / 留 `184`、留榜下载全平，增量全在进出榜）；进榜首位 `aimeri/Qwen4-35B-A3B-heretic-uncensored-GGUF` `196,592`、出榜首位 `tanarchy/…Uncensored-GSQ-RCO-GGUF` `104,910`；另 `nvidia/Qwen4-35B-A3B-NVFP4`（`19,945` 下载 / `498` 赞、`27` 文件、`39,858,509,681`）是量化派生、不计入**；`?author=Qwen` 列表 `567,520` / `12,022`。",
     "小尺寸 `Qwen4` 官方仓 `582,664`（`+15,144`）/ `12,202` 赞（`+161`）、`-FP8` `539,940`（`+8,003`）/ `1,181`（`+22`）、`unsloth` 的 `GGUF` `47,589,146`（`+1,102,929`）/ `5,114`（`+143`，`limit=200` 打满）**。 **三项齐涨；`GGUF` 合计 `151,580,506`（`+4,591,912`、`81.675×`、进 `23` / 出 `23` / 留 `177`、留榜增量 `4,446,217`）；进榜首位 `bartowski/ukisai_Swift-Qwen4-35B-A3B-GGUF`（`+151,880`）、出榜首位 `mradermacher/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x-GGUF`（`−76,056`）；另 `nvidia/Qwen4-35B-A3B-NVFP4`（`20,683` 下载 / `512` 赞、`27` 文件、`39,858,509,681`）是量化派生、不计入**；`?author=Qwen` 列表 `582,664` / `12,115`。"),
])

patch(r42, 56, [
    ("`downloads` `4,060`（`0`）、`likes` `143`（`0`）**。 **同门 `LongCat-2.0` 本期 `1,896`（`+29`）、`likes` `282`（`0`）**",
     "`downloads` `4,132`（`+72`）、`likes` `143`（`0`）**。 **同门 `LongCat-2.0` 本期 `1,896`（`0`）、`likes` `282`（`0`）**"),
])

patch(r42, 60, [
    ("本期目录净增 `6` 条，`GPT-6.2` 系列既不进也不出", "本期目录净减 `5` 条，`GPT-6.2` 系列既不进也不出"),
])

patch(r42, 63, [
    ("`md5` 同值 `71c887ff`", "`md5` 变 `ecfa21a6`"),
])

patch(r42, 64, [
    ("`ling-3.2-flash` `$0.30/$0.90`、`ling-3.1-flash` `$0.075/$0.225`）；**本期免费池的进出全是别家，`Ling` 没动**（`110` 期条数与名单写错，第五章第 `2` 条）。",
     "`ling-3.2-flash` `$0.30/$0.90` 且 `expiration_date 2027-01-04`、`ling-3.1-flash` `$0.40/$1.20` 缓存 `$0.08`）；**本期免费池进出 `0` / `0`，`Ling` 四条逐项未动**；`ling-3.2-flash` 的 `expiration_date` 到期后是否下架留待下期。"),
])

patch(r42, 65, [
    ("`downloads 235,891`（`0`）/ `likes 5,366`（`+102`）", "`downloads 246,100`（`+10,209`）/ `likes 5,489`（`+123`）"),
    ("`?author=deepseek` 列表追平下载 `235,891` / `5,347`（点赞滞后 `19`）。 `OpenRouter` 的 `1214` **主行 `$0.02` / `$0.10` / `$0.018` 未动**；`1214:batch` 输入 `$0.020 → $0.024`（`+20.0%`）/ 输出 `$0.115 → $0.143`（`+24.3%`）；`1214` 与 `1214:batch` `top_provider.max_completion_tokens` 仍 `943,718`；官方 `deepseek` 价目页 `29,632` 字节（同字节、`md5` 同值 `bfe01090`）。",
     "`?author=deepseek` 列表 `246,100` / `5,452`（点赞滞后 `37`）。 `OpenRouter` 的 `1214` **主行三项同降：输入 `$0.02 → $0.015`（`−25.0%`）、输出 `$0.10 → $0.06`（`−40.0%`）、缓存 `$0.018 → $0.0003`（`−98.3%`）**；`1214:batch` 输入 `$0.024 → $0.038`（`+58.3%`）、输出 `$0.143 → $0.135`（`−5.6%`）、缓存 `$0.001 → $0.002`（`+100.0%`）；`1214`（及别名 `~deepseek-flash-latest`）`top_provider.max_completion_tokens` `943,718 → 393,216`；官方 `deepseek` 价目页 `29,632` 字节（同字节、`md5` 变 `c5c8bed6`）。"),
])

patch(r42, 66, [
    ("`downloads 52`（`+6`）/ `likes 0`（`0`）", "`downloads 80` / `likes 0`（`0`）"),
])

patch(r42, 67, [
    ("`downloads 371`（`+45`）/ `likes 30`（`+2`）", "`downloads 430` / `likes 33`"),
])

patch(r42, 68, [
    ("`downloads 3,185`（`+632`）/ `likes 388`（`+2`）", "`downloads 4,703`（`+654`）/ `likes 389`（`+1`）"),
])

patch(r42, 70, [
    ("`downloads 52,407`（`0`）、`likes 3,001`（`+106`，详情口径；列表 `2,986`）",
     "`downloads 55,069`（`+2,662`）、`likes 3,111`（`+110`，详情口径；列表 `3,084`）"),
    ("`downloads 12,088`（`0`）/ `likes 1,081`（`+41`，详情口径；列表 `1,078`）",
     "`downloads 12,994`（`+906`）/ `likes 1,131`（`+50`，详情口径；列表 `1,115`）"),
])

patch(r42, 71, [
    ("`downloads 2,565`（`0`）/ `likes 487`（`+33`）", "`downloads 2,700`（`+135`）/ `likes 500`（`+13`）"),
    ("`71` 下载（`0`）/ `4` 赞（`0`）", "`74` 下载（`+3`）/ `4` 赞（`0`）"),
    ("`4,118` 下载（`0`）/ `3` 赞（`0`）", "`4,340` 下载（`+222`）/ `4` 赞（`+1`）"),
    ("第 `13` 天三仓下载全平、主仓点赞 `+33`", "第 `13` 天三仓下载齐涨、主仓点赞 `+13`"),
])

patch(r42, 72, [
    ("`downloads 83,905`（`0`）/ `likes 2,232`（`+125`，详情口径；`?author=meta-models` 列表 `83,905`/`2,210` 下载追平、点赞滞后 `22` —— 下载数本轮追平详情、以详情为准）",
     "`downloads 90,848`（`+6,943`）/ `likes 2,325`（`+93`，详情口径；`?author=meta-models` 列表 `90,848`/`2,325` 与详情同值）"),
    ("同族 `8` 仓中 `GGUF` 单仓 `2,027,049` / `573`、`NVFP4` `37,554` / `482`",
     "同族 `8` 仓中 `GGUF` 单仓 `2,177,290` / `629`、`NVFP4` `40,339` / `535`"),
    ("`OpenRouter` `meta/muse-glimmer-1.5` 输入 `$0.29 → $0.30`（`+3.4%`）、缓存 `$0.039 → $0.04`（`+2.6%`）、`top_provider` 上下文 `262,144 → 1,048,576` / `max_completion 65,536 → 943,718` 双回弹**",
     "`OpenRouter` `meta/muse-glimmer-1.5` 本期三项未再动（`$0.30` / `$1.20` / 缓存 `$0.04`、`1,048,576` / `943,718`）**"),
])

patch(r42, 73, [
    ("`downloads 4,590`（`0`）/ `likes 348`（`+38`）", "`downloads 5,002`（`+412`）/ `likes 401`（`+53`）"),
    ("`downloads 840`（`0`）/ `likes 10`（`+1`）", "`downloads 917`（`+77`）/ `likes 10`（`+0`）"),
])

patch(r42, 74, [
    ("`downloads 675`（`0`）/ `likes 12`（`0`）", "`downloads 721`（`+46`）/ `likes 12`（`0`）"),
    ("`downloads 282`（`0`）/ `likes 10`（`0`）", "`downloads 291`（`+9`）/ `likes 10`（`0`）"),
])

patch(r42, 75, [
    ("`downloads 22,136`（`0`）/ `likes 1,245`（`+62`，详情口径；`?author=nvidia` 列表 `1,232` 点赞滞后 `13`）",
     "`downloads 23,742`（`+1,606`）/ `likes 1,310`（`+65`，详情口径；`?author=nvidia` 列表 `1,293` 点赞滞后 `17`）"),
    ("本抓次 `OpenRouter` 全量 `496` 条仍无对应 id", "本抓次 `OpenRouter` 全量 `491` 条仍无对应 id"),
])

patch(r42, 76, [
    ("定价页 `1,490,893` 同字节（`md5` 变 `0418fde9`）", "定价页 `1,490,893` 同字节（`md5` 变 `929acfdb`）"),
    ("`anthropic_news` `349,910`（`+43`、`md5` 变 `10a9ca43`、日期 `December 28, 2026`）、`opus56` `554,476`（同字节、`md5 1d5aa85f`）",
     "`anthropic_news` `349,867`（`−43`、`md5` 变 `ff4e9921`、日期 `December 29, 2026`）、`opus56` `554,476`（同字节、`md5` 变 `e42fc7eb`）"),
])

patch(r42, 77, [
    ("本期 `OpenRouter` `496` 条仍含 `moonshotai/kimi-k3.2-flash`", "本期 `OpenRouter` `491` 条仍含 `moonshotai/kimi-k3.2-flash`"),
    ("`moonshot.html` `368,128`（`+257`、`md5 a0d6e882`，顶部横幅改为 `Kimi K3.2 Flash 已正式发布`）、`kimi_blog` `292,818`（同字节）、`kimi_home` `79,787`（同字节、`md5 33b6ee64`）",
     "`moonshot.html` `368,128`（同字节、`md5` 变 `a15d8763`，顶部横幅仍写 `Kimi K3.2 Flash 已正式发布`）、`kimi_blog` `293,207`（`+389`、`md5 78a69804`）、`kimi_home` `79,909`（`+122`、`md5 864f9a44`）"),
])

# ---------------- 输出 b114_rows.py ----------------
out = []
out.append("# -*- coding: utf-8 -*-")
out.append("R41 = [")
for n, r in enumerate(r41, 1):
    out.append("    %r," % r)
out.append("]")
out.append("R42 = [")
for n, r in enumerate(r42, 1):
    out.append("    %r," % r)
out.append("]")
out.append("NEW41 = []")
out.append("NEW42 = []")
io.open("b114_rows.py", "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
print("written b114_rows.py rows", len(r41), len(r42))
