# -*- coding: utf-8 -*-
"""生成 b113_rows.py：112 期 4.1/4.2 全行跳期 + 本期实质改写行覆盖（113 期最终值）。"""
import io
import re
import sys

sys.path.insert(0, "C:/Users/lavie/WorkBuddy/automation-2026-09-14-00-49-15/.workbuddy")
import rowtools113 as T

r41o, r42o = T.load_rows()
orig = r41o + r42o
bumped = [T.bump(r) for r in orig]

OVER = {}

# ---------------- 4.1 ----------------
OVER["R41-1"] = (
    "|⚪ **`Qoder` 国际版 / 国内版 `MiniMax M4` 每日限免（**活动 `12/8 01:00`–`12/12 24:00`（北京）· 每日专属额度内按 `0×` 计费、不消耗任何 `Credits` · 超额按限时 `8` 折 `0.16×` 续用**）**"
    "| **`12/12` 24:00（官方逐字「至 2026 年 12 月 12 日 24:00」· 已过 `15` 天 `18` 小时 `7` 分）** "
    "| ⚪ **已结束（`12/13 00:00` 收口，已过 `15` 天 `18` 小时 `7` 分）。 两版活动页 `302,085` / `292,881` 字节（`−3,000` / `−3,000`、`md5` 变 `18301c21` / `3d49535e`、可见文本相同、未摘页）；`qoder_events` 仍 `404`（`117,404` 字节响应体）；每日额度 `00:00` 重置不结转、过期不能补领。 [附录 113](details.html) |"
)
OVER["R41-2"] = (
    "|🟢 **`fal` 上线阿里 `HappyWan`（**`Wan 3.0` 之后的新视频模型 · 单次最长 `45` 秒一致视频 / 最多 `70` 个参考 · 登录送 `2` 段 `480p` · 首 `7` 天 `5` 折**）**"
    "| **`12/21`（付费计划内额度领取截止，官方页逐字 `Everyone on a fal plan by December 21`、未给时刻 · 已过 `8` 天、文案未撤；`101` 期按旧文案 `December 14` 写）** "
    "| 🟢 **生效中（领取日已过、页未改，第 `8` 天）。 免费 `2` 段仍在页（第 `21` 次复核）；`250` 段 `720p` 文案 `by December 21` 未撤（`to use by January 31` 不变）、页 `533,543` 字节（同字节、`md5` 变 `afffe471`、可见文本相同；`December 21` `4` / `January 31` `4` / `250` `12` / `480p` `7` / `Muse Video 2` `8` 处 全同）**。 `5` 折不是免费，额度不结转。 [附录 113](details.html) |"
)
OVER["R41-3"] = (
    "|⚪ **`Cognition Devin` 的 `SWE-2.1` 限免（**付费档 `Pro`/`Max`/`Teams` **无截止日** · 试用档已到期**）**"
    "| **`12/9` 15:59（仅试用档 · 已过 `20` 天 `2` 小时 `8` 分；付费档无截止日）** "
    "| ⚪ **试用档已收口（`12/8 23:59 PT` ＝ 北京 `12/9` 15:59）。 官方页仍写 `through December 8, 2026`（未改过去时）、`free with no end date` 仍 `6` 处、`no end date` 仍 `6` 处；页 `746,611` 字节（同字节、`md5` 变 `0f0ae6d8`）、`GLM-5.4` 仍 `6` 处 / `MODEL_PROVIDER_ZAI` 仍 `31` 处。 `pricing` 页 `404` 第 `19` 期（`504,315` 字节响应体、`md5 96e1cf46`）；`changelog` 仍 `404`（`581,948`、`md5 1f38cd42`）。 [附录 113](details.html) |"
)
OVER["R41-5"] = (
    "|🟠 **腾讯混元 `Hy4 flash` · `WorkBuddy` 限时免费（**`220.25B` 实测总参（含 `64B` Engram）/ 激活 `11.3B` + `0.43B` / `1M` 上下文 · 官方口径「`11/30` 前」**）**"
    "| **`12/31`（官方公众号逐字「延期至 `12月31日`」· 距今 `2` 天）** "
    "| 🟢 **生效中（第 `49` 天）。 官方原文逐字「延期至 `12月31日`」，另附两条边界：图片/视频任务切模型照扣积分、每日额度分级触顶可耗积分**。 三仓 `28,867` / `3,414` / `3,980`（合计 `36,261`，`0`）、`likes` `627` + `29` + `33`（`689`，`0`）—— **三仓下载、点赞、`lastModified 12/23 12:35–12:38Z` 全平**。 [附录 113](details.html) |"
)
OVER["R41-9"] = (
    "|🟠 **Runway 平台 `Kling 4.0` 五折（**`promoBanners` 数组第三条 · 逐字 `Kling 4.0 is 25% off on every plan through November 30.`**）**"
    "| **`11/30`（官方逐字 `through November 30` · 已过 `28` 天 `10` 小时 `12` 分）** "
    "| 🟠 **已到期但横幅仍在页（已过 `28` 天 `10` 小时 `12` 分）。** 两份 `pricing` 均完整（`1,510,266` 字节、`md5 661c1741`、完整到 `</html>`）：`promoBanners` `1` 个数组 `3` 条，第三条 key `sanity:promo-banner-kling-4-discount`、`expiresAt 2026-12-01T05:00:00Z`（已过）；页内 `Kling` `21` / `Kling 4.0` `5` / `Kling 4.5` `5` / `Seedance` `22` / `25% off` `6`、可见文本相同。** 只写「横幅数据未摘、活动期已过」，不写「续期」。 [附录 113](details.html) |"
)
OVER["R41-10"] = (
    "|🟠 **Runway 企业版「最多 `2` 个月用量免费」（**官方横幅逐字 `Enterprises get up to 2 months of usage free. Sign by 12/31.`**）**"
    "| **`12/31`（官方逐字 `Sign by 12/31`；`expiresAt 2026-12-23T16:10:00Z` ＝ 北京 12 月 23 日 00:10 · 距今 `2` 天）** "
    "| 🟠 **横幅仍在页、`expiresAt` 已过 `5` 天（距原截止 `3` 天）。** 两份完整件 `promoBanners` 第一条 key `sanity:b0c6d551…`、`allPages`、逐字 `Enterprises get up to 2 months of usage free. Sign by 12/31. [See terms](https://runway.com/code-terms/enterprise-bonus-terms)`、`expiresAt 2026-12-23T16:10:00Z`（`2 months` `2` 处 = desktop+mobile）；同批第二条为 `how-i-ai` 25% 邀请码、第三条为 `Kling 4.0`（均已过期/定向）。 **`expiresAt` 已过但文案未撤 —— 只写「横幅仍在、活动期已过」，三要件仍缺 `terms` 页一手（`terms` 页此前 `404`）**。 [附录 113](details.html) |"
)
OVER["R41-11"] = (
    "|🔴 **`Runway` `Black Friday 44%`（**年付首年省 `44%` · 官方横幅逐字 `Black Friday: save 44% on your first year vs. a monthly plan. Ends Dec 1.`**）**"
    "| **`expiresAt 2026-12-02T08:00:00Z`（＝北京 `12/2 16:00`；文案日 `Ends Dec. 1.` · 已过 `27` 天 `23` 小时 `12` 分）** "
    "| 🔴 **已到期并被摘除（`expiresAt 12/2 08:00Z` ＝ 北京 `12/2 16:00`，已过 `27` 天 `23` 小时 `12` 分）。** 两份 `pricing` 完整（`1,510,266` 字节、`md5 661c1741`）：`Black Friday` 仍 `0` 命中、`promoBanners` 三条里无此条；`44%` `4` 处**全是 CSS 宽度 / 渐变**（`md:w-[44%]`、`radial-gradient(44% 46%,…)`），**不是促销文案** —— **摘除是单向的，多期没有回来**（避坑 `481`）。 [附录 113](details.html) |"
)
OVER["R41-61"] = (
    "|🟡 **`Google Antigravity` 科研 / 安全 6 个月免费档（**官方逐字 `for 6 months` · **本报告至今唯一一条「官方明写期限 + 明写条件」的免费额度**）**"
    "| **6 个月（官方逐字 `free of charge for 6 months` · 起点是获批日，非固定日历日）** "
    "| 🟡 **以申请通过为准（官方逐字 `free of charge for 6 months`，未给统一截止日）。 `/pricing` `296,305` 字节（`+1,420`、`md5` 变 `ae014e97`、完整、可见文本逐字相同）：免费档 `$0/month`、`Models included` `6` 处、`Gemini Helium` `7` / `Gemini Hydrogen` `7`、`Baseline agent quota refreshed weekly` 均复核成立，周配额仍无数字（第 `36` 期）；`ag_home` 本期归零（`0` 字节、无旁证）。 [附录 113](details.html)** |"
)
OVER["R41-70"] = (
    "|🟢 **微信小程序（云开发）送 `10` 亿 Token + `10` 万张生图（**聚合层逐字 · 限云开发内、需实名 · 生文 `hy4-flash`/`hy4`/`DeepSeek V4.1 Flash／1017`、生图 `hy-image-v3.5-preview`**）**"
    "| **`12/31`（聚合层逐字「到 `12月31日`」· 距今 `2` 天）** "
    "| 🟢 **生效中（`AIHOT` 羊毛页仍在，核实日 `12/23`（未随全页转向 `12/28`，连续 `3` 期同 `12/23`，属未随批 `8` 张之一））。 页 `54` 项（`−3`）/ `¥703`（`−105`）；卡面列 `生文：hy4-flash、hy4、DeepSeek V4.1 Flash／1017`、`生图：hy-image-v3.5-preview`，`hy4-preview` `0` 命中 —— **模型清单未变，活动到 `12/31` 没变**。 [附录 113](details.html) |"
)
OVER["R41-71"] = (
    "|⚪ **电信星辰 `MaaS` 领 `10` 亿 Token（**`Xing4.1-Preview` · 每账号限领一次 · 电脑端核销**）**"
    "| **`12/15`（聚合层逐字「到 `12月15日`」· 已过 `14` 天）** "
    "| ⚪ **已结束（`12/15` 23:59 期满，已过 `14` 天）。 `AIHOT` `12/28` 页 `54` 项（`−3`）/ `¥703`（`−105`），卡册 `54` 张；`12/15` 三张到期卡仍不在页。 `Xing4.1-Preview` 权重 `11/25` 已开放（`apache-2.0`、`59` 文件）、`12,122` 下载（`0`）/ `1,285` 赞（`0`）；**官方 `MaaS` 页仍未核到**（第 `17` 期缺口）。 「中国电信星辰免费领 `1` 亿 Token」是另一张新卡、无 `validThrough`，不与本行合并。 [附录 113](details.html) |"
)
OVER["R41-73"] = (
    "|🟢 **`OpenAI` `Skydive` 假期促销（**`ChatGPT Plus`（EEA / 英国 / 瑞士以外）· `ChatGPT Business` 标准席 · 每周最多 `60` 分钟 `Default` 速度 · 自动灰度**）**"
    "| **`2027-01-02 10:00 PT`（官方帮助中心逐字 `until January 2, 2027, at 10 a.m. PT` ＝ 北京 `1/3 02:00` · 距今 `6` 天）** "
    "| 🟢 **生效中（`60` 分钟/周、`Default` 速度，促销期至 `2027-01-02 10:00 PT`；第 `10` 天条款未改）。 `ChatGPT Plus`（EEA / 英国 / 瑞士以外）与 `ChatGPT Business` 标准席自动获得，`don't need to sign up, make a purchase, or click the offer`；`Pro 100 / 200 / 500` 与 `Business Premium` 本来就有；未升级者到期失去访问、剩余分钟不保留（`even if you have minutes left`）；`macOS 26` 或更高 / Windows（`12/18` 更新）。 帮助页 `115,805`（同字节、`md5` 变 `ea27af84`）、促销页 `75,581`（同字节、`md5` 变 `eb4ce97b`），`January 2, 2027` / `one hour each week` / `10 a.m. PT` / `automatically` / `need to sign up` / `60 minutes` 逐项同值；产品页 `431,235`（同字节、`md5 08088c31`）、`pricing` `864,700`（同字节、`md5 d320ef2f`）、`openai_index_astra` `584,074`（`+27`）**。 [附录 113](details.html) |"
)
OVER["R41-74"] = (
    "|🟢 **`Anthropic` 假期用量翻倍（**合格 `Pro` / `Max` / `Ultra` / `Team` 与按席位 `Enterprise` · `up to twice the usage` · 另送一次可存限额重置**）**"
    "| **`2027-01-03 16:00 PT`（官方逐字 `until January 3 at 4 p.m. PT` ＝ 北京 `1/4 08:00` · 距今 `7` 天）** "
    "| 🟢 **生效中（首记 · 第 `6` 天）；仅合格付费档、`Free` 不在名单。** 官方逐字 `up to twice the usage on eligible Pro, Max, Ultra, Team, and seat-based Enterprise plans from today (December 21) until January 3 at 4 p.m. PT`；账号 / 组织在 `December 21 at 10 a.m. PT` 前创建即自动获得、无需报名；`most users … will also get one free banked reset of their usage limits today, to be used by December 24 at 11:59 p.m. PT`；`Max` `1` 张 / `Ultra` `2` 张 `guest passes`、订阅满 `31` 天、仅网页付费、EU / UK 等不可用。 定价页 `1,490,893`（同字节、`md5` 变 `0418fde9`；`Opus 5.6` / `Sonnet 5.6` 各 `3`、`Free` `46` 同）、新闻页 `349,910`（`+43`、`md5` 变 `10a9ca43`、日期 `December 28, 2026`）、`opus56` 页 `554,476`（同字节、`md5` 同值 `1d5aa85f`）。 **这是付费档权益、不是免费额度**（避坑 `462`）。 [附录 113](details.html) |"
)
OVER["R41-75"] = (
    "|🟢 **`火山引擎`（方舟）`Seedance 2.6 flash` 限时优惠（**所有分辨率按刊例价 `8` 折计费 · 以 `480p` 为例最低约 `0.24` 元 / 秒 · 页面时间戳 `2026.12.28 19:23:35`**）**"
    "| **`1/14` 24:00（个人档 · UTC+8；官方逐字「个人用户：2026 年 12 月 22 日 21:00 至 2027 年 1 月 14 日 24:00」· 企业档至 2027 年 1 月 31 日 24:00 · 距今 `17` 天）** "
    "| 🟢 **生效中（首记 · 第 `6` 天）。** 官方逐字 `Seedance 2.6 flash 开启限时优惠活动，所有分辨率均按刊例价 8 折计费。以 480p 为例，最低降至约 0.24 元 / 秒。`；页面逐字 `活动时间（采用 UTC+8 时区）：企业用户：2026 年 12 月 22 日 21:00 至 2027 年 1 月 31 日 24:00。个人用户：2026 年 12 月 22 日 21:00 至 2027 年 1 月 14 日 24:00。`；页 `1,955,947` 字节（`−41,603`、`md5` 变 `81e71e60` / `da9088b3`，与免费页同字节不同 `md5`），可见文本 diff 含页面时间戳 `2026.12.27 18:42:54 → 2026.12.28 19:23:35` 与 `Doubao-Seed-2.0-pro` `5 → 4` / `mini` `7 → 6` 行减少，页内 `8折` `12` 处、`2027 年 1 月 14 日` `2` 处。 **这是限时折扣、不是免费额度**（避坑 `441`）。 [附录 113](details.html) |"
)
OVER["R41-76"] = (
    "|🟢 **腾讯混元 `Hy4.1 flash` · `WorkBuddy` 限时免费（**`220.26B` 实测总参（`safetensors`）· 与开源同日上线 · 媒体口径「限免至 `2027-01-31`」**）**"
    "| **`1/31`（`IT之家` `12/24 14:44` 逐字「限时免费至 2027 年 1 月 31 日」· 距今 `33` 天、截止日 `1/31`）** "
    "| 🟢 **生效中（首记 · 第 `6` 天）。** `IT之家` `12/24 14:44`（转述「腾讯 Workbuddy 公众号」）逐字「Workbuddy 已首发接入，限时免费至 2027 年 1 月 31 日」；同日 `12:49` 稿写「已接入 WorkBuddy（IT之家注：限免至 2027 年 1 月 31 日）」。 **媒体口径、未取到 WorkBuddy 官方页**；同稿称自动电脑操作能力已在 WorkBuddy 正式上线、OSWorld 2.1 成功率 `74.9%`（官方自报）。 `sf_models` `545,638`（`+3,736`，新增 `tencent/Hy4.1-flash` 与旧 API Key 失效公告）。 [附录 113](details.html) |"
)

