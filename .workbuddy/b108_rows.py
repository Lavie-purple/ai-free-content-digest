# -*- coding: utf-8 -*-
"""108 期第四章整行改写（R41 / R42）与表末补入（NEW41 / NEW42）。

约定：needle 匹配克隆后的 107 期行首格；替换行里已是 108 期最终天数（build 先做全局推进、再替换）。
"""

R41 = [
    ("`Qoder` 国际版 / 国内版",
     "|⚪ **`Qoder` 国际版 / 国内版 `MiniMax M4` 每日限免（**活动 `12/8 01:00`–`12/12 24:00`（北京）· 每日专属额度内按 `0×` 计费、不消耗任何 `Credits` · 超额按限时 `8` 折 `0.16×` 续用**）**| **`12/12` 24:00（官方逐字「至 2026 年 12 月 12 日 24:00」· 已过 `10` 天 `18` 小时 `7` 分）** | ⚪ **已结束（`12/13 00:00` 收口，已过 `10` 天 `18` 小时 `7` 分）。 两版活动页 `300,381` / `290,660` 字节（`+786` / `+154`、`md5` 变、未摘页）、可见文本与词频全同（`已结束` `8` / `4` 处、`12 月 12 日` 各 `2` 处、`MiniMax M4` 各 `29` 处；原始 HTML 的 `已结束` `.com` `20` 处 / `.cn` `10` 处、`12 月 12 日` 各 `4` 处、`MiniMax M4` 各 `65` 处；`.com` 的「极致（`Ultimate`）」档 `7` 处仍在 —— 另一档的限时免费，不是本活动复活）；每日额度 `00:00` 重置不结转、过期不能补领。 [附录 108](details.html) |"),

    ("`fal` 上线阿里 `HappyWan`",
     "|🟢 **`fal` 上线阿里 `HappyWan`（**`Wan 3.0` 之后的新视频模型 · 单次最长 `45` 秒一致视频 / 最多 `70` 个参考 · 登录送 `2` 段 `480p` · 首 `7` 天 `5` 折**）**| **`12/21`（付费计划内额度领取截止，官方页逐字 `Everyone on a fal plan by December 21`、未给时刻 · 已过 `2` 天、文案未撤；`101` 期按旧文案 `December 14` 写）** | 🟢 **生效中（领取日已过、页未改，第 `16` 天）。 免费 `2` 段仍在页（第 `16` 次复核）；`launch week` 逐字从 `12/7` 起、官方未给止日；`250` 段 `720p` 文案 `by December 21` 未撤（`to use by January 31` 不变）、页 `531,348` 字节（`−523`、`md5` 变；可见文本 diff 仅 `Get in touch → Contact Support`；`December 21` `4` 处 / `January 31` `4` 处 / `250` `12` 处 / `480p` `7` 处 / `launch week` `2` 处 / `Sign in for 2` `2` 处 / `Muse Video 2` `8` 处 / `December 7` `2` 处 全同）** —— **文案日期会改，不是关活动**（避坑 `441` / `454`）。 `5` 折不是免费，额度不结转。 [附录 108](details.html) |"),

    ("`Cognition Devin` 的 `SWE-2.1` 限免",
     "|⚪ **`Cognition Devin` 的 `SWE-2.1` 限免（**付费档 `Pro`/`Max`/`Teams` **无截止日** · 试用档已到期**）**| **`12/9` 15:59（仅试用档 · 已过 `14` 天 `2` 小时 `8` 分；付费档无截止日）** | ⚪ **试用档已收口（`12/8 23:59 PT` ＝ 北京 `12/9` 15:59）。 官方页仍写 `through December 8, 2026`（未改过去时）、`free with no end date` 仍 `6` 处、`no end date` 仍 `6` 处；页 `744,660` 字节（`+52,442`）、`md5` 变。 `pricing` 页 `404` 第 `13` 期（`504,329` 字节响应体）。 [附录 108](details.html) |"),

    ("腾讯混元 `Hy4 flash` · `WorkBuddy`",
     "|🟠 **腾讯混元 `Hy4 flash` · `WorkBuddy` 限时免费（**`220.25B` 实测总参（含 `64B` Engram）/ 激活 `11.3B` + `0.43B` / `1M` 上下文 · 官方口径「`11/30` 前」**）**| **`12/31`（官方公众号逐字「延期至 `12月31日`」· 距今 `8` 天）** | 🟢 **生效中（第 `43` 天）。 官方原文逐字「延期至 `12月31日`」，另附两条边界：图片/视频任务切模型照扣积分、每日额度分级触顶可耗积分**。 三仓 `29,549` / `3,986` / `3,239`（合计 `36,774`，`−80`）、`likes` `624` + `28` + `28`（`680`，`+1`）—— **`Hy4-flash` 转涨 `+45`、另两仓各跌 `−88` / `−37`**。 [附录 108](details.html) |"),

    ("百度 `ERNIE 5.5 Flash Preview` 发布",
     "|🟢 **百度 `ERNIE 5.5 Flash Preview` 发布（**`280B` 总参 / `14B` 激活 / `1M` 上下文 · 官方逐字「权重将于 `11月25日前` 开源」· `Apache-2.0`**）**| **`11/25` 前（官方逐字 `权重将于11月25日前开源` —— 是「前」不是「当天」· 已过 `30` 天）** | ⚪ **已兑现（`11/23 17:00` 上线三仓，已过 `30` 天）。 三仓 `29,966` / `3,348` / `6,301`（合计 `39,615`，`+871`）、`likes` `438` + `21` + `18`（`477`，`0`）。 `?author=baidu` 仍 `43` 仓**；**`OpenRouter` 全量 `488` 条内 `ERNIE` 只有付费 `baidu/ernie-5.5-flash-preview`（`$0.28` / `$1.13`、缓存 `$0.028`、`1,024,000` 上下文、`is_open_weight true`）与 `baidu/ernie-light-dt-1.0-intl`，`:free 14` 里无 `ERNIE` 条目（`105` 期误写已在 `106` 期纠正）**。 [附录 108](details.html) |"),

    ("MiniMax `H3-Image` `4K` 生图限时",
     "|🟠 **MiniMax `H3-Image` `4K` 生图限时 `5` 折（**官方定价页横幅逐字「4K 生图限时 5 折」· 要求最终交付图片宽 × 高 ≥ 1660 万像素**）**| **`11/18 00:00`（北京 · 旧版逐字「即日起至 2026 年 11 月 18 日 00:00」· 已过 `35` 天）** | ⚪ **旧版已过期（`11/18 00:00` 到期）；现行版本是第二版（无截止日、`1660` 万像素门槛），见 `4.2`。 本行只记「旧版过期」。** 第二版第 `35` 天、页 **`289,188` 字节（`+2,885`、`md5` 变；`www.minimaxi.com/pricing` 促销口径未变：`1660` `2` 处、`2026-11-18` `0` 命中、`4K` `14` 处、`5 折` `4` / `5折` `12` 处）**；**横幅撤 ≠ 折扣停；同字节 + `md5` 变只说明文件换过**。 截止日不跨版本。 [附录 108](details.html) |"),

    ("Runway 平台 `Kling 4.0` 五折",
     "|🟠 **Runway 平台 `Kling 4.0` 五折（**`promoBanners` 数组第三条 · 逐字 `25% off on every plan through November 30`**）**| **`11/30`（官方逐字 `through November 30` · 已过 `22` 天 `10` 小时 `12` 分）** | 🟠 **已过 `22` 天 `10` 小时 `12` 分仍挂（`1,351,709` 字节（`−458`）、`md5` 变、可见文本 diff 为空、`promoBanners` 字段 `1` 处、`Kling` `18` 处（泛称）/ `Kling 4.0` `5` 处 / `November` `8` 处；`Kling 4.5` / `Seedance 2.6` 已进套餐表）。 `Kling` 过期第 `22` 天仍挂（第五章第 `2` 条、避坑 `461`）。 [附录 108](details.html) |"),

    ("Runway 企业版「最多",
     "|🟠 **Runway 企业版「最多 `2` 个月用量免费」（**官方横幅逐字 `Enterprises get up to 2 months of usage free. Sign by 12/31.`**）**| **`12/31`（官方逐字 `Sign by 12/31`；`expiresAt 2027-01-01T05:00:00Z` ＝ 北京 `1/1 13:00` · 距今 `8` 天）** | 🟠 **生效中（距截止 `8` 天）。 可见文本里 `up to 2 months` `2` 处、`Sign by 12/31` `2` 处（原始 HTML 双份 `4`/`4`：`desktop` / `mobile` 各一份，避坑 `461`）；页 `1,351,709` 字节（`−458`）、`md5` 变、可见文本 diff 为空；三要件口径未变、仍缺两个（`up to` 是上限、`terms` 页此前 `404`）**。 [附录 108](details.html) |"),

    ("免费档三个第三方模型",
     "|🟠 **`Google Antigravity` 免费档三个第三方模型 `11/30` 移除（`Claude Sonnet 4.6` / `Claude Opus 4.6` / `GPT-OSS-120B`）**| **`11/30`（官方脚注逐字 `Will be removed on November 30, 2026.` · 已过 `23` 天，本期为执行后第 `18` 期读数）** | ⚪ **已执行（第 `18` 期读数）。 `/pricing` 连续第 `9` 期 `200`（`344,795` 字节（`−324`）、`md5` 变；可见文本 diff 仅 `Start Team Standard trial → Buy Team Standard`）：个人档 `data-tier=freeAndPlus`、`$0/month`、`Models included` `2` 个（`Gemini Helium` + `Gemini Hydrogen`）、`Baseline agent quota refreshed weekly`；付费档列 `Gemini Neon` / `Gemini Carbon` / `Gemini Helium` / `Gemini Hydrogen` / `Orchestrator` / `Claude Sonnet 5.5` / `Claude Opus 5.5`；`Gemini Helium` `7` 处 / `Gemini Hydrogen` `7` 处 / `Models included` `6` 处；`Will be removed` `0` 处、`Gemini 4 Hydrogen` `0` 命中** —— **三个第三方模型已不在页面**；**`ag_home` 恢复 `200`（`244,683` 字节）**，可作旁证（`107` 期曾 `000`）。 [附录 108](details.html) |"),

    ("科研 / 安全 6 个月免费档",
     "|🟡 **`Google Antigravity` 科研 / 安全 6 个月免费档（**官方逐字 `for 6 months` · **本报告至今唯一一条「官方明写期限 + 明写条件」的免费额度**）**| **6 个月（官方逐字 `free of charge for 6 months` · 起点是获批日，非固定日历日）** | 🟡 **以申请通过为准（官方逐字 `free of charge for 6 months`，未给统一截止日）。 `/pricing` 本期 `200`（`344,795`、`−324`、`md5` 变）、免费档 `2` 个模型（`Gemini Helium` + `Gemini Hydrogen`）；个人档 `$0/month` 与 `Models included` 两行均在，周配额只写 `Baseline agent quota refreshed weekly`；`ag_home` 恢复 `200`（`244,683` 字节）。 [附录 108](details.html)** |"),

    ("微信小程序（云开发）送",
     "|🟢 **微信小程序（云开发）送 `10` 亿 Token + `10` 万张生图（**聚合层逐字 · 限云开发内、需实名 · 生文 `hy4-flash`/`hy4`/`DeepSeek V4.1 Flash／1017`、生图 `hy-image-v3.5-preview`**）**| **`12/31`（聚合层逐字「到 `12月31日`」· 距今 `8` 天）** | 🟢 **生效中（`AIHOT` 羊毛页仍在，核实日随全页转向 `12/23`，上期为 `12/22`）。 卡面列 `生文：hy4-flash、hy4、DeepSeek V4.1 Flash／1017`、`生图：hy-image-v3.5-preview`，`hy4-preview` `0` 命中 —— **模型清单未变，活动到 `12/31` 没变**。 [附录 108](details.html) |"),

    ("电信星辰 `MaaS` 领",
     "|⚪ **电信星辰 `MaaS` 领 `10` 亿 Token（**`Xing4.1-Preview` · 每账号限领一次 · 电脑端核销**）**| **`12/15`（聚合层逐字「到 `12月15日`」· 已过 `8` 天）** | ⚪ **已结束（`12/15` 23:59 期满，已过 `8` 天）。 `AIHOT` `12/23` 页 `57` 项（`+2`）/ `¥811`（`0`），卡册 `57` 张；`12/15` 三张到期卡仍不在页。 `Xing4.1-Preview` 权重 `11/25` 已开放（`apache-2.0`、`59` 文件）、`20,279` 下载（`−73`）/ `1,287` 赞（`0`）；**官方 `MaaS` 页仍未核到**（第 `10` 期缺口）。 本期新进的「中国电信星辰免费领 `1` 亿 Token」（`TeleChat3-438B-A24B`、核实 `12/22`）是**另一张新卡、无 `validThrough`**，不与本行合并。 [附录 108](details.html) |"),

    ("`Skydive` 假期促销",
     "|🟢 **`OpenAI` `Skydive` 假期促销（**`ChatGPT Plus`（EEA / 英国 / 瑞士以外）· `ChatGPT Business` 标准席 · 每周最多 `60` 分钟 `Default` 速度 · 自动灰度**）**| **`2027-01-02 10:00 PT`（官方帮助中心逐字 `until January 2, 2027, at 10 a.m. PT` ＝ 北京 `1/3 02:00` · 距今 `11` 天）** | 🟢 **生效中（`60` 分钟/周、`Default` 速度，促销期至 `2027-01-02 10:00 PT`；第 `4` 天条款未改）。 `ChatGPT Plus`（EEA / 英国 / 瑞士以外）与 `ChatGPT Business` 标准席自动获得，`don't need to sign up, make a purchase, or click the offer`；`Pro 100 / 200 / 500` 与 `Business Premium` 本来就有；未升级者到期失去访问、剩余分钟不保留（`even if you have minutes left`）；`macOS 26` 或更高 / Windows（`12/18` 更新）。 帮助页 `114,749`（`−14,080`）、促销页 `75,582`（`−14,103`），可见文本 diff 只 `Updated: 2 days ago → 3 days ago`；`Skydive holiday promo` / 帮助页 `January 2, 2027` / `one hour each week` / `10 a.m. PT` / `automatically` / `need to sign up` / `60 minutes` 逐项同值；产品页 `430,237`（`+1,977`）**。 [附录 108](details.html) |"),
]

