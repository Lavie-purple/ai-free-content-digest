# -*- coding: utf-8 -*-
"""109 期第四章整行改写（R41 / R42）与表末补入（NEW41 / NEW42）。

约定：needle 匹配克隆后的 108 期行首格；替换行里已是 109 期最终天数（build 先做全局推进、再替换）。
状态列去链接去空白后必须 ≤ 200 字（lint_table R1）。
"""

R41 = [
    ("`Qoder` 国际版 / 国内版",
     "|⚪ **`Qoder` 国际版 / 国内版 `MiniMax M4` 每日限免（**活动 `12/8 01:00`–`12/12 24:00`（北京）· 每日专属额度内按 `0×` 计费、不消耗任何 `Credits` · 超额按限时 `8` 折 `0.16×` 续用**）**| **`12/12` 24:00（官方逐字「至 2026 年 12 月 12 日 24:00」· 已过 `11` 天 `18` 小时 `7` 分）** | ⚪ **已结束（`12/13 00:00` 收口，已过 `11` 天 `18` 小时 `7` 分）。 两版活动页 `304,124` / `294,923` 字节（`+3,743` / `+4,263`、`md5` 变、未摘页）、可见文本 diff 为空、词频全同（原始 HTML `已结束` `.com` `20` 处 / `.cn` `10` 处、`12 月 12 日` 各 `4` 处、`MiniMax M4` 各 `65` 处）；每日额度 `00:00` 重置不结转、过期不能补领。 [附录 109](details.html) |"),

    ("`fal` 上线阿里 `HappyWan`",
     "|🟢 **`fal` 上线阿里 `HappyWan`（**`Wan 3.0` 之后的新视频模型 · 单次最长 `45` 秒一致视频 / 最多 `70` 个参考 · 登录送 `2` 段 `480p` · 首 `7` 天 `5` 折**）**| **`12/21`（付费计划内额度领取截止，官方页逐字 `Everyone on a fal plan by December 21`、未给时刻 · 已过 `3` 天、文案未撤；`101` 期按旧文案 `December 14` 写）** | 🟢 **生效中（领取日已过、页未改，第 `17` 天）。 免费 `2` 段仍在页（第 `17` 次复核）；`250` 段 `720p` 文案 `by December 21` 未撤（`to use by January 31` 不变）、页 `532,728` 字节（`+1,380`、`md5` 变、可见文本 diff 为空；`December 21` `4` / `January 31` `4` / `250` `12` / `480p` `7` / `Muse Video 2` `8` 处 全同）**。 `5` 折不是免费，额度不结转。 [附录 109](details.html) |"),

    ("`Cognition Devin` 的 `SWE-2.1` 限免",
     "|⚪ **`Cognition Devin` 的 `SWE-2.1` 限免（**付费档 `Pro`/`Max`/`Teams` **无截止日** · 试用档已到期**）**| **`12/9` 15:59（仅试用档 · 已过 `15` 天 `2` 小时 `8` 分；付费档无截止日）** | ⚪ **试用档已收口（`12/8 23:59 PT` ＝ 北京 `12/9` 15:59）。 官方页仍写 `through December 8, 2026`（未改过去时）、`free with no end date` 仍 `6` 处、`no end date` 仍 `6` 处；页 `744,660` 字节（同字节、`md5` 变）。 `pricing` 页 `404` 第 `14` 期（`504,315` 字节响应体）。 [附录 109](details.html) |"),

    ("腾讯混元 `Hy4 flash` · `WorkBuddy`",
     "|🟠 **腾讯混元 `Hy4 flash` · `WorkBuddy` 限时免费（**`220.25B` 实测总参（含 `64B` Engram）/ 激活 `11.3B` + `0.43B` / `1M` 上下文 · 官方口径「`11/30` 前」**）**| **`12/31`（官方公众号逐字「延期至 `12月31日`」· 距今 `7` 天）** | 🟢 **生效中（第 `44` 天）。 官方原文逐字「延期至 `12月31日`」，另附两条边界：图片/视频任务切模型照扣积分、每日额度分级触顶可耗积分**。 三仓 `29,200` / `3,790` / `3,135`（合计 `36,125`，`−649`）、`likes` `626` + `29` + `30`（`685`，`+5`）—— **三仓全跌**；三仓 `lastModified 12/23 12:35–12:38Z`（北京 `12/23 20:35–20:38`，窗口内）。 [附录 109](details.html) |"),

    ("百度 `ERNIE 5.5 Flash Preview` 发布",
     "|🟢 **百度 `ERNIE 5.5 Flash Preview` 发布（**`280B` 总参 / `14B` 激活 / `1M` 上下文 · 官方逐字「权重将于 `11月25日前` 开源」· `Apache-2.0`**）**| **`11/25` 前（官方逐字 `权重将于11月25日前开源` —— 是「前」不是「当天」· 已过 `31` 天）** | ⚪ **已兑现（`11/23 17:00` 上线三仓，已过 `31` 天）。 三仓 `30,491` / `3,450` / `6,533`（合计 `40,474`，`+859`）、`likes` `438` + `21` + `18`（`477`，`0`）。 `?author=baidu` 仍 `43` 仓**；**`OpenRouter` 全量 `490` 条内 `ERNIE` 只有付费 `baidu/ernie-5.5-flash-preview`（`$0.28` / `$1.13`、缓存 `$0.028`、`1,024,000` 上下文、`is_open_weight true`）与 `baidu/ernie-light-dt-1.0-intl`，`:free 14` 里无 `ERNIE` 条目（`105` 期误写已在 `106` 期纠正）**。 [附录 109](details.html) |"),

    ("MiniMax `H3-Image` `4K` 生图限时",
     "|🟠 **MiniMax `H3-Image` `4K` 生图限时 `5` 折（**官方定价页横幅逐字「4K 生图限时 5 折」· 要求最终交付图片宽 × 高 ≥ 1660 万像素**）**| **`11/18 00:00`（北京 · 旧版逐字「即日起至 2026 年 11 月 18 日 00:00」· 已过 `36` 天）** | ⚪ **旧版已过期（`11/18 00:00` 到期）；现行版本是第二版（无截止日、`1660` 万像素门槛），见 `4.2`。 本行只记「旧版过期」。** 第二版第 `36` 天、页 **`289,188` 字节（同字节、`md5` 变；`www.minimaxi.com/pricing` 促销口径未变：`1660` `2` 处、`2026-11-18` `0` 命中、`4K` `14` 处、`5 折` `4` / `5折` `12` 处）**；**横幅撤 ≠ 折扣停；同字节 + `md5` 变只说明文件换过**。 截止日不跨版本。 [附录 109](details.html) |"),

    ("Runway 平台 `Kling 4.0` 五折",
     "|🟠 **Runway 平台 `Kling 4.0` 五折（**`promoBanners` 数组第三条 · 逐字 `25% off on every plan through November 30`**）**| **`11/30`（官方逐字 `through November 30` · 已过 `23` 天 `10` 小时 `12` 分）** | 🟠 **本抓次页面未再读到（已过 `23` 天 `10` 小时 `12` 分）。** 页 `1,229,552` 字节（`−122,157`）、`md5` 变；`promoBanners` `0` 处、`Kling 4.0` `0` 处、`25% off` `0` 处、`November` `0` 处、`through November 30` `0` 处；`Kling` `18 → 7`、`Kling 4.5` `5` / `Seedance 2.6` `4` 仍在。 同抓次两次抓取字节不同（`1,229,552` / `1,261,568`）、可见 diff 为整站导航改版 → 只写「本抓次未读到」，**不写「活动下架」**（避坑 `467`）。 [附录 109](details.html) |"),

    ("Runway 企业版「最多",
     "|🟠 **Runway 企业版「最多 `2` 个月用量免费」（**官方横幅逐字 `Enterprises get up to 2 months of usage free. Sign by 12/31.`**）**| **`12/31`（官方逐字 `Sign by 12/31`；`expiresAt 2027-01-01T05:00:00Z` ＝ 北京 `1/1 13:00` · 距今 `7` 天）** | 🟠 **本抓次页面未再读到横幅（距原截止 `7` 天）。 可见文本 `up to 2 months` `0` 处、`Sign by 12/31` `0` 处（`108` 期可见 `2`/`2`、原始 HTML 双份 `4`/`4`）；页 `1,229,552` 字节（`−122,157`）、`md5` 变、导航改版；同抓次两次抓取字节不同（`1,229,552` / `1,261,568`）—— 三要件口径未变、仍缺两个（`up to` 是上限、`terms` 页此前 `404`）**。 [附录 109](details.html) |"),

    ("免费档三个第三方模型",
     "|🟠 **`Google Antigravity` 免费档三个第三方模型 `11/30` 移除（`Claude Sonnet 4.6` / `Claude Opus 4.6` / `GPT-OSS-120B`）**| **`11/30`（官方脚注逐字 `Will be removed on November 30, 2026.` · 已过 `24` 天，本期为执行后第 `19` 期读数）** | ⚪ **已执行（第 `19` 期读数）。 `/pricing` 连续第 `10` 期 `200`（`344,110` 字节（`−685`）、`md5` 变；可见 diff 为语言选择 / 导航）：个人档 `data-tier=freeAndPlus`、`$0/month`、`Models included` `2` 个（`Gemini Helium` + `Gemini Hydrogen`）、`Baseline agent quota refreshed weekly`；`Gemini Helium` `7` 处 / `Gemini Hydrogen` `7` 处 / `Models included` `6` 处；`Will be removed` `0` 处、`Gemini 4 Hydrogen` `0` 命中** —— **三个第三方模型已不在页面**；**`ag_home` 本期 `000`（`0` 字节）**，不能作旁证。 [附录 109](details.html) |"),

    ("科研 / 安全 6 个月免费档",
     "|🟡 **`Google Antigravity` 科研 / 安全 6 个月免费档（**官方逐字 `for 6 months` · **本报告至今唯一一条「官方明写期限 + 明写条件」的免费额度**）**| **6 个月（官方逐字 `free of charge for 6 months` · 起点是获批日，非固定日历日）** | 🟡 **以申请通过为准（官方逐字 `free of charge for 6 months`，未给统一截止日）。 `/pricing` 本期 `200`（`344,110`、`−685`、`md5` 变）、免费档 `2` 个模型（`Gemini Helium` + `Gemini Hydrogen`）；个人档 `$0/month` 与 `Models included` 两行均在，周配额只写 `Baseline agent quota refreshed weekly`；`ag_home` 本期 `000`（`0` 字节）。 [附录 109](details.html)** |"),

    ("微信小程序（云开发）送",
     "|🟢 **微信小程序（云开发）送 `10` 亿 Token + `10` 万张生图（**聚合层逐字 · 限云开发内、需实名 · 生文 `hy4-flash`/`hy4`/`DeepSeek V4.1 Flash／1017`、生图 `hy-image-v3.5-preview`**）**| **`12/31`（聚合层逐字「到 `12月31日`」· 距今 `7` 天）** | 🟢 **生效中（`AIHOT` 羊毛页仍在，核实日随全页转向 `12/24`，上期为 `12/23`）。 卡面列 `生文：hy4-flash、hy4、DeepSeek V4.1 Flash／1017`、`生图：hy-image-v3.5-preview`，`hy4-preview` `0` 命中 —— **模型清单未变，活动到 `12/31` 没变**。 [附录 109](details.html) |"),

    ("电信星辰 `MaaS` 领",
     "|⚪ **电信星辰 `MaaS` 领 `10` 亿 Token（**`Xing4.1-Preview` · 每账号限领一次 · 电脑端核销**）**| **`12/15`（聚合层逐字「到 `12月15日`」· 已过 `9` 天）** | ⚪ **已结束（`12/15` 23:59 期满，已过 `9` 天）。 `AIHOT` `12/24` 页 `57` 项（`0`）/ `¥811`（`0`），卡册 `57` 张；`12/15` 三张到期卡仍不在页。 `Xing4.1-Preview` 权重 `11/25` 已开放（`apache-2.0`、`59` 文件）、`18,789` 下载（`−1,490`）/ `1,286` 赞（`−1`）；**官方 `MaaS` 页仍未核到**（第 `11` 期缺口）。 「中国电信星辰免费领 `1` 亿 Token」是另一张新卡、无 `validThrough`，不与本行合并。 [附录 109](details.html) |"),

    ("`Skydive` 假期促销",
     "|🟢 **`OpenAI` `Skydive` 假期促销（**`ChatGPT Plus`（EEA / 英国 / 瑞士以外）· `ChatGPT Business` 标准席 · 每周最多 `60` 分钟 `Default` 速度 · 自动灰度**）**| **`2027-01-02 10:00 PT`（官方帮助中心逐字 `until January 2, 2027, at 10 a.m. PT` ＝ 北京 `1/3 02:00` · 距今 `10` 天）** | 🟢 **生效中（`60` 分钟/周、`Default` 速度，促销期至 `2027-01-02 10:00 PT`；第 `5` 天条款未改）。 `ChatGPT Plus`（EEA / 英国 / 瑞士以外）与 `ChatGPT Business` 标准席自动获得，`don't need to sign up, make a purchase, or click the offer`；`Pro 100 / 200 / 500` 与 `Business Premium` 本来就有；未升级者到期失去访问、剩余分钟不保留（`even if you have minutes left`）；`macOS 26` 或更高 / Windows（`12/18` 更新）。 帮助页 `115,446`（`+697`）、促销页 `75,581`（`−1`），`January 2, 2027` / `one hour each week` / `10 a.m. PT` / `automatically` / `need to sign up` / `60 minutes` 逐项同值；产品页 `431,246`（`+1,009`）**。 [附录 109](details.html) |"),
]