# ---------------- 4.2 ----------------
OVER["R42-1"] = (
    "|🟡 **OpenAI `GPT-6.3 Astra` 发布（`Plus`/`Pro`/`Business`/`Edu`/`Enterprise`，**无 `Free`** · `1.05M` 上下文 · 原生音视频输入**）**| **无截止日（模型发布；无免费档配额）** | 🟡 **第 `18` 天。** 发布页 `584,074` 字节（`+27`）、整页 `Free` / `free` `0` 命中、`Skydive` `0` 命中、`Plus` 原始 HTML `4` 处、`Pro` 原始 HTML `33` 处；可用性段仍只列五档；`3×` 只覆盖 `Plus`/`Pro`/`Business`；API `$8`/`$40` 未变；`openai.com/pricing` `864,700` 字节（同字节、`md5 d320ef2f`，`Free` `2` 处、`Skydive` `2` 处、`free` `9` 处）。 `$200` 档 `2,650` 任务为聚合层口径，**未在一手页核到**。 [附录 113](details.html) |"
)
OVER["R42-4"] = (
    "|🟢 **`Cognition Devin` `SWE-2.1` 付费档长期免费（**`Pro`/`Max`/`Teams` · `Devin Desktop` 与 `Devin CLI` · 官方逐字 `free with no end date`**）**| **无截止日（官方逐字 `no end date`；`Devin cloud` 会话与 `Ultrafast` 不参与）** | 🟢 **生效中（第 `12` 期）。 官方页把付费档与试用档分开写：付费档免费且无截止；试用档 `12/8 23:59 PT` 止、其后 `$0.50`/`$2.50`/`$0.05` 至 `2027/1/30`。 页 `746,611` 字节（同字节、`md5` 变 `0f0ae6d8`）、`through December 8` `2` 处、`free with no end date` `6` 处、`no end date` `6` 处；`pricing` `404` 第 `19` 期。 本报 `093` 曾把试用档条款当成整条活动（`103` 期纠错第 `1` 条）。 [附录 113](details.html) |"
)
OVER["R42-5"] = (
    "|🟢 **亚马逊 `Ergo` 开放权重（**`1.1T` 总参 / `55B` 激活 / `1M` 上下文 · `MXFP4` `626 GB` 起 · 自有许可可商用**）**| **无截止日（开放权重；三档精度同时公开）** | 🟢 **三仓 `91,157` / `10,732` / `9,117`（合计 `111,006`，`+1,541`）、`likes` `3,459` + `157` + `46`（`3,662`，`+2`）**。 **回补第 `17` 期三仓续涨（`+1,340` / `+134` / `+67`），`likes` 仅主仓 `+2`；另 `nvidia/Amazon-FMR-Ergo-NVFP4`（`1,095`（`+85`）/ `10` 赞（`0`）、`46` 文件、`632,030,853,888`、`license other`）是量化派生、不计入三仓**；许可可商用，**`MaaS` 年营收超 `$20M` 须另签**。 [附录 113](details.html) |"
)
OVER["R42-9"] = (
    "|🟢 **百度文心 `Unlimited-SVG` 开放权重（**约 `0.5B` 激活 · 图片转可编辑 `SVG` · `MIT` · 单分片 · 本地可跑**）**| **无截止日（开放权重，无活动期；建仓与更新时间只写在状态列）** | 🟢 **生效中（第 `25` 期 · 续涨）。 `downloads 72,180`（`+2,112`）/ `likes 3,653`（`+5`）、`20` 文件、`MIT`、单分片**；`lastModified 12/16 07:41Z` 未变、`created 11/25 03:40Z`。 **读数统一以落盘 JSON 为准**；**总参未读出，不写。** [附录 113](details.html) |"
)
OVER["R42-10"] = (
    "|🟢 **智谱 `AutoClaw` 小红书分享活动（**关注官方号 ＋ 发帖 · `10M` Tokens 档**）**| **未公布（按周发放）** | 🟢 **`M11W8` 第 `15` 天 `404`、`M11W9` 第 `13` 天 `404`**；索引页 `72,494` 字节**十六期同值、`md5` 同值 `311eb250`**、列表仍只有 `M11W1`–`M11W4`。 **`M11W5`–`M11W9` 连续五周 `404`（`11/23`–`12/28`，按 `M11W9` = `12/21`–`12/27` 反推）**；`M11W5` `404` 第 `38` 期。 [附录 113](details.html) |"
)
OVER["R42-16"] = (
    "|🟢 **`OpenRouter` 免费档（**官方 API 目录口径 · `496/17/14/18`**）**| 未公布（动态目录） | 🟢 **`496`（`0`）：进 `0` / 出 `0` / 留 `496`；`max_price=0` `17`、`:free` `14`、`prompt=0` `18`、`:batch` `94`、`:tee` `27` 五格全平；零价 `18` 与 `:free 14` 逐条不变（`zero diff` / `free diff` 均空）。 同抓次 `pricing` 字典 `9` 行变动（全数字、`0` 行仅字段）：`ling-3.1-flash` 三项 `+433.3%`（`$0.075/$0.225/$0.015 → $0.40/$1.20/$0.08`）、`dolphin-mistral-24b-venice-edition` 输入 / 输出各 `+100.0%`、`nemotron-3.5-lightning` 输入 `+100.0%` / 输出 `+60.0%` / 缓存 `+100.0%`、`gemma-4-26b-a4b-it` 三项各 `+33.3%`、`gemma-4-31b-it` 输入 `+23.2%` / 输出 `+22.4%` / 缓存 `+23.5%`、`1214:batch` 输入 `+20.0%` / 输出 `+24.3%`、`qwen3.8-27b` 输入 `+50.0%` / 输出 `−14.8%` / 缓存 `+195.0%`、`ergo-1.0:batch` 输入 `+3.1%` / 输出 `−8.8%`、`muse-glimmer-1.5` 输入 `+3.4%` / 缓存 `+2.6%`；另 `3` 处非价格字段（`muse-glimmer-1.5` 上下文 `262,144 → 1,048,576`、最大输出 `65,536 → 943,718` 回弹；`ling-3.2-flash` 新增 `expiration_date 2027-01-04`）；全量 `alias` `29`、`is_open_weight` `200`、`expiration_date` `25 → 26`、`is_moderated` `143`；`:free 14` 名单未动。 [附录 113](details.html)  |"
)
OVER["R42-21"] = (
    "|🟡 **`OpenCode` 免费模型清单（`Free models` 段 `10` 条）**| **未公布（`limited time` 均无结束日）** | 🟡 **`135,702` 字节（同字节、`md5` 同值 `f071490f`）、免费段 `10` 个唯一 `id` 与上期不变（`hy4-flash-free` 等 `10` 条）**。 原始 HTML `-free` `11` 处、`limited time` `15` 处、`Free models` `4` 处、`claude-opus-5-6` / `claude-sonnet-5-6` 各 `1` 处全同。 [附录 113](details.html) |"
)
OVER["R42-33"] = (
    "|🟢 **百度开源 `ERNIE-5.5-Flash-Base`（**060 期首次登记 · `FP8` 与 `BF16` 双仓库 · `280B` 总参 / `14B` 激活 · `33.5T` tokens · `43` 层 · `128K` 训练上下文 / `1M` 推理上下文 · **未经中训练与后训练的 `Base` 权重**）**| **无结束日（`license:other` 自定义许可，无活动期）** | 🟢 **`060` 期首次登记。 本期主仓 `5,400`（`0`，**连续第 `13` 期下调后止跌**）、`BF16` `3,281`（`−15`）、`likes` `304` + `48`（`352`，`0`）**。 **`BF16` 续跌 `−15`、主仓与点赞持平**；**基座权重面向训练者，不是「拿来就跑」的档**（避坑 `363`）。 [附录 113](details.html) |"
)
OVER["R42-34"] = (
    "|🟢 **百度 `ERNIE-5.5-Flash-Preview` 开放权重（**`Apache-2.0` · `280B` 总参 / `14B` 激活 · `1M` 上下文 · `062` 期补登**）**| **无结束日（`Apache-2.0` 开放权重；建仓时点见状态列）** | 🟢 **三仓 `29,022` / `2,840` / `6,283`（合计 `38,145`，`−624`）、`likes` `412` + `21` + `17`（`450`，`−3`）**；`?author=baidu` 仍 `43` 仓。 `Apache-2.0`、主仓 `143` 文件。 **三仓同跌、`likes` 主仓 `−1` / `BF16` `−1` / `FP8` `−1`**。 [附录 113](details.html) |"
)
OVER["R42-37"] = (
    "|🟡 **`AIHOT` 的「Token 羊毛」免费额度聚合页（**第三方聚合层 · 逐项标注核实日**）**| 未公布（动态页面） | 🟡 **`54` 项（`−3`）/ `¥703`（`−105`）/ 页 `197,456`（`+699`）/ 卡册 `54`**。 描述改写为「截至12月28日，共 54 项免费大模型额度（可折算 ¥703），其中 32 项能通过 API 调用」；**集合比对 `112`/`113` 的 `Offer`：`in` `5`（均为改名同卡：TRAE 签到 / 商汤小浣熊免费版 / 商汤小浣熊新用户 / Nace Drex 去掉 `≈¥` 前缀）、`out` `8`（含 `Fortytwo 免费调用 DeepSeek V4.1 Flash 1017`、`模思 MOSS-MOVA-1.1 视频生成限时免费`、`腾讯 WorkBuddy · WorkBuddy Hy4 flash 限时免费` 三张实际下架 + 上述 `5` 张旧名）**；按卡片首日期解析核实日：`12/28` `46` 张、`12/27` `2` 张，其余 `6` 张（`12/23` / `12/24` / `12/25` / `12/11` / `12/5` / `3/31` 各 `1`）；页内 `12月28日核实` 字符串 `47` 次；**只引页面自报折算，不配平**。 [附录 113](details.html)  |"
)
OVER["R42-39"] = (
    "|🟢 **`Google Antigravity` 个人免费档（**官方定价页逐字 `$0/month` · 免费档 `Models included` `2` 个模型**）**| 未公布（长期免费档） | 🟢 **已复核（`/pricing` `296,305` 字节、`+1,420`、`md5` 变 `ae014e97`、完整、可见文本逐字相同）：`$0/month` `1` 处、`Models included` `6` 处、`Gemini Helium` `7` / `Gemini Hydrogen` `7`、`Baseline agent quota refreshed weekly` `1`、`$19.99` `1`、`freeAndPlus` `1`；付费档 `Google AI Pro $19.99 /month`、`Google AI Ultra From $99.99 /month`；`Gemini 4 Hydrogen` `0`、`Will be removed` `0`**；**`ag_home` 本期归零（`0` 字节、无旁证）**。 **周配额仍无数字（第 `36` 期）。** [附录 113](details.html)  |"
)
OVER["R42-46"] = (
    "|🟢 **`thinkingmachines/Inkling-2-Mini` 开放权重（**`26.4B` 总参 / `3.4B` 激活 · 预训练基座同期开放**）**| 无截止日（开放权重） | 🟢 **`504,310`（`0`）/ `4,997` 赞（`+56`，详情口径；`?author=tmlab` 列表 `4,997` 与详情同值）**；同族 `Inkling-2-Mini-Base` **`created 12/9 21:59:57Z`、`apache-2.0`、`17,248` 下载（`0`）/ `702` 赞（`0`，详情口径；列表 `702`）**。 [附录 113](details.html) |"
)
OVER["R42-50"] = (
    "|🟢 **腾讯混元 `Hy4 flash` 开放权重（**`220.25B` 实测 · 激活 `11.3B` + `0.43B` · `1M` · `Tencent Hy License 1.0`**）**| **无截止日（权重永久开放；许可证 `§10` 有商用门槛，不是时间门槛）** | 🟢 **三仓 `28,867` / `3,414` / `3,980`（合计 `36,261`，`0`）、`likes` `627` + `29` + `33`（`689`，`0`）**。 **三仓下载、点赞全平；全族五仓合计 `53,384`（`0`）、likes `909`（`+1`）；三仓 `lastModified 12/23 12:35–12:38Z` 未动**。 许可 `Apache 2.0` 派生 + `§10`：对外 `MaaS` 过 `$50M` 或 `1` 亿 `MAU` 须另签。 [附录 113](details.html) |"
)
OVER["R42-51"] = (
    "|🟢 **腾讯混元 `Hy4`（旗舰 · 非 `flash`）开放权重（**`770B` 总参 / 激活 `49B` + 视觉 `1.23B` · `1M` · `78` 层 · `256` 路由专家取 `top-8` ＋ `1` 共享 · `Tencent Hy License`**）**| **无截止日（权重永久开放；`license: other` → `Tencent Hy License`，须读 `LICENSE` 原文）** | 🟢 **（`075` 期补登）两仓 `Hy4` / `Hy4-base` 为 `15,313` / `1,810`（合计 `17,123`，`0`）、`likes` `206` + `14`（`220`，`+1`）**。 **`Hy4` 点赞 `205 → 206`（`+1`）；`BF16` 约 `1.5TB`、`FP8` 约 `770GB` —— 开放≠可本地跑**；量化走 `AngelSlim/Hy4-GGUF`。 [附录 113](details.html) |"
)
OVER["R42-55"] = (
    "|🟡 **阿里 `Qwen4-Max` 发布（**`2.4T` 主干 / 每 token 激活 `71B` + `328B` `N-Gram Embedding` · `1M` 上下文 · 原生视觉 · `$1.5` / `$4.5` 每百万 token**）**| **无截止日（付费旗舰；小尺寸 `Qwen4` 已开源 —— 型号与许可证见状态列）** | 🟡 **小尺寸 `Qwen4` 官方仓 `567,520`（`0`）/ `12,041` 赞（`+141`）、`-FP8` `531,937`（`0`）/ `1,159`（`+3`）、`unsloth` 的 `GGUF` `46,486,217`（`0`）/ `4,971`（`+72`，`limit=200` 打满）**。 **回补第 `17` 期三项点赞齐涨、下载全平；`GGUF` 合计 `146,988,594`（`+103,114`、`81.89×`、进 `16` / 出 `16` / 留 `184`、留榜下载全平，增量全在进出榜）；进榜首位 `aimeri/Qwen4-35B-A3B-heretic-uncensored-GGUF` `196,592`、出榜首位 `tanarchy/…Uncensored-GSQ-RCO-GGUF` `104,910`；另 `nvidia/Qwen4-35B-A3B-NVFP4`（`19,945` 下载 / `498` 赞、`27` 文件、`39,858,509,681`）是量化派生、不计入**；`?author=Qwen` 列表 `567,520` / `12,022`。 [附录 113](details.html) |"
)
OVER["R42-56"] = (
    "|🟢 **美团 `LongCat-2.5` 以 `MIT` 公开权重（**`1.6T` 总参 / `48B` 激活 · `1M` 上下文 · 文本 + 图 + 视频 · `231` 个文件**）**| **无截止日（开放权重，官方未给回收 / 下线日）** | 🟢 **已公开。 `downloads` `4,060`（`0`）、`likes` `143`（`0`）**。 **同门 `LongCat-2.0` 本期 `1,896`（`+29`）、`likes` `282`（`0`）**；`083` 起定的规矩是「不解释、只记方向」。 [附录 113](details.html) |"
)
OVER["R42-63"] = (
    "|🟠 **`MiniMax H3-Image` `4K` 五折 · 第二版（**新文案无截止日 · 新增「宽 × 高 ≥ `1660` 万像素」门槛**）**| **无截止日（新版文案整句删掉日期：`2026-11-18` / `截止` / `结束` 各 `0` 命中）** | 🟠 **第二版第 `41` 天仍在架。 `www.minimaxi.com/pricing` 本期 `289,188` 字节（同字节、`md5` 同值 `71c887ff`）：`1660` `2` 处、`2026-11-18` `0` 命中、`4K` `14` 处、`5 折` `4` 处 / `5折` `12` 处**。 **横幅撤 ≠ 折扣停；文案里没有任何日期 —— 不替它排日；同字节看 `md5`、字节不可跨页比**（避坑 `421` / `454`）。 [附录 113](details.html) |"
)
OVER["R42-65"] = (
    "|🟢 **DeepSeek `V4.1-Flash-1214` 开放权重（**`MIT` · `763.2B` 总参（`safetensors` 实算）· `1M` 上下文 · `85` 个文件 / `48` 分片**）**| **无截止日（开放权重；官方未给回收日）** | 🟢 **`HF` `created 2026-12-12T15:40:56Z`、`lastModified 2026-12-14T15:00:11Z`、`mit`、`gated false`、`downloads 235,891`（`0`）/ `likes 5,366`（`+102`）、`safetensors.total 763,205,315,794`**；`?author=deepseek` 列表追平下载 `235,891` / `5,347`（点赞滞后 `19`）。 `OpenRouter` 的 `1214` **主行 `$0.02` / `$0.10` / `$0.018` 未动**；`1214:batch` 输入 `$0.020 → $0.024`（`+20.0%`）/ 输出 `$0.115 → $0.143`（`+24.3%`）；`1214` 与 `1214:batch` `top_provider.max_completion_tokens` 仍 `943,718`；官方 `deepseek` 价目页 `29,632` 字节（同字节、`md5` 同值 `bfe01090`）。 [附录 113](details.html) |"
)
OVER["R42-70"] = (
    "|🟢 **`Mistral` `Mistral 5 Nano` / `Flash` 开放权重（**代号 `NemoChonk` · `Nano 95B` 总参 / `7B` 激活、`Flash 422B` / `24B` 激活 · `1M` 上下文 · 多模态 + agentic + reasoning + coding · 与 `NVIDIA` 联合、`Mistral Ecosystem Open-Weight 5`（改版 `MIT`）**）**| **无截止日（开放权重；`license: other` 须读原文，模型托管商 / 大营收公司须另签）** | 🟢 **`HF` 仓 `mistralai/NemoChonk-Nano-95B-A7B-Preview`（`created 12/16 13:29Z`、`downloads 52,407`（`0`）、`likes 3,001`（`+106`，详情口径；列表 `2,986`）、`lastModified 2026-12-21T09:41:08Z`）与 `…-Flash-422B-A24B-Preview`（`downloads 12,088`（`0`）/ `likes 1,081`（`+41`，详情口径；列表 `1,078`）、`lastModified 12/18 17:04:41Z`），均 `gated false`**；`OpenRouter` 两条 `mistral-5-flash` `$0.084`/`$0.24`、`mistral-5-nano` `$0.042`/`$0.12` 本期未再动，`is_open_weight` 为 `true` —— **权重免费下载、API 按量付费、未进免费池**。 [附录 113](details.html) |"
)
OVER["R42-71"] = (
    "|🟢 **`Google` `EmbeddingGemma for Biomedicine` 开放权重（**医疗多模态嵌入 · 文本 `270M` / 图文 `440M` / 统一 `740M`（含 `300M` 音频编码器）· `768` 维 · `8192` 上下文 · `HAI-DEF Terms of Use`**）**| **无截止日（开放权重；`license: other` → `HAI-DEF Terms`，须读原文）** | 🟢 **`google/embeddinggemma-biomed`（`created 11/20 23:42Z`、`lastModified 12/17 16:52Z`、`downloads 2,565`（`0`）/ `likes 487`（`+33`）、`16` 文件、`safetensors.total 744,371,512`）；端侧 `litert-community/…-740m-litert-lm` `71` 下载（`0`）/ `4` 赞（`0`）、`5` 文件；`ggml-org/…-GGUF` `4,118` 下载（`0`）/ `3` 赞（`0`）、`6` 文件（三仓 `lastModified` 仍 `12/17`）**。 第 `12` 天三仓下载全平、主仓点赞 `+33`；官方博客 `Dec 17, 2026` 自报 `33` 项基准中 `32` 项超基线。 [附录 113](details.html) |"
)
OVER["R42-72"] = (
    "|🟢 **`Meta` `Muse Glimmer 1.5 30B` 开放权重（**`30B` dense · `BF16 29.8B` · `Apache-2.0` · 文本 + 图像 + 视频 → 文本 · `1M` 上下文（`OpenRouter` 模型级）**）**| **无截止日（开放权重；`Apache-2.0`）** | 🟢 **`meta-models/Muse-Glimmer-1.5-30B`（`created 12/10 21:32:05Z`、`lastModified 12/18 21:19:44Z`、`downloads 83,905`（`0`）/ `likes 2,232`（`+125`，详情口径；`?author=meta-models` 列表 `83,905`/`2,210` 下载追平、点赞滞后 `22` —— 下载数本轮追平详情、以详情为准）、`24` 文件、`gated false`、`BF16 29,776,626,688`、`apache-2.0`）；同族 `8` 仓中 `GGUF` 单仓 `2,027,049` / `573`、`NVFP4` `37,554` / `482`；`OpenRouter` `meta/muse-glimmer-1.5` 输入 `$0.29 → $0.30`（`+3.4%`）、缓存 `$0.039 → $0.04`（`+2.6%`）、`top_provider` 上下文 `262,144 → 1,048,576` / `max_completion 65,536 → 943,718` 双回弹**。 [附录 113](details.html) |"
)
OVER["R42-73"] = (
    "|🟢 **`Prime Intellect` `INTELLECT-4` 开放权重（**`284B` MoE / `13B` 激活 · `MIT` · `1M` 上下文 · 递归语言模型（`RLM`）· 由 `DeepSeek-V4-Flash-Base` 后训练**）**| **无截止日（开放权重；`MIT`）** | 🟢 **`PrimeIntellect/INTELLECT-4`（`created 12/18 04:49:23Z`、`lastModified 12/24 13:24Z`（北京 `12/24 21:24`，早于本期窗口）、`downloads 4,590`（`0`）/ `likes 348`（`+38`）、`safetensors.total 284,334,567,511`、`55` 文件、`gated false`）；同批 `…-BF16`（`created 12/19 01:22:38Z`、`lastModified 12/24 13:24Z`、`downloads 840`（`0`）/ `likes 10`（`+1`））。`OpenRouter` `prime-intellect/intellect-4` `$0.10`/`$0.40`、`:free` `$0`/`$0`、`1M` 本期未动**。 [附录 113](details.html) |"
)
OVER["R42-74"] = (
    "|🟢 **`Nex-AGI` `Nex-IC` 开放权重（**半导体 IC 设计多模态 Agent · `MIT` · 约 `749B`（`F8_E4M3` 约 `747B`）· `262,144` 上下文 · 基座 `DeepSeek-V4.1-Flash-1017`**）**| **无截止日（开放权重；`MIT`）** | 🟢 **`nex-agi/Nex-IC`（`created 12/14 15:12:14Z`、`lastModified 12/17 01:19:48Z`（本期未动）、`downloads 675`（`0`）/ `likes 12`（`0`）、`68` 文件、`safetensors.total 748,979,953,264`）；同族 `nex-agi/Nex-IC-Flash`（`created 12/14 15:12:15Z`、`lastModified 12/16 08:57:49Z`、`downloads 282`（`0`）/ `likes 10`（`0`）、`135` 文件、`safetensors.total 179,999,981,459`、`license: other`）；`OpenRouter` `nex-agi/nex-ic` `$0.60`/`$2.40`、`262,144` 上下文本期未动**。 [附录 113](details.html) |"
)
OVER["R42-75"] = (
    "|🟢 **`NVIDIA` `Nemotron-Labs-Cascade-3-30B-A3B` 开放权重（**`31.6B` `BF16` · MoE · `reasoning` / `agentic-coding` / `tool-use` · `license: other` → `openmdw-1.1`**）**| **无截止日（开放权重；`openmdw-1.1`，须读原文）** | 🟢 **`nvidia/Nemotron-Labs-Cascade-3-30B-A3B`（`created 12/18 05:31:50Z`、`lastModified 12/23 22:19Z`（未变）、`downloads 22,136`（`0`）/ `likes 1,245`（`+62`，详情口径；`?author=nvidia` 列表 `1,232` 点赞滞后 `13`）、`40` 文件（`0`）、`safetensors.total 31,577,937,344`、`license: other` → `openmdw-1.1`）；本抓次 `OpenRouter` 全量 `496` 条仍无对应 id**。 同组织 `Dory2.0-4B` 三仓第 `7` 期读数见第三章第 `1` 节。 [附录 113](details.html) |"
)
OVER["R42-76"] = (
    "|🟢 **`Anthropic` `Claude Opus 5.6` / `Sonnet 5.6` 发布（**`$4` / `$20`、`$2` / `$10` 每百万 token · `1M` 上下文 · `Sonnet 5.6` 成 `claude.ai` `Free` 计划默认模型**）**| **无截止日（模型发布；`Free` 计划默认模型无截止日）** | 🟢 **生效中（第 `7` 天，官方页 `Dec 21, 2026`）。** 官方逐字 `We've made it the new default model on our Free plan on claude.ai`、`free users have access to Sonnet 5.6 by default`；两模型 `available on all paid plans and surfaces`；`Opus 5.6 costs $4 per million input tokens and $20 per million output tokens; Sonnet 5.6 costs $2 per million input tokens and $10 per million output tokens`。 定价页 `1,490,893` 同字节（`md5` 变 `0418fde9`）、`Opus 5.6` / `Sonnet 5.6` 各 `3` 处、`Free` `46` 全同；`anthropic_news` `349,910`（`+43`、`md5` 变 `10a9ca43`、日期 `December 28, 2026`）、`opus56` `554,476`（同字节、`md5 1d5aa85f`）。 **`claude.ai` `Free` 默认模型 ≠ 免费 API**（避坑 `462`）。 [附录 113](details.html) |"
)
OVER["R42-77"] = (
    "|🟢 **`Moonshot` `Kimi K3.2 Flash` 发布（**首款 `Flash` 模型 · `1M` 上下文 · 原生图 / 视频输入 · `Kimi` 四入口上线；API 与权重「未来几周」**）**| **无截止日（模型发布；API 与权重官方逐字 `in the coming weeks`）** | 🟢 **生效中（第 `7` 天，官方博客卡日期 `2026-12-22`）。** 官方逐字 `We'll roll out API access and the open model weights in the coming weeks.`；公告价 `$0.30` / `$1.20`、缓存 `$0.006`（每百万 token）；已适配 `Huawei Ascend 950DT` 与 `T-Head Zhenwu M890`。 本期 `OpenRouter` `496` 条仍含 `moonshotai/kimi-k3.2-flash`（`$0.30` / `$1.20`、`1,048,576` 上下文、`is_open_weight false`、`hf_id` 空、本期价格未动）；`HF` 仍无 `K3.2` 权重仓；`moonshot.html` `368,128`（`+257`、`md5 a0d6e882`，顶部横幅改为 `Kimi K3.2 Flash 已正式发布`）、`kimi_blog` `292,818`（同字节）、`kimi_home` `79,787`（同字节、`md5 33b6ee64`）—— **API 已放、权重未放**。 [附录 113](details.html) |"
)
OVER["R42-78"] = (
    "|🟢 **`NVIDIA` `Nemotron-Labs-Dory2.0-4B` 开放权重（**`4B` 级 · 三仓 `BF16` / `NVFP4` / `GGUF` · `license: other` · `108` 期首见**）**| **无截止日（开放权重；`license: other` 须读原文）** | 🟢 **生效中（第 `7` 期）。** 三仓详情（本期重取）：`…-GGUF` `122,439` / `483` 赞（`0` / `+58`；`created 12/22 16:14:25Z`、`lastModified 12/22 17:52:49Z`、`13` 文件、`license other`）；`…-NVFP4` `3,214` / `90` 赞（`0` / `+26`；`created 12/20 00:57:35Z`、`22` 文件）；`…-BF16` `7,023` / `333` 赞（`0` / `+53`；`created 12/20 00:56:37Z`、`21` 文件）；三仓合计 `132,676` / `906`（`0` / `+137`）；**`?author=nvidia` 列表点赞 `468` / `89` / `325` 分别滞后 `15` / `1` / `8`（下载已相等）**。 [附录 113](details.html)  |"
)
OVER["R42-79"] = (
    "|🟢 **腾讯混元 `Hy4.1 flash` 开放权重（**`220.26B` 实测总参（`safetensors`）/ `INT4` 量化 `91.74B` · `151` 个文件 · `1M` 上下文（`OpenRouter`）· `Tencent Hy License`**）**| **无截止日（开放权重；`license: other` → `tencent-hy-license`，须读 `LICENSE` 原文）** | 🟢 **生效中（首记 · 第 `6` 天）。** `HF` 两仓：`tencent/Hy4.1-flash`（`created 12/22 12:27:47Z`（北京 `12/22 20:27`，**早于本期窗口**）、`lastModified 12/24 08:06:30Z`（**本期未变**）、`downloads 6,320` / `likes 489`（`0` / `+57`；详情口径；`?author=tencent` 列表 `6,320`/`474` 下载追平、点赞滞后 `15`）、`151` 文件、`safetensors.total 220,257,630,765`、`image-text-to-text`、`gated false`）；`tencent/Hy4.1-flash-INT4`（`created 12/22 12:28:13Z`、`lastModified 12/24 08:06:46Z`、`3,908` / `52`（`0` / `+6`）、`151` 文件、`91,736,046,125`）；两仓合计 `10,228` / `541`（`0` / `+63`）。 `OpenRouter` `tencent/hy4.1-flash` `$0.035`/`$0.1405`、`1M`、`is_open_weight true` 未动。 [附录 113](details.html) |"
)
OVER["R42-80"] = (
    "|🟢 **智谱 `zai-org/GLM-5.4` 开放权重（**首个 `Loop Transformer` 旗舰 · `GlmLoopForConditionalGeneration` / `model_type glm_loop` · `292` 文件 / `282` 分片 · `mxfp8` · `arXiv 2602.15763`**）| **无截止日（开放权重；`license: other` 须读原文）** "
    "| 🟢 **生效中（首记 · 第 `5` 天）。 主仓 `downloads 14,124`（`0`）/ `likes 1,129`（`+125`）、`created 12/1 12:44:53Z`、`lastModified 12/23 15:32:13Z`、`753,985,860,610`、`gated false`；`BF16` `18,256`（`0`）/ `131`（`+29`）、`FP8` `6,383`（`0`）/ `25`（`+2`），三仓合计 `38,763` / `1,285`（`0` / `+156`）；`?author=zai` `30` 条、主仓列表 `14,124` / `1,124`、`?search=GLM-5.4` `30` 条（社区 `27` 条，首位 `AtomicChat/…Uncensored-GSQ-RCO-GGUF` `59,995` / `242`）；`OpenRouter` `$1.4`/`$4.4`、`1M`；`Devin` 已上 `GLM-5.4` High/Low/Max。 [附录 113](details.html) |"
)