R42 = [
    ("OpenAI `GPT-6.3 Astra` 发布",
     "|🟡 **OpenAI `GPT-6.3 Astra` 发布（`Plus`/`Pro`/`Business`/`Edu`/`Enterprise`，**无 `Free`** · `1.05M` 上下文 · 原生音视频输入**）**| **无截止日（模型发布；无免费档配额）** | 🟡 **第 `12` 天。** 发布页 `583,599` 字节（`+2,103`）、整页 `Free` / `free` `0` 命中、`Skydive` `0` 命中、`Plus` 原始 HTML `4` 处、`Pro` 原始 HTML `33` 处；可用性段仍只列五档；`3×` 只覆盖 `Plus`/`Pro`/`Business`；API `$8`/`$40` 未变；`openai.com/pricing` `864,325` 字节（`+2,109`，`Free` `2` 处、`Skydive` `2` 处、`free` `9` 处）。 `$200` 档 `2,650` 任务为聚合层口径，**未在一手页核到**。 [附录 108](details.html) |"),

    ("`TouchWAM` 触觉灵巧操作模型",
     "|🟢 **`TouchWAM` 触觉灵巧操作模型全栈开源（**破晓智能 `PHANES AI` × 哈工大（深圳）· `8,048` 小时跨本体预训练 · 四项仿真基准与十项真机任务第一**）**| **无截止日（开放权重；`4` 个 `apache-2.0`、`1` 个 `license:other`）** | 🟢 **第 `6` 期（媒体 `12/10 16:54`，仓比公告早 `6` 天 `22` 小时）。** 本期只重取两仓：`PHANES-AI/TouchAnything-v2` `0` / `5` 赞（`0`）、`lastModified 2026-12-21T15:02:20Z`（北京 `12/21 23:02`，上期窗口内）；`PHANES-AI/TouchWAM-Pretrain` `171`（`+15`）/ `12` 赞（`0`）、`15` 文件、`safetensors.total 12,461,175,348`、`lastModified 2026-12-21T15:02:38Z`（两仓 `lastModified` 本期均未再动）；`UniVTAC` / `HandsOn` / `DexJoCo-VA` 三仓本期未取。 **`Infra` 未核到独立仓；基准为官方自报。** [附录 108](details.html) |"),

    ("`Cognition Devin` `SWE-2.1` 付费档长期免费",
     "|🟢 **`Cognition Devin` `SWE-2.1` 付费档长期免费（**`Pro`/`Max`/`Teams` · `Devin Desktop` 与 `Devin CLI` · 官方逐字 `free with no end date`**）**| **无截止日（官方逐字 `no end date`；`Devin cloud` 会话与 `Ultrafast` 不参与）** | 🟢 **生效中（第 `6` 期）。 官方页把付费档与试用档分开写：付费档免费且无截止；试用档 `12/8 23:59 PT` 止、其后 `$0.50`/`$2.50`/`$0.05` 至 `2027/1/30`。 页 `744,660` 字节（`+52,442`）、`md5` 变、`through December 8` `2` 处、`free with no end date` `6` 处、`no end date` `6` 处；`pricing` `404` 第 `13` 期。 本报 `093` 曾把试用档条款当成整条活动（`103` 期纠错第 `1` 条）。 [附录 108](details.html) |"),

    ("亚马逊 `Ergo` 开放权重",
     "|🟢 **亚马逊 `Ergo` 开放权重（**`1.1T` 总参 / `55B` 激活 / `1M` 上下文 · `MXFP4` `626 GB` 起 · 自有许可可商用**）**| **无截止日（开放权重；三档精度同时公开）** | 🟢 **三仓 `80,042` / `9,401` / `8,631`（合计 `98,074`，`+3,408`）、`likes` `3,447` + `155` + `46`（`3,648`，`+27`）**。 **回补第 `11` 期三仓齐涨（`+3,088` / `+194` / `+126`）；另 `nvidia/Amazon-FMR-Ergo-NVFP4`（`588`（`+93`）/ `8` 赞（`0`）、`46` 文件、`632,030,853,888`、`license other`）是量化派生、不计入三仓**；许可可商用，**`MaaS` 年营收超 `$20M` 须另签**。 [附录 108](details.html) |"),

    ("百度文心 `Unlimited-SVG` 开放权重",
     "|🟢 **百度文心 `Unlimited-SVG` 开放权重（**约 `0.5B` 激活 · 图片转可编辑 `SVG` · `MIT` · 单分片 · 本地可跑**）**| **无截止日（开放权重，无活动期；建仓与更新时间只写在状态列）** | 🟢 **生效中（第 `19` 期 · 续涨）。 `downloads 61,578`（`+2,265`）/ `likes 3,616`（`+34`）、`20` 文件、`MIT`、单分片**；`lastModified 12/16 07:41Z` 未变、`created 11/25 03:40Z`。 **读数统一以落盘 JSON 为准**；**总参未读出，不写。** [附录 108](details.html) |"),

    ("智谱 `AutoClaw` 小红书分享活动",
     "|🟢 **智谱 `AutoClaw` 小红书分享活动（**关注官方号 ＋ 发帖 · `10M` Tokens 档**）**| **未公布（按周发放）** | 🟢 **`M11W8` 第 `9` 天 `404`、`M11W9` 第 `7` 天 `404`**；索引页 `72,494` 字节**十二期同值、`md5` 同值**、列表仍只有 `M11W1`–`M11W4`。 **`M11W5`–`M11W8` 连续四周 `404`（`11/23`–`12/20`，按 `M11W8` = `12/14`–`12/20` 反推）**；`M11W5` `404` 第 `32` 期。 [附录 108](details.html) |"),

    ("`OpenRouter` 免费档",
     "|🟢 **`OpenRouter` 免费档（**官方 API 目录口径 · `488/17/14/18`**）**| 未公布（动态目录） | 🟢 **`488`（`0`）：进 `4`（`claude-opus-5.6:batch`、`claude-sonnet-5.6:batch`、`gemini-nano-banana-3:batch`、`particle-ai/particle-1:free`）/ 出 `4`（`inclusionai/ling-3.0-flash`、`nousresearch/hermes-4-405b`、`nvidia/nemotron-3-nano-30b-a3b`、`scaledown/toolcall-fast:free`）/ 留 `484`；`max_price=0` `17`、`:free` `14`、`prompt=0` `18`、`:batch 91 → 94`、`:tee` `21`；**免费池首次一进一出**（`zero diff in/out: ['particle-ai/particle-1:free'] ['scaledown/toolcall-fast:free']`）。 同抓次 `pricing` 字典 `13` 行变动（`12` 行数字 + `1` 行仅字段 `meta/muse-ember`；`3` 行是 `~` 别名、独立 `10` 条）：`gpt-5.6-sol` 三项 `+10.0%`、`qwen3.5-35b-a3b` 输入 `+130.8%` / 输出 `+33.3%` / 缓存 `+53.8%`、`qwen3-next-80b-a3b-instruct` 输入 `−10.0%`、`glm-5.3-flash` 输入 `−31.8%` / 输出 `−58.3%`、`0813` 三项 `−50.0%`、`1214` 缓存 `$0.009 → $0.012`（`+33.3%`）；另 `10` 处非价格字段（新增 `expiration_date` `4` 条 → 全量 `24 → 28`；`is_moderated` `144 → 146`）；`expiration_date` 只记目录字段、不写成「免费到期」。 [附录 108](details.html) |"),

    ("`OpenCode` 免费模型清单",
     "|🟡 **`OpenCode` 免费模型清单（`Free models` 段 `11` 条）**| **未公布（`limited time` 均无结束日）** | 🟡 **`136,109` 字节（`0`、`md5` 同值 —— 两期逐字节未变）、免费段 `11` 个唯一 `id` 不变（`deepseek-v4.1-flash-free` / `flint-v1.1-free` / `hy4-flash-free` / `iceman-free` / `jev-1.13-free` / `mimo-v2.6-flash-free` / `muse-ember-1.1-free` / `nemotron-3.5-lightning-free` / `nemotron-3.5-super-vl-free` / `subq-savant-1.4-free` / `tidepool-alpha-free`）**。 原始 HTML `-free` `12` 处、`limited time` `16` 处、`Free models` `4` 处、`claude-opus-5-6` / `claude-sonnet-5-6` 各 `1` 处（与 `107` 全同）。 [附录 108](details.html) |"),

    ("`AIHOT` 的「Token 羊毛」",
     "|🟡 **`AIHOT` 的「Token 羊毛」免费额度聚合页（**第三方聚合层 · 逐项标注核实日**）**| **未公布（动态页面）** | 🟡 **`57` 项（`+2`）/ `¥811`（`0`）/ 页 `194,569`（`+4,041`）/ 卡册 `57`**。 **集合比对 `107`/`108` 的 `Offer.name`：`in` `2`（`中国电信星辰免费领 1 亿 Token`、`模思 MOSS-MOVA-1.1 视频生成限时免费`）、`out: []`**；核实日 `12/23` `43` 张、`12/22` `5` 张、`12/21` `1` 张、`12/16` `2` 张、`12/12` / `12/11` / `12/5` / `12/3` 各 `1` 张、`12/9` `2` 张（合计 `57`）；逐卡对齐：`12/22 → 12/23` `41` 张、`12/21 → 12/22` `3` 张、`12/11 → 12/23` `1` 张、未动 `10` 张；页内 `12月23日` 字符串 `47` 次 ≠ 核实日 `43` 张（差 `4`，第五章第 `3` 条）；**只引页面自报折算 `¥811`（`0`），不配平**；卡册与项数同值（每项一张卡）。 [附录 108](details.html) |"),

    ("`Google Antigravity` 个人免费档",
     "|🟢 **`Google Antigravity` 个人免费档（**官方定价页逐字 `$0/month` · 免费档 `Models included` `2` 个模型**）**| **未公布（长期免费档）** | 🟢 **`/pricing` 连续第 `9` 期 `200`（`344,795` 字节（`−324`）、`md5` 变；可见文本 diff 仅 `Start Team Standard trial → Buy Team Standard`）：免费档 `$0/month`、`Models included` 列 `Gemini Helium` + `Gemini Hydrogen`（`2` 个）、`Baseline agent quota refreshed weekly`**；整页 `Gemini Helium` `7` 处 / `Gemini Hydrogen` `7` 处 / `Models included` `6` 处 / `$19.99` `1` 处 / `Gemini Neon` `8` / `Gemini Carbon` `8` / `Orchestrator` `6` / `Claude Sonnet` `6` / `Claude Opus` `6`；`Gemini 4 Hydrogen` `0` 命中、`Will be removed` `0`、`New Gemini Helium` `0`、`freeAndPlus` `1`；**`ag_home` 恢复 `200`（`244,683` 字节）**。 [附录 108](details.html) |"),

    ("腾讯混元 `Hy4 flash` 开放权重",
     "|🟢 **腾讯混元 `Hy4 flash` 开放权重（**`220.25B` 实测 · 激活 `11.3B` + `0.43B` · `1M` · `Tencent Hy License 1.0`**）**| **无截止日（权重永久开放；许可证 `§10` 有商用门槛，不是时间门槛）** | 🟢 **三仓 `29,549` / `3,986` / `3,239`（合计 `36,774`，`−80`）、`likes` `624` + `28` + `28`（`680`，`+1`）**。 **`Hy4-flash` 转涨 `+45`、`FP8` `−88`、`base` `−37`；全族五仓合计 `54,216`（`+106`）**。 许可 `Apache 2.0` 派生 + `§10`：对外 `MaaS` 过 `$50M` 或 `1` 亿 `MAU` 须另签。 [附录 108](details.html) |"),

    ("腾讯混元 `Hy4`（旗舰",
     "|🟢 **腾讯混元 `Hy4`（旗舰 · 非 `flash`）开放权重（**`770B` 总参 / 激活 `49B` + 视觉 `1.23B` · `1M` · `78` 层 · `256` 路由专家取 `top-8` ＋ `1` 共享 · `Tencent Hy License`**）**| **无截止日（权重永久开放；`license: other` → `Tencent Hy License`，须读 `LICENSE` 原文）** | 🟢 **（`075` 期补登）两仓 `Hy4` / `Hy4-base` 为 `15,326` / `2,116`（合计 `17,442`，`+186`）、`likes` `202` + `13`（`215`，`0`）**。 **`Hy4` 涨 `+262`、`Hy4-base` 跌 `−76`；`Hy4` 点赞 `202` 持平（上期 `−1`）**；**`BF16` 约 `1.5TB`、`FP8` 约 `770GB` —— 开放≠可本地跑**；量化走 `AngelSlim/Hy4-GGUF`。 [附录 108](details.html) |"),

    ("美团 `LongCat-2.5` 以 `MIT` 公开权重",
     "|🟢 **美团 `LongCat-2.5` 以 `MIT` 公开权重（**`1.6T` 总参 / `48B` 激活 · `1M` 上下文 · 文本 + 图 + 视频 · `231` 个文件**）**| **无截止日（开放权重，官方未给回收 / 下线日）** | 🟢 **已公开。 `downloads` `4,217`（`−47`）、`likes` `145`（`0`）**。 **同门 `LongCat-2.0` 本期 `1,853`（`+73`）、`likes` `284`（`0`）—— 两仓一涨一跌、上期同向持平已破**；`083` 起定的规矩是「不解释、只记方向」。 [附录 108](details.html) |"),

    ("`MiniMax H3-Image` `4K` 五折 · 第二版",
     "|🟠 **`MiniMax H3-Image` `4K` 五折 · 第二版（**新文案无截止日 · 新增「宽 × 高 ≥ `1660` 万像素」门槛**）**| **无截止日（新版文案整句删掉日期：`2026-11-18` / `截止` / `结束` 各 `0` 命中）** | 🟠 **第二版第 `35` 天仍在架。 `www.minimaxi.com/pricing` 本期 `289,188` 字节（`+2,885`、`md5` 变）：`1660` `2` 处、`2026-11-18` `0` 命中、`4K` `14` 处、`5 折` `4` 处 / `5折` `12` 处**。 **横幅撤 ≠ 折扣停；文案里没有任何日期 —— 不替它排日；同字节看 `md5`、字节不可跨页比**（避坑 `421` / `454`）。 [附录 108](details.html) |"),

    ("DeepSeek `V4.1-Flash-1214` 开放权重",
     "|🟢 **DeepSeek `V4.1-Flash-1214` 开放权重（**`MIT` · `763.2B` 总参（`safetensors` 实算）· `1M` 上下文 · `85` 个文件 / `48` 分片**）**| **无截止日（开放权重；官方未给回收日）** | 🟢 **`HF` `created 2026-12-12T15:40:56Z`、`lastModified 2026-12-14T15:00:11Z`、`mit`、`gated false`、`downloads 152,991`（`+18,646`）/ `likes 4,744`（`+158`）、`safetensors.total 763,205,315,794`**。 `OpenRouter` 的 `deepseek/deepseek-v4.1-flash-1214` 平台价 **缓存读 `$0.009 → $0.012`（`+33.3%`）、输出 `$0.46` 与输入 `$0.034` 未动**（`6` 段峰谷 `overrides` 仍未回填）；`1214:batch` 输入 `$0.045 → $0.039`（`−13.3%`）、输出 `$0.182 → $0.149`（`−18.1%`）；`0813` 三项 `−50.0%`（回吐 `107` 期 `+100.0%`）；`1214:tee`（`$0.55`/`$1.40`）、`1017`（`$0.098`/`$0.294`、缓存 `$0.00294`）未动；官方 `deepseek-flash` 价不变、`deepseek` 新闻与价目两页 `113,924` / `29,608` 逐字节同值（`md5` 同）。 **权重读数见第三章第 `1` 节；调价见第一章第 `2` 节**。 [附录 108](details.html) |"),

    ("`XingChen-AGI` `Xing-VL2.0-Decision-20261215`",
     "|🟢 **`XingChen-AGI` `Xing-VL2.0-Decision-20261215`（**`Qwen3.8-27B` 底座 · 图像多选决策模型 · `26.1B` 总参 · `Apache-2.0`**）**| **无截止日（开放权重；官方未给回收日）** | 🟢 **`created 2026-12-15T12:16:47Z`（北京 `12/15 20:16`、窗口外）、`lastModified 12/15 12:30Z`、`zero-shot-classification`、`48` 文件、`safetensors.total 26,085,330,160`、`usedStorage 52,224,546,216 B`、`downloads 44`（`+10`）/ `likes 0`（`0`）**。 README 自报 `Decision Index 0.3 Public Vision Suite` **`83.84`**（`self-reported`，私有集另行评测）；**只做图像多选分类（`1–255` 个选项），不生成文本、坐标或检测框**。 [附录 108](details.html) |"),

    ("腾讯 `LIVoice-Simul-4B`",
     "|🟢 **腾讯 `LIVoice-Simul-4B`（**流式同传 · `6.3B` · `audio-to-audio` · `gated: auto`**）**| **无截止日（开放权重；官方未给回收日）** | 🟢 **`created 2026-12-14T11:42:36Z`（北京 `12/14 19:42`，`100` 期窗口内漏登、`101` 期补登）、`lastModified 12/17 09:22Z`、`BF16` `6,318,465,280` 参、`usedStorage 15,069,027,174 B`、`27` 文件、`audio-to-audio`、`gated: auto`、`downloads 262`（`+24`）/ `likes 25`（`+2`）**。 卡头 `license: apache-2.0`；**README 为 `gated: auto` 授权制，只记仓元数据、不引文案**。 [附录 108](details.html) |"),

    ("`Perplexity` `Hydra 1 Flash` 开放权重",
     "|🟢 **`Perplexity` `Hydra 1 Flash` 开放权重（**`321B` MoE（`288` 专家取 `8`）· 由 `zai-org/GLM-5.3-Flash` 经异步 RL 后训练 · `MIT` · `FP8-GPTQ` · `328 GB`**）**| **无截止日（开放权重；官方未给回收日）** | 🟢 **`created 2026-12-15T21:06:56Z`（北京 `12/16 05:06`，`101` 窗口内漏登、`103` 期补登）、`lastModified 12/16 16:36Z`、`downloads 1,698`（`+350`）/ `likes 317`（`+33`）、`safetensors.total 321,323,031,390`、`74` 个文件、`gated false`**。 README：纯 RL 后训练（`rank-32 LoRA`、`CISPO`）；自报 `WANDR K=1` 比 `GLM-5.3-Flash` 高 `35pp+`、`Vals AI` 独立评测 `Legal Research Bench v2` `55.77% @ $0.09`（`#1 open-weight`）、`Finance Agent v2.1` `63.52% @ $0.06`。 **权重与边界见第一章第 `3` 条**。 [附录 108](details.html) |"),

    ("`Mistral` `Mistral 5 Nano` / `Flash` 开放权重",
     "|🟢 **`Mistral` `Mistral 5 Nano` / `Flash` 开放权重（**代号 `NemoChonk` · `Nano 95B` 总参 / `7B` 激活、`Flash 422B` / `24B` 激活 · `1M` 上下文 · 多模态 + agentic + reasoning + coding · 与 `NVIDIA` 联合、`Mistral Ecosystem Open-Weight 5`（改版 `MIT`）**）**| **无截止日（开放权重；`license: other` 须读原文，模型托管商 / 大营收公司须另签）** | 🟢 **`HF` 仓 `mistralai/NemoChonk-Nano-95B-A7B-Preview`（`created 12/16 13:29Z`、`downloads 29,753`（`+5,206`）、`likes 2,419`（`+145`）、`lastModified 2026-12-21T09:41:08Z`）与 `…-Flash-422B-A24B-Preview`（`downloads 7,771`（`+1,234`）/ `likes 886`（`+57`）、`lastModified 12/18 17:04:41Z`），均 `gated false`**；`OpenRouter` 两条 `mistral-5-flash` `$0.084`/`$0.24`、`mistral-5-nano` `$0.042`/`$0.12` 本期未再动，`is_open_weight` 仍 `false` —— **权重免费下载、API 按量付费、未进免费池**。 [附录 108](details.html) |"),

    ("`Google` `EmbeddingGemma for Biomedicine` 开放权重",
     "|🟢 **`Google` `EmbeddingGemma for Biomedicine` 开放权重（**医疗多模态嵌入 · 文本 `270M` / 图文 `440M` / 统一 `740M`（含 `300M` 音频编码器）· `768` 维 · `8192` 上下文 · `HAI-DEF Terms of Use`**）**| **无截止日（开放权重；`license: other` → `HAI-DEF Terms`，须读原文）** | 🟢 **`google/embeddinggemma-biomed`（`created 11/20 23:42Z`、`lastModified 12/17 16:52Z`、`downloads 1,847`（`+259`）/ `likes 327`（`+43`）、`16` 文件、`safetensors.total 744,371,512`）；端侧 `litert-community/embeddinggemma-biomed-740m-litert-lm` `42` 下载（`+6`）/ `4` 赞（`0`）、`5` 文件；`ggml-org/embeddinggemma-biomed-GGUF` `3,243` 下载（`+199`）/ `3` 赞（`0`）、`6` 文件（三仓 `lastModified` 仍 `12/17`）**。 官方博客 `Dec 17, 2026`：映射医学影像 / 临床文本 / 单细胞基因表达到同一嵌入空间，配合 `MedGemma 2` 做本地 `RAG`，自报 `33` 项基准中 `32` 项超基线。 **下载平一期后三仓同步转涨**。 [附录 108](details.html) |"),

    ("`Meta` `Muse Glimmer 1.5 30B` 开放权重",
     "|🟢 **`Meta` `Muse Glimmer 1.5 30B` 开放权重（**`30B` dense · `BF16 29.8B` · `Apache-2.0` · 文本 + 图像 + 视频 → 文本 · `1M` 上下文（`OpenRouter`）**）**| **无截止日（开放权重；`Apache-2.0`）** | 🟢 **`meta-models/Muse-Glimmer-1.5-30B`（`created 12/10 21:32:05Z`、`lastModified 12/18 21:19:44Z`、`downloads 36,579`（`+12,270`）/ `likes 1,528`（`+158`，详情口径；`?author=meta-models` 列表 `1,477`）、`24` 文件、`gated false`、`BF16 29,776,626,688`、`apache-2.0`）；同族 `8` 仓合计 `1,413,279`（`?author=` 一份清单逐仓相加），其中 `GGUF` 单仓 `1,193,847` / `377`（`+259,705`）、`ExecuTorch` `105,153` / `18`、`NVFP4` `18,799` / `273`、`INT4` `5,375` / `52`、`assistant` `40,279` / `25`、`NVFP4-assistant` `9,834` / `12`、`INT4-assistant` `3,413` / `12`；`GGUF ÷ 主仓 ≈ 32.6×`；`OpenRouter` `meta/muse-glimmer-1.5` `$0.30`/`$1.20` 未变（`1M`、`is_open_weight: true`）**。 [附录 108](details.html) |"),

    ("`Prime Intellect` `INTELLECT-4` 开放权重",
     "|🟢 **`Prime Intellect` `INTELLECT-4` 开放权重（**`284B` MoE / `13B` 激活 · `MIT` · `1M` 上下文 · 递归语言模型（`RLM`）· 由 `DeepSeek-V4-Flash-Base` 后训练**）**| **无截止日（开放权重；`MIT`）** | 🟢 **`PrimeIntellect/INTELLECT-4`（`created 12/18 04:49:23Z`、`lastModified 12/22 17:26:06Z`（北京 `12/23 01:26`，**窗口内**）、`downloads 1,636`（`+537`）/ `likes 210`（`+39`）、`safetensors.total 284,334,567,511`、`55` 文件、`gated false`）；同批 `PrimeIntellect/INTELLECT-4-BF16`（`created 12/19 01:22:38Z`、`lastModified 12/22 17:27:07Z`、`downloads 269`（`+77`）/ `likes 5`（`+1`））。`OpenRouter` `prime-intellect/intellect-4` `$0.10`/`$0.40`（缓存读 `$0.01`）、`:free` `$0`/`$0`、`1M` 本期未动 —— 新开源与 `:free` 同在目录**。 [附录 108](details.html) |"),

    ("`Nex-AGI` `Nex-IC` 开放权重",
     "|🟢 **`Nex-AGI` `Nex-IC` 开放权重（**半导体 IC 设计多模态 Agent · `MIT` · 约 `749B`（`F8_E4M3` 约 `747B`）· `262,144` 上下文 · 基座 `DeepSeek-V4.1-Flash-1017`**）**| **无截止日（开放权重；`MIT`）** | 🟢 **`nex-agi/Nex-IC`（`created 12/14 15:12:14Z`、`lastModified 12/17 01:19:48Z`（本期未动）、`downloads 314`（`+104`）/ `likes 11`（`+1`）、`68` 文件、`safetensors.total 748,979,953,264`）；同族 `nex-agi/Nex-IC-Flash`（`created 12/14 15:12:15Z`、`lastModified 12/16 08:57:49Z`、`downloads 140`（`+33`）/ `likes 10`（`0`）、`135` 文件、`safetensors.total 179,999,981,459`、`license: other`）；`OpenRouter` `nex-agi/nex-ic` `$0.60`/`$2.40`、缓存读 `$0.012`、`262,144` 上下文本期未动**。 [附录 108](details.html) |"),

    ("`NVIDIA` `Nemotron-Labs-Cascade-3-30B-A3B` 开放权重",
     "|🟢 **`NVIDIA` `Nemotron-Labs-Cascade-3-30B-A3B` 开放权重（**`31.6B` `BF16` · MoE · `reasoning` / `agentic-coding` / `tool-use` · `license: other` → `openmdw-1.1`**）**| **无截止日（开放权重；`openmdw-1.1`，须读原文）** | 🟢 **`nvidia/Nemotron-Labs-Cascade-3-30B-A3B`（`created 12/18 05:31:50Z`（北京 `12/18 13:31`）、`lastModified 12/22 09:20:19Z`（北京 `12/22 17:20`，**窗口内**）、`downloads 11,344`（`+3,437`）/ `likes 860`（`+95`，详情口径；列表 `858`）、`31` 文件、`safetensors.total 31,577,937,344`、`license: other` → `openmdw-1.1`）；本抓次 `OpenRouter` 全量 `488` 条仍无对应 id**。 同组织本期新见 `Dory2.0-4B` 三仓（见 `4.2` 表末补入）。 [附录 108](details.html) |"),
    ("百度开源 `ERNIE-5.5-Flash-Base`",
     "|🟢 **百度开源 `ERNIE-5.5-Flash-Base`（**060 期首次登记 · `FP8` 与 `BF16` 双仓库 · `280B` 总参 / `14B` 激活 · `33.5T` tokens · `43` 层 · `128K` 训练上下文 / `1M` 推理上下文 · **未经中训练与后训练的 `Base` 权重**）**| **无结束日（`license:other` 自定义许可，无活动期）** | 🟢 **`060` 期首次登记。 本期主仓 `5,703`（`−5`）、`BF16` `3,385`（`+30`）、`likes` `318` + `50`（`368`，`+1`）**。 **主仓连续第 `9` 期下调、`BF16` 本期转涨 `+30`**；**基座权重面向训练者，不是「拿来就跑」的档**（避坑 `363`）。 [附录 108](details.html) |"),

    ("`ERNIE-5.5-Flash-Preview` 开放权重",
     "|🟢 **百度 `ERNIE-5.5-Flash-Preview` 开放权重（**`Apache-2.0` · `280B` 总参 / `14B` 激活 · `1M` 上下文 · `062` 期补登**）**| **无结束日（`Apache-2.0` 开放权重；建仓时点见状态列）** | 🟢 **三仓 `29,966` / `3,348` / `6,301`（合计 `39,615`，`+871`）、`likes` `438` + `21` + `18`（`477`，`0`）**；`?author=baidu` 仍 `43` 仓。 `Apache-2.0`、主仓 `143` 文件。 **下载三仓齐涨、`likes` 主仓 `+2`、另两仓持平**。 [附录 108](details.html) |"),

    ("`thinkingmachines/Inkling-2-Mini` 开放权重",
     "|🟢 **`thinkingmachines/Inkling-2-Mini` 开放权重（**`26.4B` 总参 / `3.4B` 激活 · 预训练基座同期开放**）**| **无截止日（开放权重）** | 🟢 **`565,418`（`−3,520`）/ `4,794` 赞（`+49`，详情口径；列表 `4,791`）**；同族 `Inkling-2-Mini-Base` **`created 12/9 21:59:57Z`、`apache-2.0`、`13,775` 下载（`+857`）/ `693` 赞（`+24`，详情口径）**。 [附录 108](details.html) |"),

    ("Phai-A1-35B-1M",
     "|🟢 **范式（`Phai`）`Phai-A1-35B-1M` 开放权重（**`35.1B` 全 `BF16` · `1M` · `Apache-2.0` · 底座 `Qwen3.6-35B-A3B`**）**| **无截止日（权重永久开放）** | 🟢 **（`073` 期补入）`Phai-A1` 本期未单独取；同门 `Phai-M1` `14,383`（`+1,954`）/ `19` 赞（`0`）** —— **下载大涨、点赞持平**；`M1` 是 `LTX-2.x Community License`，**同门两个许可不能互套**。 [附录 108](details.html) |"),

    ("阿里 `Qwen4-Max` 发布",
     "|🟡 **阿里 `Qwen4-Max` 发布（**`2.4T` 主干 / 每 token 激活 `71B` + `328B` `N-Gram Embedding` · `1M` 上下文 · 原生视觉 · `$1.5` / `$4.5` 每百万 token**）**| **无截止日（付费旗舰；小尺寸 `Qwen4` 已开源 —— 型号与许可证见状态列）** | 🟡 **小尺寸 `Qwen4` 官方仓 `475,674`（`+19,884`）/ `11,328` 赞（`+176`）、`-FP8` `468,589`（`+11,838`）/ `1,148`（`+3`）、`unsloth` 的 `GGUF` `41,164,875`（`+1,132,737`，`limit=200` 打满）**。 **回补第 `10` 期三项齐涨；`GGUF` 合计 `126,577,729`（`+4,423,706`，`86.5×`）；另 `nvidia/Qwen4-35B-A3B-NVFP4`（`13,610` 下载 / `414` 赞、`27` 文件、`39,858,509,681`）是量化派生、不计入。** [附录 108](details.html) |"),
]

