# -*- coding: utf-8 -*-
"""生成 b112_rows.py：111 期 4.1/4.2 全行跳期 + 本期实质改写行覆盖。"""
import io
import re
import sys

sys.path.insert(0, "C:/Users/lavie/WorkBuddy/automation-2026-09-14-00-49-15/.workbuddy")
import rowtools112 as T

r41o, r42o = T.load_rows()
orig = r41o + r42o
bumped = [T.bump(r) for r in orig]

OVER = {}

# ---------------- 4.1 ----------------
OVER["R41-1"] = (
    "|⚪ **`Qoder` 国际版 / 国内版 `MiniMax M4` 每日限免（**活动 `12/8 01:00`–`12/12 24:00`（北京）· 每日专属额度内按 `0×` 计费、不消耗任何 `Credits` · 超额按限时 `8` 折 `0.16×` 续用**）**"
    "| **`12/12` 24:00（官方逐字「至 2026 年 12 月 12 日 24:00」· 已过 `14` 天 `18` 小时 `7` 分）** "
    "| ⚪ **已结束（`12/13 00:00` 收口，已过 `14` 天 `18` 小时 `7` 分）。 两版活动页 `305,085` / `295,881` 字节（`+892` / `+892`、`md5` 变 `b60fe729` / `7df6fb72`、未摘页）、可见文本 diff 仅把搜索框 `搜索 ⌘K` 换成 `上方还有 0 项 / 下方还有 0 项`、词频全同（原始 HTML `已结束` `.com` `20` 处 / `.cn` `10` 处、`12 月 12 日` 各 `4` 处、`MiniMax M4` 各 `65` 处）；每日额度 `00:00` 重置不结转、过期不能补领。 [附录 112](details.html) |"
)
OVER["R41-2"] = (
    "|🟢 **`fal` 上线阿里 `HappyWan`（**`Wan 3.0` 之后的新视频模型 · 单次最长 `45` 秒一致视频 / 最多 `70` 个参考 · 登录送 `2` 段 `480p` · 首 `7` 天 `5` 折**）**"
    "| **`12/21`（付费计划内额度领取截止，官方页逐字 `Everyone on a fal plan by December 21`、未给时刻 · 已过 `6` 天、文案未撤；`101` 期按旧文案 `December 14` 写）** "
    "| 🟢 **生效中（领取日已过、页未改，第 `20` 天）。 免费 `2` 段仍在页（第 `20` 次复核）；`250` 段 `720p` 文案 `by December 21` 未撤（`to use by January 31` 不变）、页 `533,543` 字节（`+30`、`md5 d2e831f7`、可见文本集合 diff 为空、仅模型名排序微调；`December 21` `4` / `January 31` `4` / `250` `12` / `480p` `7` / `Muse Video 2` `8` 处 全同）**。 `5` 折不是免费，额度不结转。 [附录 112](details.html) |"
)
OVER["R41-3"] = (
    "|⚪ **`Cognition Devin` 的 `SWE-2.1` 限免（**付费档 `Pro`/`Max`/`Teams` **无截止日** · 试用档已到期**）**"
    "| **`12/9` 15:59（仅试用档 · 已过 `18` 天 `2` 小时 `8` 分；付费档无截止日）** "
    "| ⚪ **试用档已收口（`12/8 23:59 PT` ＝ 北京 `12/9` 15:59）。 官方页仍写 `through December 8, 2026`（未改过去时）、`free with no end date` 仍 `6` 处、`no end date` 仍 `6` 处；页 `746,611` 字节（同字节、`md5` 变 `83632bbd`）、`GLM-5.4` 仍 `6` 处 / `MODEL_PROVIDER_ZAI` 仍 `31` 处。 `pricing` 页 `404` 第 `17` 期（`504,315` 字节响应体、`md5 96e1cf46`）；`changelog` 仍 `404`（`581,948`、`md5 1f38cd42`）。 [附录 112](details.html) |"
)
OVER["R41-5"] = (
    "|🟠 **腾讯混元 `Hy4 flash` · `WorkBuddy` 限时免费（**`220.25B` 实测总参（含 `64B` Engram）/ 激活 `11.3B` + `0.43B` / `1M` 上下文 · 官方口径「`11/30` 前」**）**"
    "| **`12/31`（官方公众号逐字「延期至 `12月31日`」· 距今 `4` 天）** "
    "| 🟢 **生效中（第 `47` 天）。 官方原文逐字「延期至 `12月31日`」，另附两条边界：图片/视频任务切模型照扣积分、每日额度分级触顶可耗积分**。 三仓 `28,867` / `3,414` / `3,980`（合计 `36,261`，`−384`）、`likes` `627` + `29` + `33`（`689`，`+1`）—— **`Hy4-flash` 跌 `−290`、`Hy4-flash-FP8` 跌 `−76`、`Hy4-flash-base` 跌 `−18`，三仓同跌**；三仓 `lastModified 12/23 12:35–12:38Z` 未动。 [附录 112](details.html) |"
)
OVER["R41-9"] = (
    "|🟠 **Runway 平台 `Kling 4.0` 五折（**`promoBanners` 数组第三条 · 逐字 `Kling 4.0 is 25% off on every plan through November 30.`**）**"
    "| **`11/30`（官方逐字 `through November 30` · 已过 `26` 天 `10` 小时 `12` 分）** "
    "| 🟠 **已到期但横幅仍在页（已过 `26` 天 `10` 小时 `12` 分）。** 本期第一份 `pricing` 恢复完整（`1,510,266` 字节、`md5 2bdfeac1`、完整到 `</html>`）：`promoBanners` `1` 个数组 `3` 条，第三条 key `sanity:promo-banner-kling-4-discount`、`paths:[/product/models/kling-4.0]`、`expiresAt 2026-12-01T05:00:00Z`（已过）；页内 `Kling` `21` / `Kling 4.0` `5` / `Kling 4.5` `5` / `Seedance` `22` / `25% off` `6`；第二份 `1,394,689` 仍半截 → 作废（避坑 `475` / `479`）。** 只写「横幅数据未摘、活动期已过」，不写「续期」。 [附录 112](details.html) |"
)
OVER["R41-10"] = (
    "|🟠 **Runway 企业版「最多 `2` 个月用量免费」（**官方横幅逐字 `Enterprises get up to 2 months of usage free. Sign by 12/31.`**）**"
    "| **`12/31`（官方逐字 `Sign by 12/31`；`expiresAt 2026-12-23T16:10:00Z` ＝ 北京 `12/23 00:10` · 距今 `4` 天）** "
    "| 🟠 **横幅仍在页、`expiresAt` 已过 `4` 天（距原截止 `4` 天）。** 第一份完整件 `promoBanners` 第一条 key `sanity:b0c6d551…`、`allPages`、逐字 `Enterprises get up to 2 months of usage free. Sign by 12/31. [See terms](https://runway.com/code-terms/enterprise-bonus-terms)`、`expiresAt 2026-12-23T16:10:00Z`（`2 months` `2` 处 = desktop+mobile）；同批第二条为 `how-i-ai` 25% 邀请码、第三条为 `Kling 4.0`（均已过期/定向）。 **`expiresAt` 已过但文案未撤 —— 只写「横幅仍在、活动期已过」，三要件仍缺 `terms` 页一手（`terms` 页此前 `404`）**。 [附录 112](details.html) |"
)
OVER["R41-11"] = (
    "|🔴 **`Runway` `Black Friday 44%`（**年付首年省 `44%` · 官方横幅逐字 `Black Friday: save 44% on your first year vs. a monthly plan. Ends Dec 1.`**）**"
    "| **`expiresAt 2026-12-02T08:00:00Z`（＝北京 `12/2 16:00`；文案日 `Ends Dec. 1.` · 已过 `25` 天 `23` 小时 `12` 分）** "
    "| 🔴 **已到期并被摘除（`expiresAt 12/2 08:00Z` ＝ 北京 `12/2 16:00`，已过 `25` 天 `23` 小时 `12` 分）。** 本期第一份 `pricing` 恢复完整（`1,510,266` 字节）：`Black Friday` 仍 `0` 命中、`promoBanners` 三条里无此条；`44%` `4` 处**全是 CSS 宽度 / 渐变**（`md:w-[44%]`、`radial-gradient(44% 46%,…)`），**不是促销文案** —— **摘除是单向的，多期没有回来**（避坑 `481`）。 [附录 112](details.html) |"
)
OVER["R41-61"] = (
    "|🟡 **`Google Antigravity` 科研 / 安全 6 个月免费档（**官方逐字 `for 6 months` · **本报告至今唯一一条「官方明写期限 + 明写条件」的免费额度**）**"
    "| **6 个月（官方逐字 `free of charge for 6 months` · 起点是获批日，非固定日历日）** "
    "| 🟡 **以申请通过为准（官方逐字 `free of charge for 6 months`，未给统一截止日）。 `/pricing` 本期由 `000` 恢复 `200`（`294,885` 字节、`md5 ada31642`、完整）：免费档 `$0/month`、`Models included` `2` 个（`Gemini Helium` + `Gemini Hydrogen`）、`Baseline agent quota refreshed weekly` 均复核成立，周配额仍无数字（第 `34` 期）；`ag_home` `227,860` 字节（`+9,955`）。 [附录 112](details.html)** |"
)
OVER["R41-70"] = (
    "|🟢 **微信小程序（云开发）送 `10` 亿 Token + `10` 万张生图（**聚合层逐字 · 限云开发内、需实名 · 生文 `hy4-flash`/`hy4`/`DeepSeek V4.1 Flash／1017`、生图 `hy-image-v3.5-preview`**）**"
    "| **`12/31`（聚合层逐字「到 `12月31日`」· 距今 `4` 天）** "
    "| 🟢 **生效中（`AIHOT` 羊毛页仍在，核实日 `12/23`（未随全页转向 `12/27`，连续 `2` 期同 `12/23`，属未随批 `11` 张之一））。 卡面列 `生文：hy4-flash、hy4、DeepSeek V4.1 Flash／1017`、`生图：hy-image-v3.5-preview`，`hy4-preview` `0` 命中 —— **模型清单未变，活动到 `12/31` 没变**。 [附录 112](details.html) |"
)
OVER["R41-71"] = (
    "|⚪ **电信星辰 `MaaS` 领 `10` 亿 Token（**`Xing4.1-Preview` · 每账号限领一次 · 电脑端核销**）**"
    "| **`12/15`（聚合层逐字「到 `12月15日`」· 已过 `12` 天）** "
    "| ⚪ **已结束（`12/15` 23:59 期满，已过 `12` 天）。 `AIHOT` `12/27` 页 `57` 项（`0`）/ `¥808`（`0`），卡册 `57` 张；`12/15` 三张到期卡仍不在页。 `Xing4.1-Preview` 权重 `11/25` 已开放（`apache-2.0`、`59` 文件）、`12,122` 下载（`−1,476`）/ `1,285` 赞（`0`）；**官方 `MaaS` 页仍未核到**（第 `15` 期缺口）。 「中国电信星辰免费领 `1` 亿 Token」是另一张新卡、无 `validThrough`，不与本行合并。 [附录 112](details.html) |"
)
OVER["R41-73"] = (
    "|🟢 **`OpenAI` `Skydive` 假期促销（**`ChatGPT Plus`（EEA / 英国 / 瑞士以外）· `ChatGPT Business` 标准席 · 每周最多 `60` 分钟 `Default` 速度 · 自动灰度**）**"
    "| **`2027-01-02 10:00 PT`（官方帮助中心逐字 `until January 2, 2027, at 10 a.m. PT` ＝ 北京 `1/3 02:00` · 距今 `7` 天）** "
    "| 🟢 **生效中（`60` 分钟/周、`Default` 速度，促销期至 `2027-01-02 10:00 PT`；第 `8` 天条款未改）。 `ChatGPT Plus`（EEA / 英国 / 瑞士以外）与 `ChatGPT Business` 标准席自动获得，`don't need to sign up, make a purchase, or click the offer`；`Pro 100 / 200 / 500` 与 `Business Premium` 本来就有；未升级者到期失去访问、剩余分钟不保留（`even if you have minutes left`）；`macOS 26` 或更高 / Windows（`12/18` 更新）。 帮助页 `115,805`（`−53`、`Updated: 2 days ago`）、促销页 `75,581`（`+1`、`Updated: 7 days ago`），`January 2, 2027` / `one hour each week` / `10 a.m. PT` / `automatically` / `need to sign up` / `60 minutes` 逐项同值；产品页 `431,235`（`+713`、可见文本 diff 为空）、`pricing` `864,700`（`+3`）**。 [附录 112](details.html) |"
)
OVER["R41-74"] = (
    "|🟢 **`Anthropic` 假期用量翻倍（**合格 `Pro` / `Max` / `Ultra` / `Team` 与按席位 `Enterprise` · `up to twice the usage` · 另送一次可存限额重置**）**"
    "| **`2027-01-03 16:00 PT`（官方逐字 `until January 3 at 4 p.m. PT` ＝ 北京 `1/4 08:00` · 距今 `8` 天）** "
    "| 🟢 **生效中（首记 · 第 `4` 天）；仅合格付费档、`Free` 不在名单。** 官方逐字 `up to twice the usage on eligible Pro, Max, Ultra, Team, and seat-based Enterprise plans from today (December 21) until January 3 at 4 p.m. PT`；账号 / 组织在 `December 21 at 10 a.m. PT` 前创建即自动获得、无需报名；`most users … will also get one free banked reset of their usage limits today, to be used by December 24 at 11:59 p.m. PT`；`Max` `1` 张 / `Ultra` `2` 张 `guest passes`、订阅满 `31` 天、仅网页付费、EU / UK 等不可用。 定价页 `1,490,893`（同字节、`md5` 变 `3ae3d6f1`；`Opus 5.6` / `Sonnet 5.6` 各 `3`、`Free` `46` 同）、新闻页 `349,867`（同字节、`md5` 变 `6fe5c7e7`、日期 `December 27, 2026`）、`opus56` 页 `554,476`（同字节、`md5` 同值 `1d5aa85f`）。 **这是付费档权益、不是免费额度**（避坑 `462`）。 [附录 112](details.html) |"
)
OVER["R41-75"] = (
    "|🟢 **`火山引擎`（方舟）`Seedance 2.6 flash` 限时优惠（**所有分辨率按刊例价 `8` 折计费 · 以 `480p` 为例最低约 `0.24` 元 / 秒 · 页面时间戳 `2026.12.27 18:42:54`**）**"
    "| **`1/14` 24:00（个人档 · UTC+8；官方逐字「个人用户：2026 年 12 月 22 日 21:00 至 2027 年 1 月 14 日 24:00」· 企业档至 2027 年 1 月 31 日 24:00 · 距今 `18` 天）** "
    "| 🟢 **生效中（首记 · 第 `4` 天）。** 官方逐字 `Seedance 2.6 flash 开启限时优惠活动，所有分辨率均按刊例价 8 折计费。以 480p 为例，最低降至约 0.24 元 / 秒。`；页面逐字 `活动时间（采用 UTC+8 时区）：企业用户：2026 年 12 月 22 日 21:00 至 2027 年 1 月 31 日 24:00。个人用户：2026 年 12 月 22 日 21:00 至 2027 年 1 月 14 日 24:00。`；页 `1,997,550` 字节（`+454`、`md5` 变，与免费页同字节不同 `md5`），可见文本 diff 仅页面时间戳 `2026.12.24 15:20:47 → 2026.12.27 18:42:54`，页内 `8折` `12` 处、`2027 年 1 月 14 日` `2` 处。 **这是限时折扣、不是免费额度**（避坑 `441`）。 [附录 112](details.html) |"
)