R42 = [
    ("OpenAI `GPT-6.3 Astra` 发布",
     "|🟡 **OpenAI `GPT-6.3 Astra` 发布（`Plus`/`Pro`/`Business`/`Edu`/`Enterprise`，**无 `Free`** · `1.05M` 上下文 · 原生音视频输入**）**| **无截止日（模型发布；无免费档配额）** | 🟡 **第 `13` 天。** 发布页 `584,041` 字节（`+442`）、整页 `Free` / `free` `0` 命中、`Skydive` `0` 命中、`Plus` 原始 HTML `4` 处、`Pro` 原始 HTML `33` 处；可用性段仍只列五档；`3×` 只覆盖 `Plus`/`Pro`/`Business`；API `$8`/`$40` 未变；`openai.com/pricing` `864,706` 字节（`+381`，`Free` `2` 处、`Skydive` `2` 处、`free` `9` 处）。 `$200` 档 `2,650` 任务为聚合层口径，**未在一手页核到**。 [附录 109](details.html) |"),

    ("`TouchWAM` 触觉灵巧操作模型",
     "|🟢 **`TouchWAM` 触觉灵巧操作模型全栈开源（**破晓智能 `PHANES AI` × 哈工大（深圳）· `8,048` 小时跨本体预训练 · 四项仿真基准与十项真机任务第一**）**| **无截止日（开放权重；`4` 个 `apache-2.0`、`1` 个 `license:other`）** | 🟢 **第 `7` 期（媒体 `12/10 16:54`，仓比公告早 `6` 天 `22` 小时）。** 本期 `?author=PHANES-AI` 取回 `5` 仓：`TouchAnything-v2` `0` / `6` 赞（`+1`）、`TouchWAM-Pretrain` `187`（`+16`）/ `12` 赞（`0`）、`TouchWAM-DexJoCo-VA` `136` / `4`、`TouchWAM-HandsOn` `99` / `2`、`TouchWAM-UniVTAC` `0` / `3`（后三仓首次取数）；两仓 `lastModified` 仍 `12/21 15:02Z`。 **`Infra` 未核到独立仓；基准为官方自报。** [附录 109](details.html) |"),

    ("`Cognition Devin` `SWE-2.1` 付费档长期免费",
     "|🟢 **`Cognition Devin` `SWE-2.1` 付费档长期免费（**`Pro`/`Max`/`Teams` · `Devin Desktop` 与 `Devin CLI` · 官方逐字 `free with no end date`**）**| **无截止日（官方逐字 `no end date`；`Devin cloud` 会话与 `Ultrafast` 不参与）** | 🟢 **生效中（第 `7` 期）。 官方页把付费档与试用档分开写：付费档免费且无截止；试用档 `12/8 23:59 PT` 止、其后 `$0.50`/`$2.50`/`$0.05` 至 `2027/1/30`。 页 `744,660` 字节（同字节、`md5` 变）、`through December 8` `2` 处、`free with no end date` `6` 处、`no end date` `6` 处；`pricing` `404` 第 `14` 期。 本报 `093` 曾把试用档条款当成整条活动（`103` 期纠错第 `1` 条）。 [附录 109](details.html) |"),

    ("亚马逊 `Ergo` 开放权重",
     "|🟢 **亚马逊 `Ergo` 开放权重（**`1.1T` 总参 / `55B` 激活 / `1M` 上下文 · `MXFP4` `626 GB` 起 · 自有许可可商用**）**| **无截止日（开放权重；三档精度同时公开）** | 🟢 **三仓 `82,929` / `9,605` / `8,754`（合计 `101,288`，`+3,214`）、`likes` `3,445` + `156` + `46`（`3,647`，`−1`）**。 **回补第 `12` 期三仓续涨（`+2,887` / `+204` / `+123`），`likes` 首次回落 `−1`；另 `nvidia/Amazon-FMR-Ergo-NVFP4`（`738`（`+150`）/ `9` 赞（`+1`）、`46` 文件、`632,030,853,888`、`license other`）是量化派生、不计入三仓**；许可可商用，**`MaaS` 年营收超 `$20M` 须另签**。 [附录 109](details.html) |"),

    ("百度文心 `Unlimited-SVG` 开放权重",
     "|🟢 **百度文心 `Unlimited-SVG` 开放权重（**约 `0.5B` 激活 · 图片转可编辑 `SVG` · `MIT` · 单分片 · 本地可跑**）**| **无截止日（开放权重，无活动期；建仓与更新时间只写在状态列）** | 🟢 **生效中（第 `20` 期 · 续涨）。 `downloads 63,879`（`+2,301`）/ `likes 3,644`（`+28`）、`20` 文件、`MIT`、单分片**；`lastModified 12/16 07:41Z` 未变、`created 11/25 03:40Z`。 **读数统一以落盘 JSON 为准**；**总参未读出，不写。** [附录 109](details.html) |"),

    ("智谱 `AutoClaw` 小红书分享活动",
     "|🟢 **智谱 `AutoClaw` 小红书分享活动（**关注官方号 ＋ 发帖 · `10M` Tokens 档**）**| **未公布（按周发放）** | 🟢 **`M11W8` 第 `10` 天 `404`、`M11W9` 第 `8` 天 `404`**；索引页 `72,494` 字节**十三期同值、`md5` 同值**、列表仍只有 `M11W1`–`M11W4`。 **`M11W5`–`M11W8` 连续四周 `404`（`11/23`–`12/20`，按 `M11W8` = `12/14`–`12/20` 反推）**；`M11W5` `404` 第 `33` 期。 [附录 109](details.html) |"),

    ("`OpenRouter` 免费档",
     "|🟢 **`OpenRouter` 免费档（**官方 API 目录口径 · `490/17/14/18`**）**| 未公布（动态目录） | 🟢 **`490`（`+2`）：进 `2`（`tencent/hy4.1-flash`、`scaledown/toolcall-fast`）/ 出 `0` / 留 `488`；`max_price=0` `17`、`:free` `14`、`prompt=0` `18`、`:batch` `94`、`:tee` `21` 五格全平；零价 `18` 与 `:free 14` 逐条不变（`zero diff` / `free diff` 均空）。 同抓次 `pricing` 字典 `19` 行变动（`18` 行数字 + `1` 行仅字段 `meta/muse-ember`；`3` 行是 `~` 别名、独立 `16` 条）：`1214` 输入 `−41.2%` / 输出 `−78.3%` / 缓存 `+50.0%`、`hy4-flash` 三项 `−50.0%`、`kimi-k3.1-pro` 输入 `+30.5%`、`gemma-4-26b-a4b-it` 三项 `+17.6%`；另 `12` 处非价格字段（`top_provider` `10` 处 ＋ `expiration_date` 撤销 `2` 条 → 全量 `28 → 26`；`is_moderated` `146 → 145`）。 [附录 109](details.html) |"),

    ("`OpenCode` 免费模型清单",
     "|🟡 **`OpenCode` 免费模型清单（`Free models` 段 `10` 条）**| **未公布（`limited time` 均无结束日）** | 🟡 **`135,702` 字节（`−407`、`md5` 变）、免费段 `11 → 10` 个唯一 `id`（`subq-savant-1.4-free` 出池；`hy4-flash-free` 的 `id` 未变、展示名由 `Hy4 flash Free` 改成 `Hy4.1 flash Free`，`3` 处）**。 原始 HTML `-free` `12 → 11` 处、`limited time` `16 → 15` 处、`Free models` `4` 处、`claude-opus-5-6` / `claude-sonnet-5-6` 各 `1` 处。 [附录 109](details.html) |"),

    ("`AIHOT` 的「Token 羊毛」",
     "|🟡 **`AIHOT` 的「Token 羊毛」免费额度聚合页（**第三方聚合层 · 逐项标注核实日**）**| **未公布（动态页面）** | 🟡 **`57` 项（`0`）/ `¥811`（`0`）/ 页 `195,024`（`+455`）/ 卡册 `57`**。 **集合比对 `108`/`109` 的 `Offer.name`：`in` `1`、`out` `1` —— 同一张卡改名（`OpenCode 限时免费用 Hy4.1 flash…` 替换 `…Hy4 flash…`）**；按卡片首日期解析：核实日 `12/24` `38` 张、`12/31` `9`、`12/23` `3`、`12/9` `2`、`12/16` / `12/11` / `12/5` / `3/31` / `12/21` 各 `1`；页内 `12月24日核实` 字符串 `45` 次（差 `7`，第二章第 `1` 节）；**只引页面自报折算 `¥811`（`0`），不配平**。 [附录 109](details.html) |"),

    ("`Google Antigravity` 个人免费档",
     "|🟢 **`Google Antigravity` 个人免费档（**官方定价页逐字 `$0/month` · 免费档 `Models included` `2` 个模型**）**| **未公布（长期免费档）** | 🟢 **`/pricing` 连续第 `10` 期 `200`（`344,110` 字节（`−685`）、`md5` 变；可见 diff 为语言选择 / 导航）：免费档 `$0/month`、`Models included` 列 `Gemini Helium` + `Gemini Hydrogen`（`2` 个）、`Baseline agent quota refreshed weekly`**；整页 `Gemini Helium` `7` / `Gemini Hydrogen` `7` / `Models included` `6` / `$19.99` `1` / `Gemini Neon` `8` / `Gemini Carbon` `8` / `Orchestrator` `6` / `Claude Sonnet` `6` / `Claude Opus` `6` 处；`Gemini 4 Hydrogen` `0` 命中、`Will be removed` `0`、`freeAndPlus` `1`；**`ag_home` 本期 `000`（`0` 字节）**。 [附录 109](details.html) |"),

    ("`thinkingmachines/Inkling-2-Mini` 开放权重",
     "|🟢 **`thinkingmachines/Inkling-2-Mini` 开放权重（**`26.4B` 总参 / `3.4B` 激活 · 预训练基座同期开放**）**| **无截止日（开放权重）** | 🟢 **`552,678`（`−12,740`）/ `4,839` 赞（`+45`，详情口径；`?author=tmlab` 列表 `4,830`）**；同族 `Inkling-2-Mini-Base` **`created 12/9 21:59:57Z`、`apache-2.0`、`14,564` 下载（`+789`）/ `696` 赞（`+3`，详情口径；列表 `695`）**。 [附录 109](details.html) |"),

    ("腾讯混元 `Hy4 flash` 开放权重",
     "|🟢 **腾讯混元 `Hy4 flash` 开放权重（**`220.25B` 实测 · 激活 `11.3B` + `0.43B` · `1M` · `Tencent Hy License 1.0`**）**| **无截止日（权重永久开放；许可证 `§10` 有商用门槛，不是时间门槛）** | 🟢 **三仓 `29,200` / `3,790` / `3,135`（合计 `36,125`，`−649`）、`likes` `626` + `29` + `30`（`685`，`+5`）**。 **三仓全跌（`−349` / `−196` / `−104`）；全族五仓合计 `53,474`（`−742`）；三仓 `lastModified 12/23 12:35–12:38Z`（窗口内）**。 许可 `Apache 2.0` 派生 + `§10`：对外 `MaaS` 过 `$50M` 或 `1` 亿 `MAU` 须另签。 [附录 109](details.html) |"),

    ("腾讯混元 `Hy4`（旗舰",
     "|🟢 **腾讯混元 `Hy4`（旗舰 · 非 `flash`）开放权重（**`770B` 总参 / 激活 `49B` + 视觉 `1.23B` · `1M` · `78` 层 · `256` 路由专家取 `top-8` ＋ `1` 共享 · `Tencent Hy License`**）**| **无截止日（权重永久开放；`license: other` → `Tencent Hy License`，须读 `LICENSE` 原文）** | 🟢 **（`075` 期补登）两仓 `Hy4` / `Hy4-base` 为 `15,335` / `2,014`（合计 `17,349`，`−93`）、`likes` `202` + `13`（`215`，`0`）**。 **`Hy4` 涨 `+9`、`Hy4-base` 跌 `−102`；`Hy4` 点赞 `202` 连续持平**；**`BF16` 约 `1.5TB`、`FP8` 约 `770GB` —— 开放≠可本地跑**；量化走 `AngelSlim/Hy4-GGUF`。 [附录 109](details.html) |"),

    ("Phai-A1-35B-1M",
     "|🟢 **范式（`Phai`）`Phai-A1-35B-1M` 开放权重（**`35.1B` 全 `BF16` · `1M` · `Apache-2.0` · 底座 `Qwen3.6-35B-A3B`**）**| **无截止日（权重永久开放）** | 🟢 **（`073` 期补入）`Phai-A1` 本期未单独取；同门 `Phai-M1` `14,506`（`+123`）/ `20` 赞（`+1`）** —— **下载续涨、点赞 `+1`**；`M1` 是 `LTX-2.x Community License`，**同门两个许可不能互套**。 [附录 109](details.html) |"),

    ("阿里 `Qwen4-Max` 发布",
     "|🟡 **阿里 `Qwen4-Max` 发布（**`2.4T` 主干 / 每 token 激活 `71B` + `328B` `N-Gram Embedding` · `1M` 上下文 · 原生视觉 · `$1.5` / `$4.5` 每百万 token**）**| **无截止日（付费旗舰；小尺寸 `Qwen4` 已开源 —— 型号与许可证见状态列）** | 🟡 **小尺寸 `Qwen4` 官方仓 `496,288`（`+20,614`）/ `11,545` 赞（`+217`）、`-FP8` `481,460`（`+12,871`）/ `1,149`（`+1`）、`unsloth` 的 `GGUF` `42,293,579`（`+1,128,704`，`limit=200` 打满）**。 **回补第 `11` 期三项齐涨；`GGUF` 合计 `131,584,602`（`+5,006,873`，`85.2×`）；另 `nvidia/Qwen4-35B-A3B-NVFP4`（`15,328` 下载 / `458` 赞、`27` 文件、`39,858,509,681`）是量化派生、不计入。** [附录 109](details.html) |"),

    ("美团 `LongCat-2.5` 以 `MIT` 公开权重",
     "|🟢 **美团 `LongCat-2.5` 以 `MIT` 公开权重（**`1.6T` 总参 / `48B` 激活 · `1M` 上下文 · 文本 + 图 + 视频 · `231` 个文件**）**| **无截止日（开放权重，官方未给回收 / 下线日）** | 🟢 **已公开。 `downloads` `4,116`（`−101`）、`likes` `143`（`−2`）**。 **同门 `LongCat-2.0` 本期 `1,824`（`−29`）、`likes` `283`（`−1`）—— 两仓同跌、点赞同降**；`083` 起定的规矩是「不解释、只记方向」。 [附录 109](details.html) |"),

    ("腾讯 `Hy4 flash` 进入 `OpenRouter`",
     "| 🟡 **腾讯 `Hy4 flash` 进入 `OpenRouter` 目录（**`tencent/hy4-flash` · **付费**）** | **无截止日（目录标价，未挂 `discount`、无 `:free` 变体）** | 🟡 **（`071` 期补入）`created` 换北京 `11/16 22:18`**。 **本期三项各 `−50.0%`**：输入 `$0.07 → $0.035`、输出 `$0.281 → $0.1405`、缓存 `$0.003 → $0.0015`；`top_provider.context_length` `1,048,576 → 524,288`（模型级 `context_length` 仍 `1M`）、`max_completion_tokens` `65,536 → 471,859`。 **折后才是官方 `0.5` 元 / `2` 元按 `7.1` 折算的一半**（`108` 期曾误写为「当时已五折」，见第五章第 `1` 条）；**汇率 `7.1` 是本报假设**。 |"),

    ("`MiniMax H3-Image` `4K` 五折 · 第二版",
     "|🟠 **`MiniMax H3-Image` `4K` 五折 · 第二版（**新文案无截止日 · 新增「宽 × 高 ≥ `1660` 万像素」门槛**）**| **无截止日（新版文案整句删掉日期：`2026-11-18` / `截止` / `结束` 各 `0` 命中）** | 🟠 **第二版第 `36` 天仍在架。 `www.minimaxi.com/pricing` 本期 `289,188` 字节（同字节、`md5` 变）：`1660` `2` 处、`2026-11-18` `0` 命中、`4K` `14` 处、`5 折` `4` 处 / `5折` `12` 处**。 **横幅撤 ≠ 折扣停；文案里没有任何日期 —— 不替它排日；同字节看 `md5`、字节不可跨页比**（避坑 `421` / `454`）。 [附录 109](details.html) |"),

    ("DeepSeek `V4.1-Flash-1214` 开放权重",
     "|🟢 **DeepSeek `V4.1-Flash-1214` 开放权重（**`MIT` · `763.2B` 总参（`safetensors` 实算）· `1M` 上下文 · `85` 个文件 / `48` 分片**）**| **无截止日（开放权重；官方未给回收日）** | 🟢 **`HF` `created 2026-12-12T15:40:56Z`、`lastModified 2026-12-14T15:00:11Z`、`mit`、`gated false`、`downloads 175,509`（`+22,518`）/ `likes 4,920`（`+176`）、`safetensors.total 763,205,315,794`**。 `OpenRouter` 的 `1214` **输入 `$0.034 → $0.02`（`−41.2%`）、输出 `$0.46 → $0.10`（`−78.3%`）、缓存 `$0.012 → $0.018`（`+50.0%`）**；`1214:batch` `−10.3%` / `−10.7%`；`1214:tee` `−61.8%` / `−21.4%` / 缓存 `−97.3%`；`1017` 缓存 `−1.4%`、`1017:tee` `−30.0%` / `−8.3%`；官方 `deepseek` 新闻与价目两页 `113,924` / `29,608` 逐字节同值（`md5` 同）。 [附录 109](details.html) |"),

    ("`XingChen-AGI` `Xing-VL2.0-Decision-20261215`",
     "|🟢 **`XingChen-AGI` `Xing-VL2.0-Decision-20261215`（**`Qwen3.8-27B` 底座 · 图像多选决策模型 · `26.1B` 总参 · `Apache-2.0`**）**| **无截止日（开放权重；官方未给回收日）** | 🟢 **`created 2026-12-15T12:16:47Z`（北京 `12/15 20:16`、窗口外）、`lastModified 12/15 12:30Z`、`zero-shot-classification`、`48` 文件、`safetensors.total 26,085,330,160`、`usedStorage 52,224,546,216 B`、`downloads 46`（`+2`）/ `likes 0`（`0`）**。 README 自报 `Decision Index 0.3 Public Vision Suite` **`83.84`**（`self-reported`，私有集另行评测）；**只做图像多选分类（`1–255` 个选项），不生成文本、坐标或检测框**。 [附录 109](details.html) |"),

    ("腾讯 `LIVoice-Simul-4B`",
     "|🟢 **腾讯 `LIVoice-Simul-4B`（**流式同传 · `6.3B` · `audio-to-audio` · `gated: auto`**）**| **无截止日（开放权重；官方未给回收日）** | 🟢 **`created 2026-12-14T11:42:36Z`（北京 `12/14 19:42`，`100` 期窗口内漏登、`101` 期补登）、`lastModified 12/17 09:22Z`、`BF16` `6,318,465,280` 参、`usedStorage 15,069,027,174 B`、`27` 文件、`audio-to-audio`、`gated: auto`、`downloads 299`（`+37`）/ `likes 26`（`+1`）**。 卡头 `license: apache-2.0`；**README 为 `gated: auto` 授权制，只记仓元数据、不引文案**。 [附录 109](details.html) |"),

    ("`Perplexity` `Hydra 1 Flash` 开放权重",
     "|🟢 **`Perplexity` `Hydra 1 Flash` 开放权重（**`321B` MoE（`288` 专家取 `8`）· 由 `zai-org/GLM-5.3-Flash` 经异步 RL 后训练 · `MIT` · `FP8-GPTQ` · `328 GB`**）**| **无截止日（开放权重；官方未给回收日）** | 🟢 **`created 2026-12-15T21:06:56Z`（北京 `12/16 05:06`，`101` 窗口内漏登、`103` 期补登）、`lastModified 12/22 22:24Z`、`downloads 2,152`（`+454`）/ `likes 353`（`+36`）、`safetensors.total 321,323,031,390`、`74` 个文件、`gated false`**。 README：纯 RL 后训练（`rank-32 LoRA`、`CISPO`）；自报 `WANDR K=1` 比 `GLM-5.3-Flash` 高 `35pp+`、`Vals AI` 独立评测 `Legal Research Bench v2` `55.77% @ $0.09`（`#1 open-weight`）、`Finance Agent v2.1` `63.52% @ $0.06`。 **权重与边界见第一章第 `3` 条**。 [附录 109](details.html) |"),

    ("`Mistral` `Mistral 5 Nano` / `Flash` 开放权重",
     "|🟢 **`Mistral` `Mistral 5 Nano` / `Flash` 开放权重（**代号 `NemoChonk` · `Nano 95B` 总参 / `7B` 激活、`Flash 422B` / `24B` 激活 · `1M` 上下文 · 多模态 + agentic + reasoning + coding · 与 `NVIDIA` 联合、`Mistral Ecosystem Open-Weight 5`（改版 `MIT`）**）**| **无截止日（开放权重；`license: other` 须读原文，模型托管商 / 大营收公司须另签）** | 🟢 **`HF` 仓 `mistralai/NemoChonk-Nano-95B-A7B-Preview`（`created 12/16 13:29Z`、`downloads 34,632`（`+4,879`）、`likes 2,594`（`+175`，详情口径；列表 `2,529`）、`lastModified 2026-12-21T09:41:08Z`）与 `…-Flash-422B-A24B-Preview`（`downloads 8,832`（`+1,061`）/ `likes 944`（`+58`，详情口径；列表 `912`）、`lastModified 12/18 17:04:41Z`），均 `gated false`**；`OpenRouter` 两条 `mistral-5-flash` `$0.084`/`$0.24`、`mistral-5-nano` `$0.042`/`$0.12` 本期未再动，`is_open_weight` 仍 `false` —— **权重免费下载、API 按量付费、未进免费池**。 [附录 109](details.html) |"),

    ("`Google` `EmbeddingGemma for Biomedicine` 开放权重",
     "|🟢 **`Google` `EmbeddingGemma for Biomedicine` 开放权重（**医疗多模态嵌入 · 文本 `270M` / 图文 `440M` / 统一 `740M`（含 `300M` 音频编码器）· `768` 维 · `8192` 上下文 · `HAI-DEF Terms of Use`**）**| **无截止日（开放权重；`license: other` → `HAI-DEF Terms`，须读原文）** | 🟢 **`google/embeddinggemma-biomed`（`created 11/20 23:42Z`、`lastModified 12/17 16:52Z`、`downloads 2,017`（`+170`）/ `likes 377`（`+50`）、`16` 文件、`safetensors.total 744,371,512`）；端侧 `litert-community/…-740m-litert-lm` `58` 下载（`+16`）/ `4` 赞（`0`）、`5` 文件；`ggml-org/…-GGUF` `3,386` 下载（`+143`）/ `3` 赞（`0`）、`6` 文件（三仓 `lastModified` 仍 `12/17`）**。 第 `7` 天三仓续涨、主仓点赞 `+50`；官方博客 `Dec 17, 2026` 自报 `33` 项基准中 `32` 项超基线。 [附录 109](details.html) |"),

    ("`Meta` `Muse Glimmer 1.5 30B` 开放权重",
     "|🟢 **`Meta` `Muse Glimmer 1.5 30B` 开放权重（**`30B` dense · `BF16 29.8B` · `Apache-2.0` · 文本 + 图像 + 视频 → 文本 · `1M` 上下文（`OpenRouter`）**）**| **无截止日（开放权重；`Apache-2.0`）** | 🟢 **`meta-models/Muse-Glimmer-1.5-30B`（`created 12/10 21:32:05Z`、`lastModified 12/18 21:19:44Z`、`downloads 45,627`（`+9,048`）/ `likes 1,717`（`+189`，详情口径；`?author=meta-models` 列表 `1,651`）、`24` 文件、`gated false`、`BF16 29,776,626,688`、`apache-2.0`）；同族 `8` 仓合计 `1,655,525`（`?author=` 一份清单逐仓相加），其中 `GGUF` 单仓 `1,389,125` / `462`（`+195,278`）、`ExecuTorch` `111,963` / `19`、`NVFP4` `22,615` / `342`、`INT4` `6,393` / `58`、`assistant` `63,371` / `27`、`NVFP4-assistant` `11,930` / `12`、`INT4-assistant` `4,501` / `13`；`GGUF ÷ 主仓 ≈ 30.4×`；`OpenRouter` `meta/muse-glimmer-1.5` `$0.30`/`$1.20` 未变**。 [附录 109](details.html) |"),

    ("`Prime Intellect` `INTELLECT-4` 开放权重",
     "|🟢 **`Prime Intellect` `INTELLECT-4` 开放权重（**`284B` MoE / `13B` 激活 · `MIT` · `1M` 上下文 · 递归语言模型（`RLM`）· 由 `DeepSeek-V4-Flash-Base` 后训练**）**| **无截止日（开放权重；`MIT`）** | 🟢 **`PrimeIntellect/INTELLECT-4`（`created 12/18 04:49:23Z`、`lastModified 12/22 17:26:06Z`（北京 `12/23 01:26`，窗口外）、`downloads 2,282`（`+646`）/ `likes 242`（`+32`）、`safetensors.total 284,334,567,511`、`55` 文件、`gated false`）；同批 `…-BF16`（`created 12/19 01:22:38Z`、`lastModified 12/22 17:27:07Z`、`downloads 397`（`+128`）/ `likes 6`（`+1`））。`OpenRouter` `prime-intellect/intellect-4` `$0.10`/`$0.40`、`:free` `$0`/`$0`、`1M` 本期未动**。 [附录 109](details.html) |"),

    ("`Nex-AGI` `Nex-IC` 开放权重",
     "|🟢 **`Nex-AGI` `Nex-IC` 开放权重（**半导体 IC 设计多模态 Agent · `MIT` · 约 `749B`（`F8_E4M3` 约 `747B`）· `262,144` 上下文 · 基座 `DeepSeek-V4.1-Flash-1017`**）**| **无截止日（开放权重；`MIT`）** | 🟢 **`nex-agi/Nex-IC`（`created 12/14 15:12:14Z`、`lastModified 12/17 01:19:48Z`（本期未动）、`downloads 404`（`+90`）/ `likes 11`（`0`）、`68` 文件、`safetensors.total 748,979,953,264`）；同族 `nex-agi/Nex-IC-Flash`（`created 12/14 15:12:15Z`、`lastModified 12/16 08:57:49Z`、`downloads 178`（`+38`）/ `likes 10`（`0`）、`135` 文件、`safetensors.total 179,999,981,459`、`license: other`）；`OpenRouter` `nex-agi/nex-ic` `$0.60`/`$2.40`、`262,144` 上下文本期未动**。 [附录 109](details.html) |"),

    ("`NVIDIA` `Nemotron-Labs-Cascade-3-30B-A3B` 开放权重",
     "|🟢 **`NVIDIA` `Nemotron-Labs-Cascade-3-30B-A3B` 开放权重（**`31.6B` `BF16` · MoE · `reasoning` / `agentic-coding` / `tool-use` · `license: other` → `openmdw-1.1`**）**| **无截止日（开放权重；`openmdw-1.1`，须读原文）** | 🟢 **`nvidia/Nemotron-Labs-Cascade-3-30B-A3B`（`created 12/18 05:31:50Z`、`lastModified 12/23 22:19Z`（北京 `12/24 06:19`，**窗口内**）、`downloads 14,012`（`+2,668`）/ `likes 971`（`+111`，详情口径；`?author=nvidia` 列表 `915`、trending `954`）、`40` 文件（`+9`）、`safetensors.total 31,577,937,344`、`license: other` → `openmdw-1.1`）；本抓次 `OpenRouter` 全量 `490` 条仍无对应 id**。 同组织 `Dory2.0-4B` 三仓第 `2` 期读数见第一章第 `3` 节。 [附录 109](details.html) |"),

    ("`Anthropic` `Claude Opus 5.6` / `Sonnet 5.6` 发布",
     "|🟢 **`Anthropic` `Claude Opus 5.6` / `Sonnet 5.6` 发布（**`$4` / `$20`、`$2` / `$10` 每百万 token · `1M` 上下文 · `Sonnet 5.6` 成 `claude.ai` `Free` 计划默认模型**）**| **无截止日（模型发布；`Free` 计划默认模型无截止日）** | 🟢 **生效中（第 `2` 天，官方页 `Dec 21, 2026`）。** 官方逐字 `We've made it the new default model on our Free plan on claude.ai`、`free users have access to Sonnet 5.6 by default`；两模型 `available on all paid plans and surfaces`；`Opus 5.6 costs $4 per million input tokens and $20 per million output tokens; Sonnet 5.6 costs $2 per million input tokens and $10 per million output tokens`。 定价页 `1,490,893` 同字节（`md5` 变）、`Opus 5.6` / `Sonnet 5.6` 各 `3` 处、`Free` `46` 全同；`anthropic_news` `349,867`（可见 diff 仅日期 `12/23 → 12/24`）。 **`claude.ai` `Free` 默认模型 ≠ 免费 API**（避坑 `462`）。 [附录 109](details.html) |"),

    ("`Moonshot` `Kimi K3.2 Flash` 发布",
     "|🟢 **`Moonshot` `Kimi K3.2 Flash` 发布（**首款 `Flash` 模型 · `1M` 上下文 · 原生图 / 视频输入 · `Kimi` 四入口上线；API 与权重「未来几周」**）**| **无截止日（模型发布；API 与权重官方逐字 `in the coming weeks`）** | 🟢 **生效中（第 `2` 天，官方博客卡日期 `2026-12-22`）。** 官方逐字 `We'll roll out API access and the open model weights in the coming weeks.`；公告价 `$0.30` / `$1.20`、缓存 `$0.006`（每百万 token）；已适配 `Huawei Ascend 950DT` 与 `T-Head Zhenwu M890`。 本期 `OpenRouter` `490` 条与 `HF` 仍无 `K3.2` 命中；`moonshot.html` `367,862`（`+34`）、`kimi_blog` `296,816`（`−2,515`）、`kimi_home` `79,665`（`+188`）—— **文档卡与官网在、API 与权重仍未放**。 [附录 109](details.html) |"),

    ("`NVIDIA` `Nemotron-Labs-Dory2.0-4B` 开放权重",
     "|🟢 **`NVIDIA` `Nemotron-Labs-Dory2.0-4B` 开放权重（**`4B` 级 · 三仓 `BF16` / `NVFP4` / `GGUF` · `license: other` · `108` 期首见**）**| **无截止日（开放权重；`license: other` 须读原文）** | 🟢 **生效中（第 `2` 期）。** `?author=nvidia` 列表口径：`…-BF16` `645`（`+643`）/ `101` 赞（`+68`）、`…-NVFP4` `339`（`+337`）/ `23`（`+13`）、`…-GGUF` `3,037`（`+3,037`）/ `117`（`+96`）；`created 12/20 00:56Z` / `00:57Z` / `12/22 16:14Z` 未变、`gated false`、`license other`。 **本期未补抓详情，`likes` 为列表快照（`108` 期列表为 `33` / `10` / `21`、详情为 `34` / `11` / `21`）**；`OpenRouter` `490` 条未见对应 `id`。 **权重开放 ≠ 免费 API。** [附录 109](details.html) |"),
]