NEW41 = [
    ("`火山引擎` `Seedance 2.6 flash` 限时优惠",
     "|🟢 **`火山引擎`（方舟）`Seedance 2.6 flash` 限时优惠（**所有分辨率按刊例价 `8` 折计费 · 以 `480p` 为例最低约 `0.24` 元 / 秒 · 页面时间戳 `2026.12.22 21:12:40`**）**| **`1/14` 24:00（个人档 · UTC+8；官方逐字「个人用户：2026 年 12 月 22 日 21:00 至 2027 年 1 月 14 日 24:00」· 企业档至 2027 年 1 月 31 日 24:00 · 距今 `22` 天）** | 🟢 **生效中（首记 · 第 `1` 天）。** 官方逐字 `Seedance 2.6 flash 开启限时优惠活动，所有分辨率均按刊例价 8 折计费。以 480p 为例，最低降至约 0.24 元 / 秒。`；页面逐字 `活动时间（采用 UTC+8 时区）：企业用户：2026 年 12 月 22 日 21:00 至 2027 年 1 月 31 日 24:00。个人用户：2026 年 12 月 22 日 21:00 至 2027 年 1 月 14 日 24:00。`；页 `1,995,724` 字节（`+18,556`、`md5` 变，与免费页同字节），页内 `8折` `12` 处、`原价 … 限时8折` 列表价多行。 **这是限时折扣、不是免费额度**（避坑 `441`）。 [附录 108](details.html) |"),
]