# ---------------- 4.2 ----------------
OVER["R42-16"] = (
    "|🟢 **`OpenRouter` 免费档（**官方 API 目录口径 · `496/17/14/18`**）**"
    "| 未公布（动态目录） "
    "| 🟢 **`496`（`+5`）：进 `7`（`deepseek/deepseek-v3.2:tee`、`meta/muse-glimmer-1.5:tee`、`mistralai/mistral-nemo:tee`、`openai/gpt-oss-120b:tee`、`qwen/qwen3-30b-a3b-instruct-2507:tee`、`qwen/qwen3-coder-next:tee`、`qwen/qwen3-vl-30b-a3b-instruct:tee`，全 `:tee`）/ 出 `2`（`moonshotai/kimi-k3:tee`、`~moonshotai/kimi-latest:tee`，全 `:tee`）/ 留 `489`；`max_price=0` `17`、`:free` `14`、`prompt=0` `18`、`:batch` `94` 四格平、`:tee` `22 → 27`；零价 `18` 与 `:free 14` 逐条不变（`zero diff` / `free diff` 均空）。 同抓次 `pricing` 字典 `14` 行变动（`13` 行数字 + `1` 行仅字段；`1` 行 `~` 别名 → 独立 `13` 条）：`ergo-1.0:tee` 三项 `+88.2%`~`+91.0%`、`hy4.1-flash:tee` 三项 `+300.0%`、`glm-5.1` 输入 `+101.9%` / 输出 `+104.2%`、`glm-5.1:tee` 三项 `+55.0%`~`+56.0%`、`1017:tee` 三项 `+42.9%` / `+9.1%` / `+185.7%`、`gemma-3-27b-it` 输出 `+181.2%` 并新增缓存、`kimi-k3.1-pro:tee` 三项 `−32.5%`、`1214:batch` `−23.1%` / `−23.8%`、`qwen3.8-27b` 输入 `−33.3%` / 输出 `+17.3%`、`muse-glimmer-1.5` 输入 `−3.3%`；另 `14` 处非价格字段（`is_open_weight` `194 → 200`、`alias` `30 → 29`、`glm-5.1` 上下文 `202,752`、`muse-glimmer-1.5` 上下文 `262,144` 等）；`:free 14` 名单未动。 [附录 112](details.html)  |"
)
OVER["R42-37"] = (
    "|🟡 **`AIHOT` 的「Token 羊毛」免费额度聚合页（**第三方聚合层 · 逐项标注核实日**）**"
    "| 未公布（动态页面） "
    "| 🟡 **`57` 项（`0`）/ `¥808`（`0`）/ 页 `196,757`（`+1,910`）/ 卡册 `57`**。 描述改写为「截至12月27日，共 57 项免费大模型额度（可折算 ¥808），其中 36 项能通过 API 调用」；**集合比对 `111`/`112` 的 `Offer`：`in` `0`、`out` `0`（集合逐条一致）**；按卡片首日期解析：核实日 `12/27` `46` 张，未随批 `11` 张（`12/24` `2`、`12/9` `2`、`12/25` / `12/16` / `12/23` / `12/3` / `12/11` / `12/5` / `3/31` 各 `1`）；页内 `12月27日核实` 字符串 `47` 次（差 `1`，第二章第 `1` 节）；**只引页面自报折算，不配平**。 [附录 112](details.html)  |"
)
OVER["R42-39"] = (
    "|🟢 **`Google Antigravity` 个人免费档（**官方定价页逐字 `$0/month` · 免费档 `Models included` `2` 个模型**）**"
    "| 未公布（长期免费档） "
    "| 🟢 **已复核（`/pricing` 恢复 `200`、`294,885` 字节、`md5 ada31642`、完整）：`$0/month` `1` 处、`Models included` `6` 处、`Gemini Helium` `7` / `Gemini Hydrogen` `7`、`Baseline agent quota refreshed weekly` `1`；可见文本逐字 `For individuals $0/month … Models included: Gemini Helium Gemini Hydrogen`；付费档 `Google AI Pro $19.99 /month`（`$19.99` `1`）、`Google AI Ultra From $99.99 /month`；`Gemini Neon` `8` / `Gemini Carbon` `8` / `Orchestrator` `6` / `Claude Sonnet 5.5` `6` / `Claude Opus 5.5` `6`、`Gemini 4 Hydrogen` `0`、`Will be removed` `0`、`freeAndPlus` `1`**；`ag_home` `227,860`（`+9,955`、`md5 f79e154a`）仍无定价表。 **状态由 `🟡` 改回 `🟢`；周配额仍无数字（第 `34` 期）。** [附录 112](details.html)  |"
)
OVER["R42-46"] = (
    "|🟢 **`thinkingmachines/Inkling-2-Mini` 开放权重（**`26.4B` 总参 / `3.4B` 激活 · 预训练基座同期开放**）**"
    "| 无截止日（开放权重） "
    "| 🟢 **`504,310`（`−9,931`）/ `4,941` 赞（`+48`，详情口径；`?author=tmlab` 列表 `4,941` 与详情同值）**；同族 `Inkling-2-Mini-Base` **`created 12/9 21:59:57Z`、`apache-2.0`、`17,248` 下载（`+661`）/ `702` 赞（`+1`，详情口径；列表 `702`）**。 [附录 112](details.html) |"
)
OVER["R42-50"] = (
    "|🟢 **腾讯混元 `Hy4 flash` 开放权重（**`220.25B` 实测 · 激活 `11.3B` + `0.43B` · `1M` · `Tencent Hy License 1.0`**）**"
    "| **无截止日（权重永久开放；许可证 `§10` 有商用门槛，不是时间门槛）** "
    "| 🟢 **三仓 `28,867` / `3,414` / `3,980`（合计 `36,261`，`−384`）、`likes` `627` + `29` + `33`（`689`，`+1`）**。 **`Hy4-flash` 跌 `−290`、`Hy4-flash-FP8` 跌 `−76`、`Hy4-flash-base` 跌 `−18`，三仓同跌；全族五仓合计 `53,384`（`−651`）、likes `908`（`+1`）；三仓 `lastModified 12/23 12:35–12:38Z` 未动**。 许可 `Apache 2.0` 派生 + `§10`：对外 `MaaS` 过 `$50M` 或 `1` 亿 `MAU` 须另签。 [附录 112](details.html) |"
)
OVER["R42-55"] = (
    "|🟡 **阿里 `Qwen4-Max` 发布（**`2.4T` 主干 / 每 token 激活 `71B` + `328B` `N-Gram Embedding` · `1M` 上下文 · 原生视觉 · `$1.5` / `$4.5` 每百万 token**）**"
    "| **无截止日（付费旗舰；小尺寸 `Qwen4` 已开源 —— 型号与许可证见状态列）** "
    "| 🟡 **小尺寸 `Qwen4` 官方仓 `567,520`（`+15,260`）/ `11,900` 赞（`+131`）、`-FP8` `531,937`（`+8,778`）/ `1,156`（`+2`）、`unsloth` 的 `GGUF` `46,486,217`（`+1,069,930`，`limit=200` 打满）**。 **回补第 `15` 期三项齐涨；`GGUF` 合计 `146,885,480`（`+2,294,504`、`81.91×`、进 `13` / 出 `13` / 留 `187`）；另 `nvidia/Qwen4-35B-A3B-NVFP4`（`19,945` 下载 / `497` 赞、`27` 文件、`39,858,509,681`）是量化派生、不计入。** [附录 112](details.html) |"
)
OVER["R42-63"] = (
    "|🟠 **`MiniMax H3-Image` `4K` 五折 · 第二版（**新文案无截止日 · 新增「宽 × 高 ≥ `1660` 万像素」门槛**）**"
    "| **无截止日（新版文案整句删掉日期：`2026-11-18` / `截止` / `结束` 各 `0` 命中）** "
    "| 🟠 **第二版第 `39` 天仍在架。 `www.minimaxi.com/pricing` 本期 `289,188` 字节（同字节、`md5` 同值 `bea0b546`、`clientVersion 0.0.4616` 未变）：`1660` `2` 处、`2026-11-18` `0` 命中、`4K` `14` 处、`5 折` `4` 处 / `5折` `12` 处**。 **横幅撤 ≠ 折扣停；文案里没有任何日期 —— 不替它排日；同字节看 `md5`、字节不可跨页比**（避坑 `421` / `454`）。 [附录 112](details.html) |"
)
OVER["R42-65"] = (
    "|🟢 **DeepSeek `V4.1-Flash-1214` 开放权重（**`MIT` · `763.2B` 总参（`safetensors` 实算）· `1M` 上下文 · `85` 个文件 / `48` 分片**）**"
    "| **无截止日（开放权重；官方未给回收日）** "
    "| 🟢 **`HF` `created 2026-12-12T15:40:56Z`、`lastModified 2026-12-14T15:00:11Z`、`mit`、`gated false`、`downloads 235,891`（`+13,553`）/ `likes 5,264`（`+125`）、`safetensors.total 763,205,315,794`**；`?author=deepseek` 两份列表仍停在上期 `222,338` / `5,234` / `5,228`。 `OpenRouter` 的 `1214` **主行 `$0.02` / `$0.10` / `$0.018` 未动**；`1214:batch` 输入 `$0.026 → $0.020`（`−23.1%`）/ 输出 `$0.151 → $0.115`（`−23.8%`）；`1214` 与 `1214:batch` `top_provider.max_completion_tokens` 仍 `943,718`；官方 `deepseek` 价目页 `29,632` 字节（同字节、`md5` 同值 `bfe01090`）。 [附录 112](details.html) |"
)
OVER["R42-70"] = (
    "|🟢 **`Mistral` `Mistral 5 Nano` / `Flash` 开放权重（**代号 `NemoChonk` · `Nano 95B` 总参 / `7B` 激活、`Flash 422B` / `24B` 激活 · `1M` 上下文 · 多模态 + agentic + reasoning + coding · 与 `NVIDIA` 联合、`Mistral Ecosystem Open-Weight 5`（改版 `MIT`）**）**"
    "| **无截止日（开放权重；`license: other` 须读原文，模型托管商 / 大营收公司须另签）** "
    "| 🟢 **`HF` 仓 `mistralai/NemoChonk-Nano-95B-A7B-Preview`（`created 12/16 13:29Z`、`downloads 52,407`（`+2,589`）、`likes 2,895`（`+93`，详情口径；列表 `2,868`）、`lastModified 2026-12-21T09:41:08Z`）与 `…-Flash-422B-A24B-Preview`（`downloads 12,088`（`+538`）/ `likes 1,040`（`+44`，详情口径；列表 `1,036`）、`lastModified 12/18 17:04:41Z`），均 `gated false`**；`OpenRouter` 两条 `mistral-5-flash` `$0.084`/`$0.24`、`mistral-5-nano` `$0.042`/`$0.12` 本期未再动，`is_open_weight` 为 `true` —— **权重免费下载、API 按量付费、未进免费池**。 [附录 112](details.html) |"
)
OVER["R42-71"] = (
    "|🟢 **`Google` `EmbeddingGemma for Biomedicine` 开放权重（**医疗多模态嵌入 · 文本 `270M` / 图文 `440M` / 统一 `740M`（含 `300M` 音频编码器）· `768` 维 · `8192` 上下文 · `HAI-DEF Terms of Use`**）**"
    "| **无截止日（开放权重；`license: other` → `HAI-DEF Terms`，须读原文）** "
    "| 🟢 **`google/embeddinggemma-biomed`（`created 11/20 23:42Z`、`lastModified 12/17 16:52Z`、`downloads 2,565`（`+104`）/ `likes 454`（`+28`）、`16` 文件、`safetensors.total 744,371,512`）；端侧 `litert-community/…-740m-litert-lm` `71` 下载（`+2`）/ `4` 赞（`0`）、`5` 文件；`ggml-org/…-GGUF` `4,118` 下载（`+113`）/ `3` 赞（`0`）、`6` 文件（三仓 `lastModified` 仍 `12/17`）**。 第 `10` 天三仓续涨、主仓点赞 `+28` 为本期 `27` 单位最大；官方博客 `Dec 17, 2026` 自报 `33` 项基准中 `32` 项超基线。 [附录 112](details.html) |"
)
OVER["R42-72"] = (
    "|🟢 **`Meta` `Muse Glimmer 1.5 30B` 开放权重（**`30B` dense · `BF16 29.8B` · `Apache-2.0` · 文本 + 图像 + 视频 → 文本 · `1M` 上下文（`OpenRouter` 模型级）**）**"
    "| **无截止日（开放权重；`Apache-2.0`）** "
    "| 🟢 **`meta-models/Muse-Glimmer-1.5-30B`（`created 12/10 21:32:05Z`、`lastModified 12/18 21:19:44Z`、`downloads 83,905`（`+8,967`）/ `likes 2,107`（`+135`，详情口径；`?author=meta-models` 列表 `74,938`/`2,064`、`?search=…-GGUF` 列表 `74,938`/`2,085` —— 下载数均冻结在上期详情值，以详情为准）、`24` 文件、`gated false`、`BF16 29,776,626,688`、`apache-2.0`）；同族 `8` 仓合计 `2,269,467`（`?author=` 一份清单逐仓相加），其中 `GGUF` 单仓 `1,864,719` / `548`（`+120,730`）、`ExecuTorch` `128,094` / `21`、`NVFP4` `33,927` / `440`（`?search` 列表 `443`）、`INT4` `9,228` / `66`、`assistant` `123,772` / `31`、`NVFP4-assistant` `18,650` / `17`、`INT4-assistant` `7,172` / `17`；`GGUF ÷ 主仓 ≈ 22.22×`；`OpenRouter` `meta/muse-glimmer-1.5` 输入 `$0.30 → $0.29`（`−3.3%`）、`top_provider` 上下文 `1,048,576 → 262,144`、`max_completion 943,718 → 65,536`**。 [附录 112](details.html) |"
)
OVER["R42-73"] = (
    "|🟢 **`Prime Intellect` `INTELLECT-4` 开放权重（**`284B` MoE / `13B` 激活 · `MIT` · `1M` 上下文 · 递归语言模型（`RLM`）· 由 `DeepSeek-V4-Flash-Base` 后训练**）**"
    "| **无截止日（开放权重；`MIT`）** "
    "| 🟢 **`PrimeIntellect/INTELLECT-4`（`created 12/18 04:49:23Z`、`lastModified 12/24 13:24Z`（北京 `12/24 21:24`，早于本期窗口）、`downloads 4,590`（`+472`）/ `likes 310`（`+30`）、`safetensors.total 284,334,567,511`、`55` 文件、`gated false`）；同批 `…-BF16`（`created 12/19 01:22:38Z`、`lastModified 12/24 13:24Z`、`downloads 840`（`+101`）/ `likes 9`（`+3`））。`OpenRouter` `prime-intellect/intellect-4` `$0.10`/`$0.40`、`:free` `$0`/`$0`、`1M` 本期未动**。 [附录 112](details.html) |"
)
OVER["R42-74"] = (
    "|🟢 **`Nex-AGI` `Nex-IC` 开放权重（**半导体 IC 设计多模态 Agent · `MIT` · 约 `749B`（`F8_E4M3` 约 `747B`）· `262,144` 上下文 · 基座 `DeepSeek-V4.1-Flash-1017`**）**"
    "| **无截止日（开放权重；`MIT`）** "
    "| 🟢 **`nex-agi/Nex-IC`（`created 12/14 15:12:14Z`、`lastModified 12/17 01:19:48Z`（本期未动）、`downloads 675`（`+50`）/ `likes 12`（`+1`）、`68` 文件、`safetensors.total 748,979,953,264`）；同族 `nex-agi/Nex-IC-Flash`（`created 12/14 15:12:15Z`、`lastModified 12/16 08:57:49Z`、`downloads 282`（`+17`）/ `likes 10`（`0`）、`135` 文件、`safetensors.total 179,999,981,459`、`license: other`）；`OpenRouter` `nex-agi/nex-ic` `$0.60`/`$2.40`、`262,144` 上下文本期未动**。 [附录 112](details.html) |"
)
OVER["R42-75"] = (
    "|🟢 **`NVIDIA` `Nemotron-Labs-Cascade-3-30B-A3B` 开放权重（**`31.6B` `BF16` · MoE · `reasoning` / `agentic-coding` / `tool-use` · `license: other` → `openmdw-1.1`**）**"
    "| **无截止日（开放权重；`openmdw-1.1`，须读原文）** "
    "| 🟢 **`nvidia/Nemotron-Labs-Cascade-3-30B-A3B`（`created 12/18 05:31:50Z`、`lastModified 12/23 22:19Z`（未变）、`downloads 22,136`（`+1,534`）/ `likes 1,183`（`+79`，详情口径；`?author=nvidia` 列表 `1,183` 同值）、`40` 文件（`0`）、`safetensors.total 31,577,937,344`、`license: other` → `openmdw-1.1`）；本抓次 `OpenRouter` 全量 `496` 条仍无对应 id**。 同组织 `Dory2.0-4B` 三仓第 `5` 期读数见第三章第 `1` 节。 [附录 112](details.html) |"
)
OVER["R42-78"] = (
    "|🟢 **`NVIDIA` `Nemotron-Labs-Dory2.0-4B` 开放权重（**`4B` 级 · 三仓 `BF16` / `NVFP4` / `GGUF` · `license: other` · `108` 期首见**）**"
    "| **无截止日（开放权重；`license: other` 须读原文）** "
    "| 🟢 **生效中（第 `5` 期）。** 三仓详情（本期重取）：`…-GGUF` `122,439` / `425` 赞（`+38,783` / `+73`；`created 12/22 16:14:25Z`、`lastModified 12/22 17:52:49Z`、`13` 文件、`license other`、`usedStorage 16,489,428,380`）；`…-NVFP4` `3,214` / `64` 赞（`+772` / `+6`；`created 12/20 00:57:35Z`、`22` 文件、`3,055,869,248`、`usedStorage 3,518,897,840`）；`…-BF16` `7,023` / `280` 赞（`+1,606` / `46`；`created 12/20 00:56:37Z`、`21` 文件、`4,116,202,816`、`usedStorage 8,251,732,520`）；三仓合计 `132,676` / `769`；**`?author=nvidia` 列表 `122,439`/`425`、`3,214`/`64`、`7,023`/`280` 与详情逐项相等（上期列表-详情差 `27,402` / `32` 消失）**。 [附录 112](details.html)  |"
)
OVER["R42-79"] = (
    "|🟢 **腾讯混元 `Hy4.1 flash` 开放权重（**`220.26B` 实测总参（`safetensors`）/ `INT4` 量化 `91.74B` · `151` 个文件 · `1M` 上下文（`OpenRouter`）· `Tencent Hy License`**）**"
    "| **无截止日（开放权重；`license: other` → `tencent-hy-license`，须读 `LICENSE` 原文）** "
    "| 🟢 **生效中（首记 · 第 `4` 天）。** `HF` 两仓：`tencent/Hy4.1-flash`（`created 12/22 12:27:47Z`（北京 `12/22 20:27`，**早于本期窗口**）、`lastModified 12/24 08:06:30Z`（北京 `12/24 16:06`，**早于窗口、本期未变**）、`downloads 6,320` / `likes 432`（`+1,551` / `+56`；详情口径；`?author=tencent` 列表 `4,769`/`424` —— 下载数冻结在上期详情值）、`151` 文件、`safetensors.total 220,257,630,765`、`image-text-to-text`、`gated false`、`usedStorage 440,536,118,384`）；`tencent/Hy4.1-flash-INT4`（`created 12/22 12:28:13Z`、`lastModified 12/24 08:06:46Z`、`3,908` / `46`（`+464` / `+8`）、`151` 文件、`91,736,046,125`、`usedStorage 215,394,008,328`）；两仓合计 `10,228` / `478`；第三方 `RadixArk/Hy4.1-flash-NVFP4`（`created 12/22 16:15:19Z`、`4` / `2`）不计入官方两仓。 `OpenRouter` `tencent/hy4.1-flash` `$0.035`/`$0.1405`、`1M`、`is_open_weight true` 未动；`:tee` 三项各 `+300.0%`（见第一章第 `1` 节）。 [附录 112](details.html) |"
)
OVER["R42-80"] = (
    "|🟢 **智谱 `zai-org/GLM-5.4` 开放权重（**首个 `Loop Transformer` 旗舰 · `GlmLoopForConditionalGeneration` / `model_type glm_loop` · `292` 文件 / `282` 分片 · `mxfp8` · `arXiv 2602.15763`**）| **无截止日（开放权重；`license: other` 须读原文）** "
    "| 🟢 **生效中（首记 · 第 `3` 天）。 主仓 `downloads 14,124`（`+2,272`）/ `likes 1,004`（`+111`）、`created 12/1 12:44:53Z`、`lastModified 12/23 15:32:13Z`、`753,985,860,610`、`gated false`；`BF16` `18,256`（`+2,962`）/ `102`（`+39`）、`FP8` `6,383`（`+1,793`）/ `23`（`+2`），三仓合计 `38,763` / `1,129`；`?author=zai` `30` 条、`?search=GLM-5.4` `30` 条（社区 `27` 条，首位 `AtomicChat/…Uncensored-GSQ-RCO-GGUF` `37,926` / `199`）；`OpenRouter` `$1.4`/`$4.4`、`1M`；`Devin` 已上 `GLM-5.4` High/Low/Max。 [附录 112](details.html) |"
)