NEW41 = [
    ("`腾讯混元` `Hy4.1 flash` · `WorkBuddy` 限时免费",
     "|🟢 **腾讯混元 `Hy4.1 flash` · `WorkBuddy` 限时免费（**`220.26B` 实测总参（`safetensors`）· 与开源同日上线 · 媒体口径「限免至 `2027-01-31`」**）**| **`1/31`（`IT之家` `12/24 14:44` 逐字「限时免费至 2027 年 1 月 31 日」· 距今 `38` 天、截止日 `1/31`）** | 🟢 **生效中（首记 · 第 `1` 天）。** `IT之家` `12/24 14:44`（转述「腾讯 Workbuddy 公众号」）逐字「Workbuddy 已首发接入，限时免费至 2027 年 1 月 31 日」；同日 `12:49` 稿写「已接入 WorkBuddy（IT之家注：限免至 2027 年 1 月 31 日）」。 **媒体口径、未取到 WorkBuddy 官方页**；同稿称自动电脑操作能力已在 WorkBuddy 正式上线、OSWorld 2.1 成功率 `74.9%`（官方自报）。 [附录 109](details.html) |"),
]

NEW42 = [
    ("`腾讯混元` `Hy4.1 flash` 开放权重",
     "|🟢 **腾讯混元 `Hy4.1 flash` 开放权重（**`220.26B` 实测总参（`safetensors`）/ `INT4` 量化 `91.74B` · `151` 个文件 · `1M` 上下文（`OpenRouter`）· `Tencent Hy License`**）**| **无截止日（开放权重；`license: other` → `tencent-hy-license`，须读 `LICENSE` 原文）** | 🟢 **生效中（首记 · 第 `1` 天）。** `HF` 两仓：`tencent/Hy4.1-flash`（`created 12/22 12:27:47Z`（北京 `12/22 20:27`，**早于本期窗口**）、`lastModified 12/24 08:06:30Z`（北京 `12/24 16:06`，窗口内）、`downloads 6` / `likes 176`（详情口径；`?author=tencent` 列表 `172`、`?search=Hy4.1` 列表 `68`）、`151` 文件、`safetensors.total 220,257,630,765`、`image-text-to-text`、`gated false`）；`tencent/Hy4.1-flash-INT4`（`created 12/22 12:28:13Z`、`lastModified 12/24 08:06:46Z`、`2` / `13`、`151` 文件、`91,736,046,125`）；第三方 `RadixArk/Hy4.1-flash-NVFP4`（`created 12/22 16:15:19Z`、`4` / `2`）不计入官方两仓。 `OpenRouter` `tencent/hy4.1-flash` `$0.035`/`$0.1405`、`1M`、`is_open_weight true`。 [附录 109](details.html) |"),
]