NEW42 = [
    ("`NVIDIA` `Nemotron-Labs-Dory2.0-4B` 开放权重",
     "|🟢 **`NVIDIA` `Nemotron-Labs-Dory2.0-4B` 开放权重（**`4B` 级 · 三仓 `BF16` / `NVFP4` / `GGUF` · `license: other` · 本期首见**）**| **无截止日（开放权重；`license: other` 须读原文）** | 🟢 **生效中（首记 · 第 `1` 天）。** `?author=nvidia` 列表首见三仓：`nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16`（`created 12/20 00:56Z`、`downloads 2` / `likes 33`、`safetensors.total 4,116,202,816`、`21` 文件）、`…-NVFP4`（`created 12/20 00:57Z`、`2` / `10`、`3,055,869,248`、`22` 文件）、`…-GGUF`（`created 12/22 16:14Z` ＝ 北京 `12/23 00:14` 窗口内、`0` / `21`、`13` 文件）；三仓 `lastModified 12/22 17:51–17:52Z`（北京 `12/23 01:51–01:52`，窗口内）、`gated false`、`pipeline_tag text-generation`、`license other`。 详情为补抓、`likes` 比列表各多 `1`（`34` / `11` / `21`）；`OpenRouter` `488` 条未见对应 `id`。 **权重开放 ≠ 免费 API；名称里的 `2.0` 与 `4B` 为仓名原文，未读到卡内规格。** [附录 108](details.html) |"),
]