idx_map = {}
for k, v in OVER.items():
    t, n = k.split("-")
    idx_map[int(n) - 1 + (0 if t == "R41" else len(r41o))] = v

for i, v in idx_map.items():
    assert v.startswith("|") and v.endswith("|"), i
    assert "[附录 112](details.html)" in v, i
    bumped[i] = v

# needles 从 111 期原行首列取，避开 bump 改动的数字
def col1(r):
    return r.split("|")[1]

def needle_of(o, b, allc):
    # 最长公共前缀，截到可用且唯一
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
out.append('"""112 期第四章整行改写（R41 / R42）与表末补入（NEW41 / NEW42）。自动生成，勿手改。"""')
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
    o = col1(r41o[i - len(r41o)]) if False else col1(orig[i])
    b = col1(bumped[i])
    nd = needle_of(o, b, allc)
    assert nd in b, (nd, b[:50])
    out.append("    (%r,\n     %r)," % (nd, bumped[i]))
out.append("]")
out.append("")
out.append("NEW41 = []")
out.append("NEW42 = []")
out.append("")
io.open("b112_rows.py", "w", encoding="utf-8", newline="\n").write("\n".join(out))
print("written rows: R41=%d R42=%d overrides=%d" % (len(r41o), len(orig) - len(r41o), len(OVER)))