idx_map = {}
for k, v in OVER.items():
    t, n = k.split("-")
    idx_map[int(n) - 1 + (0 if t == "R41" else len(r41o))] = v

for i, v in idx_map.items():
    assert v.startswith("|") and v.endswith("|"), i
    assert "[附录 113](details.html)" in v, i
    bumped[i] = v


def col1(r):
    return r.split("|")[1]


def needle_of(o, b, allc):
    n = 0
    while n < min(len(o), len(b)) and o[n] == b[n]:
        n += 1
    pref = o[:n]
    for L in range(min(len(pref), 60), 5, -1):
        cand = pref[:L]
        if cand.count("`") % 2 != 0:
            continue
        if sum(1 for c in allc if cand in c) == 1:
            return cand
    raise SystemExit("no needle for " + o[:40])


allc = [col1(r) for r in bumped]
out = []
out.append("# -*- coding: utf-8 -*-")
out.append('"""113 期第四章整行改写（R41 / R42）与表末补入（NEW41 / NEW42）。自动生成，勿手改。"""')
out.append("")
out.append("R41 = [")
for i in range(len(r41o)):
    o = col1(r41o[i]); b = col1(bumped[i])
    nd = needle_of(o, b, allc)
    assert nd in b, (nd, b[:50])
    out.append("    (%r,\n     %r)," % (nd, bumped[i]))
out.append("]")
out.append("")
out.append("R42 = [")
for i in range(len(r41o), len(orig)):
    o = col1(orig[i]); b = col1(bumped[i])
    nd = needle_of(o, b, allc)
    assert nd in b, (nd, b[:50])
    out.append("    (%r,\n     %r)," % (nd, bumped[i]))
out.append("]")
out.append("")
out.append("NEW41 = []")
out.append("NEW42 = []")
out.append("")
io.open("b113_rows.py", "w", encoding="utf-8", newline="\n").write("\n".join(out))
print("written rows: R41=%d R42=%d overrides=%d" % (len(r41o), len(orig) - len(r41o), len(OVER)))
