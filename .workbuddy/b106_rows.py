# -*- coding: utf-8 -*-
"""106 期第四章定点改写行（4.1 13 行 + 4.2 29 行）。needle 键为 105 期行名片段。"""

R41 = []
R42 = []


def mk(name, deadline, status):
    status = status.rstrip()
    if status.endswith("|"):
        status = status[:-1].rstrip()
    row = "|" + name + "| " + deadline + " | " + status + " |"
    assert row.count("|") == 4, row[:160]
    assert "\n" not in row
    return row


def add(bucket, needle, name, deadline, status):
    bucket.append((needle, mk(name, deadline, status)))


# ---------------- 4.1 ----------------
add(R41, "`Qoder` 国际版 / 国内版",
    "⚪ **`Qoder` 国际版 / 国内版 `MiniMax M4` 每日限免（**活动 `12/8 01:00`–`12/12 24:00`（北京）· 每日专属额度内按 `0×` 计费、不消耗任何 `Credits` · 超额按限时 `8` 折 `0.16×` 续用**）**",
    "**`12/12` 24:00（官方逐字「至 2026 年 12 月 12 日 24:00」· 已过 `8` 天 `18` 小时 `7` 分）**",
    "⚪ **已结束（`12/13 00:00` 收口，已过 `8` 天 `18` 小时 `7` 分）。 两版活动页 `299,595` / `290,506` 字节（与 `105` 同字节、`md5` 同值、未摘页）、可见文本与词频全同（`已结束` `8` / `4` 处、`12 月 12 日` 各 `2` 处、`MiniMax M4` 各 `29` 处；原始 HTML 的 `已结束` `.com` `20` 处 / `.cn` `10` 处；`.com` 的「极致（`Ultimate`）」档 `7` 处仍在 —— 另一档的限时免费，不是本活动复活）；每日额度 `00:00` 重置不结转、过期不能补领。 [附录 106](details.html) |")

add(R41, "`fal` 上线阿里 `HappyWan`",
    "🟢 **`fal` 上线阿里 `HappyWan`（**`Wan 3.0` 之后的新视频模型 · 单次最长 `45` 秒一致视频 / 最多 `70` 个参考 · 登录送 `2` 段 `480p` · 首 `7` 天 `5` 折**）**",
    "**`12/21`（付费计划内额度领取截止，官方页逐字 `Everyone on a fal plan by December 21`、未给时刻 · 距今 `0` 天、**当天**；`101` 期按旧文案 `December 14` 写）**",
    "🟢 **生效中（领取日顺延，第 `14` 天）。 免费 `2` 段仍在页（第 `14` 次复核）；`launch week` 逐字从 `12/7` 起、官方未给止日；`250` 段 `720p` 文案 `by December 21`（`to use by January 31` 不变）、页 `530,680` 字节（`+1`、`md5` 变、可见文本 diff 为空；`December 21` `4` 处 / `January 31` `4` 处 / `250` `12` 处 / `launch week` `2` 处 / `Sign in for 2` `2` 处）** —— **文案日期会改，不是关活动**（避坑 `441` / `454`）。 `5` 折不是免费，额度不结转。 [附录 106](details.html) |")

add(R41, "`Cognition Devin` 的 `SWE-2.1` 限免",
    "⚪ **`Cognition Devin` 的 `SWE-2.1` 限免（**付费档 `Pro`/`Max`/`Teams` **无截止日** · 试用档已到期**）**",
    "**`12/9` 15:59（仅试用档 · 已过 `12` 天 `2` 小时 `8` 分；付费档无截止日）**",
    "⚪ **试用档已收口（`12/8 23:59 PT` ＝ 北京 `12/9` 15:59）。 官方页仍写 `through December 8, 2026`（未改过去时）、`free with no end date` 仍 `6` 处、`no end date` 仍 `6` 处；页 `742,821` 字节（`+6`）、`md5` 变。 `pricing` 页 `404` 第 `11` 期。 [附录 106](details.html) |")

add(R41, "腾讯混元 `Hy4 flash` · `WorkBuddy`",
    "🟠 **腾讯混元 `Hy4 flash` · `WorkBuddy` 限时免费（**`220.25B` 实测总参（含 `64B` Engram）/ 激活 `11.3B` + `0.43B` / `1M` 上下文 · 官方口径「`11/30` 前」**）**",
    "**`12/31`（官方公众号逐字「延期至 `12月31日`」· 距今 `10` 天）**",
    "🟢 **生效中（第 `41` 天）。 官方原文逐字「延期至 `12月31日`」，另附两条边界：图片/视频任务切模型照扣积分、每日额度分级触顶可耗积分**。 三仓 `29,982` / `4,074` / `3,276`（合计 `37,332`，`−1,704`）、`likes` `621` + `28` + `28`（`677`，`0`）—— **三仓连续第 `3` 期齐跌、点赞持平**。 [附录 106](details.html) |")

add(R41, "百度 `ERNIE 5.5 Flash Preview` 发布",
    "🟢 **百度 `ERNIE 5.5 Flash Preview` 发布（**`280B` 总参 / `14B` 激活 / `1M` 上下文 · 官方逐字「权重将于 `11月25日前` 开源」· `Apache-2.0`**）**",
    "**`11/25` 前（官方逐字 `权重将于11月25日前开源` —— 是「前」不是「当天」· 已过 `28` 天）**",
    "⚪ **已兑现（`11/23 17:00` 上线三仓，已过 `28` 天）。 三仓 `29,045` / `3,182` / `6,067`（合计 `38,294`，`+819`）、`likes` `436` + `21` + `18`（`475`，`+2`）。 `?author=baidu` 仍 `43` 仓**；**`OpenRouter` 全量 `480` 条内 `ERNIE` 只有付费 `baidu/ernie-5.5-flash-preview`（`$0.28` / `$1.13`、缓存 `$0.028`、`1,024,000` 上下文、`is_open_weight true`）与 `baidu/ernie-light-dt-1.0-intl`，`:free 14` 里无 `ERNIE` 条目（第五章第 `1` 条纠 `105` 期误写）**。 [附录 106](details.html) |")

add(R41, "MiniMax `H3-Image` `4K` 生图限时",
    "🟠 **MiniMax `H3-Image` `4K` 生图限时 `5` 折（**官方定价页横幅逐字「4K 生图限时 5 折」· 要求最终交付图片宽 × 高 ≥ 1660 万像素**）**",
    "**`11/18 00:00`（北京 · 旧版逐字「即日起至 2026 年 11 月 18 日 00:00」· 已过 `33` 天）**",
    "⚪ **旧版已过期（`11/18 00:00` 到期）；现行版本是第二版（无截止日、`1660` 万像素门槛），见 `4.2`。 本行只记「旧版过期」。** 第二版第 `33` 天、页 **`286,301` 字节（`0`、`md5` 变；`www.minimaxi.com/pricing` 促销口径未变：`1660` `2` 处、`2026-11-18` `0` 命中、`4K` `14` 处、`5 折` `4` / `5折` `12` 处）**；**横幅撤 ≠ 折扣停；同字节 + `md5` 变只说明文件换过**。 截止日不跨版本。 [附录 106](details.html) |")

add(R41, "Runway 平台 `Kling 4.0` 五折",
    "🟠 **Runway 平台 `Kling 4.0` 五折（**`promoBanners` 数组第三条 · 逐字 `25% off on every plan through November 30`**）**",
    "**`11/30`（官方逐字 `through November 30` · 已过 `20` 天 `10` 小时 `12` 分）**",
    "🟠 **已过 `20` 天 `10` 小时 `12` 分仍挂（`1,344,521` 字节（`0`）、`md5` 变、数组仍 `3` 条、`Kling` `18` 处（泛称）/ `Kling 4.0` `5` 处 / `November` `8` 处；`Kling 4.5` / `Seedance 2.6` 已进套餐表）。 `Kling` 过期第 `20` 天仍挂（第五章第 `5` 条）。 [附录 106](details.html) |")

add(R41, "Runway 企业版「最多",
    "🟠 **Runway 企业版「最多 `2` 个月用量免费」（**官方横幅逐字 `Enterprises get up to 2 months of usage free. Sign by 12/31.`**）**",
    "**`12/31`（官方逐字 `Sign by 12/31`；`expiresAt 2027-01-01T05:00:00Z` ＝ 北京 `1/1 13:00` · 距今 `10` 天）**",
    "🟠 **生效中（距截止 `10` 天）。 可见文本里 `up to 2 months` `2` 处、`Sign by 12/31` `2` 处（原始 HTML 双份 `4`/`4`）；页 `1,344,521` 字节（`0`）、`md5` 变、文本 diff 仅 `4.0 → 4.5` 三处与 `2.5 → 2.6` 两处；三要件口径未变、仍缺两个（`up to` 是上限、`terms` 页此前 `404`）**。 [附录 106](details.html) |")

add(R41, "免费档三个第三方模型",
    "🟠 **`Google Antigravity` 免费档三个第三方模型 `11/30` 移除（`Claude Sonnet 4.6` / `Claude Opus 4.6` / `GPT-OSS-120B`）**",
    "**`11/30`（官方脚注逐字 `Will be removed on November 30, 2026.` · 已过 `21` 天，本期为执行后第 `16` 期读数）**",
    "⚪ **已执行（第 `16` 期读数）。 `/pricing` 连续第 `7` 期 `200`（`334,815` 字节（`0`）、`md5` 变）：个人档 `data-tier=\"freeAndPlus\"`、`$0/month`、`Models included` `2` 个（`Gemini Helium` + `Gemini Hydrogen`）、`Baseline agent quota refreshed weekly`；付费档列 `Gemini Neon` / `Gemini Carbon` / `Gemini Helium` / `Gemini Hydrogen` / `Orchestrator` / `Claude Sonnet 5.5` / `Claude Opus 5.5`；`Gemini Helium` `9` 处 / `Gemini Hydrogen` `7` 处 / `Models included` `6` 处；`Will be removed` `0` 处、`Gemini 4 Hydrogen` `0` 命中** —— **三个第三方模型已不在页面**；**`ag_home` `200`（`229,505`、同字节、`md5` 变）**，首页字节不替代定价页。 [附录 106](details.html) |")

add(R41, "科研 / 安全 6 个月免费档",
    "🟡 **`Google Antigravity` 科研 / 安全 6 个月免费档（**官方逐字 `for 6 months` · **本报告至今唯一一条「官方明写期限 + 明写条件」的免费额度**）**",
    "**6 个月（官方逐字 `free of charge for 6 months` · 起点是获批日，非固定日历日）**",
    "🟡 **以申请通过为准（官方逐字 `free of charge for 6 months`，未给统一截止日）。 `/pricing` 本期 `200`（`334,815`、`md5` 变）、免费档 `2` 个模型（`Gemini Helium` + `Gemini Hydrogen`）；个人档 `$0/month` 与 `Models included` 两行均在，周配额只写 `Baseline agent quota refreshed weekly`；`ag_home` `200`（`229,505`）。 [附录 106](details.html)** |")

add(R41, "微信小程序（云开发）送",
    "🟢 **微信小程序（云开发）送 `10` 亿 Token + `10` 万张生图（**聚合层逐字 · 限云开发内、需实名 · 生文 `hy4-flash`/`hy4`/`DeepSeek V4.1 Flash／1017`、生图 `hy-image-v3.5-preview`**）**",
    "**`12/31`（聚合层逐字「到 `12月31日`」· 距今 `10` 天）**",
    "🟢 **生效中（`AIHOT` 羊毛页仍在，核实日随全页转向 `12/21`，上期为 `12/20`）。 卡面列 `生文：hy4-flash、hy4、DeepSeek V4.1 Flash／1017`、`生图：hy-image-v3.5-preview`，`hy4-preview` `0` 命中 —— **模型清单未变，活动到 `12/31` 没变**。 [附录 106](details.html) |")

add(R41, "电信星辰 `MaaS` 领",
    "⚪ **电信星辰 `MaaS` 领 `10` 亿 Token（**`Xing4.1-Preview` · 每账号限领一次 · 电脑端核销**）**",
    "**`12/15`（聚合层逐字「到 `12月15日`」· 已过 `6` 天）**",
    "⚪ **已结束（`12/15` 23:59 期满，已过 `6` 天）。 `AIHOT` `12/21` 页 `55` 项（`−1`）/ `¥811`（`+2`），卡册 `55` 张；`12/15` 三张到期卡已不在页（`12/21` 再核）。 `Xing4.1-Preview` 权重 `11/25` 已开放（`apache-2.0`、`59` 文件）、`20,352` 下载（`+108`）/ `1,287` 赞（`0`）；**官方 `MaaS` 页仍未核到**（第 `8` 期缺口）。 [附录 106](details.html) |")

add(R41, "`Skydive` 假期促销",
    "🟢 **`OpenAI` `Skydive` 假期促销（**`ChatGPT Plus`（EEA / 英国 / 瑞士以外）· `ChatGPT Business` 标准席 · 每周最多 `60` 分钟 `Default` 速度 · 自动灰度**）**",
    "**`2027-01-02 10:00 PT`（官方帮助中心逐字 `until January 2, 2027, at 10 a.m. PT` ＝ 北京 `1/3 02:00` · 距今 `13` 天）**",
    "🟢 **生效中（`60` 分钟/周、`Default` 速度，促销期至 `2027-01-02 10:00 PT`；第 `2` 天条款未改）。 `ChatGPT Plus`（EEA / 英国 / 瑞士以外）与 `ChatGPT Business` 标准席自动获得，`don't need to sign up, make a purchase, or click the offer`；`Pro 100 / 200 / 500` 与 `Business Premium` 本来就有；未升级者到期失去访问、剩余分钟不保留（`even if you have minutes left`）；`macOS 26` 或更高 / Windows（`12/18` 更新）。 帮助页可见文本 `8 minutes ago → yesterday`、促销页 `11 minutes → 23 hours`（页面换过、条款同值）；`Skydive holiday promo` `89,687`（`−2`）、`Using Skydive on Mac and Windows` `128,828`（`−4`）、产品页 `424,851`（`+426`）**。 [附录 106](details.html) |")

# ---------------- 4.2 ----------------
add(R42, "OpenAI `GPT-6.3 Astra` 发布",
    "🟡 **OpenAI `GPT-6.3 Astra` 发布（`Plus`/`Pro`/`Business`/`Edu`/`Enterprise`，**无 `Free`** · `1.05M` 上下文 · 原生音视频输入**）**",
    "**无截止日（模型发布；无免费档配额）**",
    "🟡 **第 `10` 天。** 发布页 `577,798` 字节（`+458`）、整页 `Free` / `free` `0` 命中、`Skydive` `0` 命中、`Plus` 原始 HTML `4` 处 / 可见文本 `2` 处、`Pro` `10` 处；可用性段仍只列五档；`3×` 只覆盖 `Plus`/`Pro`/`Business`；API `$8`/`$40` 未变；`openai.com/pricing` `858,845` 字节（`+556`，`Free` `2` 处、`Skydive` `2` 处、`free` `9` 处）。 `$200` 档 `2,650` 任务为聚合层口径，**未在一手页核到**。 [附录 106](details.html) |")

add(R42, "`TouchWAM` 触觉灵巧操作模型",
    "🟢 **`TouchWAM` 触觉灵巧操作模型全栈开源（**破晓智能 `PHANES AI` × 哈工大（深圳）· `8,048` 小时跨本体预训练 · 四项仿真基准与十项真机任务第一**）**",
    "**无截止日（开放权重；`4` 个 `apache-2.0`、`1` 个 `license:other`）**",
    "🟢 **第 `4` 期（媒体 `12/10 16:54`，仓比公告早 `6` 天 `22` 小时）。** 本期只重取两仓：`PHANES-AI/TouchAnything-v2` `0` / `5` 赞（`0`）、`PHANES-AI/TouchWAM-Pretrain` `156`（`+6`）/ `12` 赞（`0`）、`13` 文件、`safetensors.total 12,461,175,348`；`UniVTAC` / `HandsOn` / `DexJoCo-VA` 三仓本期未取。 **`Infra` 未核到独立仓；基准为官方自报。** [附录 106](details.html) |")

add(R42, "`Cognition Devin` `SWE-2.1` 付费档长期免费",
    "🟢 **`Cognition Devin` `SWE-2.1` 付费档长期免费（**`Pro`/`Max`/`Teams` · `Devin Desktop` 与 `Devin CLI` · 官方逐字 `free with no end date`**）**",
    "**无截止日（官方逐字 `no end date`；`Devin cloud` 会话与 `Ultrafast` 不参与）**",
    "🟢 **生效中（第 `4` 期）。 官方页把付费档与试用档分开写：付费档免费且无截止；试用档 `12/8 23:59 PT` 止、其后 `$0.50`/`$2.50`/`$0.05` 至 `2027/1/30`。 页 `742,821` 字节（`+6`）、`md5` 变、`through December 8` `2` 处、`free with no end date` `6` 处、`no end date` `6` 处；`pricing` `404` 第 `11` 期。 本报 `093` 曾把试用档条款当成整条活动（`103` 期纠错第 `1` 条）。 [附录 106](details.html) |")

add(R42, "亚马逊 `Ergo` 开放权重",
    "🟢 **亚马逊 `Ergo` 开放权重（**`1.1T` 总参 / `55B` 激活 / `1M` 上下文 · `MXFP4` `626 GB` 起 · 自有许可可商用**）**",
    "**无截止日（开放权重；三档精度同时公开）**",
    "🟢 **三仓 `75,242` / `9,207` / `8,505`（合计 `92,954`，`+2,223`）、`likes` `3,385` + `155` + `46`（`3,586`，`+34`）**。 **回补第 `9` 期三仓齐涨（`+1,709` / `+355` / `+159`）；另 `nvidia/Amazon-FMR-Ergo-NVFP4`（`495`（`+110`）/ `7` 赞（`0`）、`46` 文件、`632,030,853,888`、`license other`）是量化派生、不计入三仓**；许可可商用，**`MaaS` 年营收超 `$20M` 须另签**。 [附录 106](details.html) |")

add(R42, "百度文心 `Unlimited-SVG` 开放权重",
    "🟢 **百度文心 `Unlimited-SVG` 开放权重（**约 `0.5B` 激活 · 图片转可编辑 `SVG` · `MIT` · 单分片 · 本地可跑**）**",
    "**无截止日（开放权重，无活动期；建仓与更新时间只写在状态列）**",
    "🟢 **生效中（第 `17` 期 · 续涨）。 `downloads 57,131`（`+2,266`）/ `likes 3,542`（`+30`）、`20` 文件、`MIT`、单分片**；`lastModified` 本期未单取、`created 11/25 03:40Z`。 **读数统一以落盘 JSON 为准**；**总参未读出，不写。** [附录 106](details.html) |")

add(R42, "智谱 `AutoClaw` 小红书分享活动",
    "🟢 **智谱 `AutoClaw` 小红书分享活动（**关注官方号 ＋ 发帖 · `10M` Tokens 档**）**",
    "**未公布（按周发放）**",
    "🟢 **`M11W8` 第 `7` 天 `404`、`M11W9` 第 `5` 天 `404`**；索引页 `72,494` 字节**十期同值、`md5` 同值**、列表仍只有 `M11W1`–`M11W4`。 **「连续三周缺席（`11/30`–`12/13`）」成立**；`M11W5` `404` 第 `30` 期。 [附录 106](details.html) |")

add(R42, "`OpenRouter` 免费档",
    "🟢 **`OpenRouter` 免费档（**官方 API 目录口径 · `480/17/14/18`**）**",
    "未公布（动态目录）",
    "🟢 **`480`（`+1`）：进 `1`（`thinkingmachines/inkling-2-small:tee` 付费价点）/ 出 `0` / 留 `479`；`max_price=0` `17`、`:free` `14`、`prompt=0` `18`、`:batch 91`、`:tee 16 → 17`；零价 `18` 个 id 与 `:free 14` 个逐条不变**。 同抓次 `pricing` 字典 `15` 行数字变动（`deepseek-v4.1-flash` 输入 `+160.0%`、`1214:batch` 输出 `+27.3%`、`gemma-3-27b-it` 输出 `−64.4%`、`qwen3.5-35b-a3b` 输入 `−56.7%`、`glm-5.1:tee` 输入 `+33.0%` 等）、`1` 行仅字段（`kimi-k2.5` 新增缓存读 `$0.10`）；另 `19` 处非价格字段变动（`is_moderated` `3` 处、`expiration_date` 新增 `2027-01-26` 等）。 [附录 106](details.html) |")

add(R42, "`OpenCode` 免费模型清单",
    "🟡 **`OpenCode` 免费模型清单（`Free models` 段 `11` 条）**",
    "**未公布（`limited time` 均无结束日）**",
    "🟡 **`135,585` 字节（`+4,804`）、免费段 `11` 个唯一 `id` 不变（`deepseek-v4.1-flash-free` / `flint-v1.1-free` / `hy4-flash-free` / `iceman-free` / `jev-1.13-free` / `mimo-v2.6-flash-free` / `muse-ember-1.1-free` / `nemotron-3.5-lightning-free` / `nemotron-3.5-super-vl-free` / `subq-savant-1.4-free` / `tidepool-alpha-free`）**。 `Free models` 段 `12` 行文案逐字不变；`limited time` 出现 `16` 次（与上期同值） —— **免费段没有变，增量来自 `Hy4` / `MiniMax M3.1 Flash` / `Nemotron 3.5 Super VL` / `H3` 系列付费行**。 [附录 106](details.html) |")

add(R42, "百度开源 `ERNIE-5.5-Flash-Base`",
    "🟢 **百度开源 `ERNIE-5.5-Flash-Base`（**060 期首次登记 · `FP8` 与 `BF16` 双仓库 · `280B` 总参 / `14B` 激活 · `33.5T` tokens · `43` 层 · `128K` 训练上下文 / `1M` 推理上下文 · **未经中训练与后训练的 `Base` 权重**）**",
    "**无结束日（`license:other` 自定义许可，无活动期）**",
    "🟢 **`060` 期首次登记。 本期主仓 `5,708`（**`−81`**）、`BF16` `3,355`（`−6`）、`likes` `317` + `50`（`367`，`0`）**。 **主仓连续第 `8` 期回算下调、`BF16` 本期同向下跌**；**基座权重面向训练者，不是「拿来就跑」的档**（避坑 `363`）。 [附录 106](details.html) |")

add(R42, "百度 `ERNIE-5.5-Flash-Preview` 开放权重",
    "🟢 **百度 `ERNIE-5.5-Flash-Preview` 开放权重（**`Apache-2.0` · `280B` 总参 / `14B` 激活 · `1M` 上下文 · `062` 期补登**）**",
    "**无结束日（`Apache-2.0` 开放权重；建仓时点见状态列）**",
    "🟢 **三仓 `29,045` / `3,182` / `6,067`（合计 `38,294`，`+819`）、`likes` `436` + `21` + `18`（`475`，`+2`）**；`?author=baidu` 仍 `43` 仓。 `Apache-2.0`、主仓 `143` 文件。 **下载三仓齐涨、`likes` 主仓 `+2`**。 [附录 106](details.html) |")

add(R42, "`AIHOT` 的「Token 羊毛」",
    "🟡 **`AIHOT` 的「Token 羊毛」免费额度聚合页（**第三方聚合层 · 逐项标注核实日**）**",
    "**未公布（动态页面）**",
    "🟡 **`55` 项（`−1`）/ `¥811`（`+2`）/ 页 `190,516`（`−443`）/ 卡册 `55`**。 **逐条集合比对 `105`/`106` 的 `Offer.name`：新增 `1`（`商汤小浣熊免费版每天领 300 积分`）、撤下 `2`（`模思 MOSS-Live-1.1 实时音视频对话限免`、`模思 MOSS-VL 两款视觉理解模型限时免费`，两卡 `validThrough 2026-12-21T07:00:00Z`）**；核实日 `12/21` `43` 张、`12/20` `3` 张、`12/16` `2` 张、`12/11` `2` 张、`12/9` `2` 张、`12/12` / `12/5` / `12/3` 各 `1` 张（合计 `55`，避坑 `446`）；逐卡对齐：`12/20 → 12/21` `40` 张、`12/19 → 12/20` `3` 张、`12/19 → 12/21` `1` 张、`12/17 → 12/21` `1` 张、未动 `9` 张；**只引页面自报折算 `¥811`（`+2`），不配平**；卡册与项数同值（每项一张卡，第五章第 `3` 条）。 [附录 106](details.html) |")

add(R42, "`Google Antigravity` 个人免费档",
    "🟢 **`Google Antigravity` 个人免费档（**官方定价页逐字 `$0/month` · 免费档 `Models included` `2` 个模型**）**",
    "**未公布（长期免费档）**",
    "🟢 **`/pricing` 连续第 `7` 期 `200`（`334,815` 字节（`0`）、`md5` 变）：免费档 `$0/month`、`Models included` 列 `Gemini Helium` + `Gemini Hydrogen`（`2` 个）、`Baseline agent quota refreshed weekly`**；整页 `Gemini Helium` `9` 处 / `Gemini Hydrogen` `7` 处 / `Models included` `6` 处 / `$19.99` `1` 处；`Gemini 4 Hydrogen` `0` 命中、`Will be removed` `0`、`New Gemini Helium` `0`、`freeAndPlus` `1`；`ag_home` `200`（`229,505` 字节、同字节、`md5` 变），`Gemini Helium` `4` 处、`New Gemini Helium` `0`、`gemini-helium` `6` 处，**首页字节不替代定价页读数**。 [附录 106](details.html) |")

add(R42, "`Gemini 4 Hydrogen` 对免费用户开放",
    "🟢 **`Gemini 4 Hydrogen` 对免费用户开放（**官方逐字 `free users will get access ... via auto model selection` · `$1.50` / `$7.50` 每百万 · `1M` 上下文**）**",
    "**无结束日（产品能力，非活动；官方未给任何期限）**",
    "🟢 **生效中（067 期补入 · `blog.google` 一手）。 免费路径只有两条：`Gemini` 应用（**自动选模，下拉里点不到**）与 `Google Search`（全部用户）。** ⚠️ 无额度、无次数、无开关；**`Antigravity` 免费个体档 `Models included` 列 `2` 个（`Gemini Helium` + `Gemini Hydrogen`）、`Gemini 4 Hydrogen` `0` 命中**。 [附录 106](details.html) |")

add(R42, "`thinkingmachines/Inkling-2-Mini` 开放权重",
    "🟢 **`thinkingmachines/Inkling-2-Mini` 开放权重（**`26.4B` 总参 / `3.4B` 激活 · 预训练基座同期开放**）**",
    "**无截止日（开放权重）**",
    "🟢 **`572,291`（`+11,051`）/ `4,699` 赞（`+39`，详情口径）**；同族 `Inkling-2-Mini-Base` **`created 12/9 21:59:57Z`、`apache-2.0`、`12,918` 下载（`+1,219`）/ `639` 赞（`+45`，详情口径）**。 [附录 106](details.html) |")

add(R42, "`thinkingmachines/Inkling-2-Small` 开放权重",
    "🟢 **`thinkingmachines/Inkling-2-Small` 开放权重（**`Apache-2.0` · `gated: false` · `36` 个文件 / `24` 个分片 · `image-text-to-text` · 通用多模态**）**",
    "**无结束日（`Apache-2.0` 开放权重，无活动期）**",
    "🟢 **详情口径 `227,853` 下载 / `760` 赞（`created 2026-11-04T19:51:05Z`、`lastModified 2026-11-20T14:09:59Z`、`apache-2.0`、`gated false`、`36` 文件 / `24` 分片、`safetensors.total 594,050,672,720`、`usedStorage 393,509,649,692`）**。 同门 `Inkling-2-Small-MXFP8` 详情 `5,793` / `28`（`created 11-04T19:51:29Z`、`lastModified 11-20T14:10:39Z`、`48` 分片、`fp8`）；`105` 期按 `?author=tmlab` 列表写 `229,980` / `758` 与 `6,227` / `28` —— **列表旧于详情、以详情为准（第五章第 `2` 条、避坑 `457`）**。 [附录 106](details.html) |")

add(R42, "腾讯混元 `Hy4 flash` 开放权重",
    "🟢 **腾讯混元 `Hy4 flash` 开放权重（**`220.25B` 实测 · 激活 `11.3B` + `0.43B` · `1M` · `Tencent Hy License 1.0`**）**",
    "**无截止日（权重永久开放；许可证 `§10` 有商用门槛，不是时间门槛）**",
    "🟢 **三仓 `29,982` / `4,074` / `3,276`（合计 `37,332`，`−1,704`）、`likes` `621` + `28` + `28`（`677`，`0`）**。 **三仓连续第 `3` 期齐跌、点赞持平；全族五仓合计 `54,495`（`−2,688`）**。 许可 `Apache 2.0` 派生 + `§10`：对外 `MaaS` 过 `$50M` 或 `1` 亿 `MAU` 须另签。 [附录 106](details.html) |")

add(R42, "腾讯混元 `Hy4`（旗舰",
    "🟢 **腾讯混元 `Hy4`（旗舰 · 非 `flash`）开放权重（**`770B` 总参 / 激活 `49B` + 视觉 `1.23B` · `1M` · `78` 层 · `256` 路由专家取 `top-8` ＋ `1` 共享 · `Tencent Hy License`**）**",
    "**无截止日（权重永久开放；`license: other` → `Tencent Hy License`，须读 `LICENSE` 原文）**",
    "🟢 **（`075` 期补登）两仓 `Hy4` / `Hy4-base` 为 `14,971` / `2,192`（合计 `17,163`，`−984`）、`likes` `203` + `13`（`216`，`0`）**。 **`Hy4` 五仓首次齐跌（`Hy4-flash` 三仓连续第 `3` 期齐跌）**；**`BF16` 约 `1.5TB`、`FP8` 约 `770GB` —— 开放≠可本地跑**；量化走 `AngelSlim/Hy4-GGUF`。 [附录 106](details.html) |")

add(R42, "阿里 `Qwen4-Max` 发布",
    "🟡 **阿里 `Qwen4-Max` 发布（**`2.4T` 主干 / 每 token 激活 `71B` + `328B` `N-Gram Embedding` · `1M` 上下文 · 原生视觉 · `$1.5` / `$4.5` 每百万 token**）**",
    "**无截止日（付费旗舰；小尺寸 `Qwen4` 已开源 —— 型号与许可证见状态列）**",
    "🟡 **官方仓 `439,362`（`+15,379`）/ `10,981` 赞（`+210`）、`-FP8` `449,286`（`+7,566`）/ `1,135`（`+2`）、`unsloth` 的 `GGUF` `40,032,138`（`+2,392,809`，`limit=200` 打满）**。 **回补第 `9` 期三项齐涨；`GGUF` 合计 `122,226,780`（`+9,678,855`，`91.1×`）；另 `nvidia/Qwen4-35B-A3B-NVFP4`（`10,551` 下载（`+1,430`）/ `331` 赞（`+37`）、`27` 文件、`39,858,509,681`）是量化派生、不计入。** [附录 106](details.html) |")

add(R42, "美团 `LongCat-2.5` 以 `MIT` 公开权重",
    "🟢 **美团 `LongCat-2.5` 以 `MIT` 公开权重（**`1.6T` 总参 / `48B` 激活 · `1M` 上下文 · 文本 + 图 + 视频 · `231` 个文件**）**",
    "**无截止日（开放权重，官方未给回收 / 下线日）**",
    "🟢 **已公开。 `downloads` `4,264`（**`−49`**）、`likes` `144`（`0`）**。 **同门 `LongCat-2.0` 本期 `1,780`（**`−15`**）、`likes` `284`（`0`）—— 连续第 `5` 期同向下跌**；`083` 起定的规矩是「不解释、只记方向」。 [附录 106](details.html) |")

add(R42, "`MiniMax H3-Image` `4K` 五折 · 第二版",
    "🟠 **`MiniMax H3-Image` `4K` 五折 · 第二版（**新文案无截止日 · 新增「宽 × 高 ≥ `1660` 万像素」门槛**）**",
    "**无截止日（新版文案整句删掉日期：`2026-11-18` / `截止` / `结束` 各 `0` 命中）**",
    "🟠 **第二版第 `33` 天仍在架。 `www.minimaxi.com/pricing` 本期 `286,301` 字节（`0`、`md5` 变）：`1660` `2` 处、`2026-11-18` `0` 命中、`4K` `14` 处、`5 折` `4` 处 / `5折` `12` 处**。 **横幅撤 ≠ 折扣停；文案里没有任何日期 —— 不替它排日；同字节看 `md5`、字节不可跨页比**（避坑 `421` / `454`）。 [附录 106](details.html) |")

add(R42, "DeepSeek `V4.1-Flash-1214` 开放权重",
    "🟢 **DeepSeek `V4.1-Flash-1214` 开放权重（**`MIT` · `763.2B` 总参（`safetensors` 实算）· `1M` 上下文 · `85` 个文件 / `48` 分片**）**",
    "**无截止日（开放权重；官方未给回收日）**",
    "🟢 **`HF` `created 2026-12-12T15:40:56Z`、`lastModified 2026-12-14T15:00:11Z`、`mit`、`gated false`、`downloads 121,760`（`+11,340`）/ `likes 4,404`（`+289`）、`safetensors.total 763,205,315,794`**。 `OpenRouter` 的 `deepseek/deepseek-v4.1-flash-1214` 平台价 `$0.034`/`$0.60`（本期未动；`6` 段峰谷 `overrides` 仍未回填）；`1214:batch` `$0.05 → $0.045` / `$0.15 → $0.191`（缓存读 `$0 → $0.002`）；`1214:tee`（`$0.55`/`$1.40`）、`1017`（`$0.098`/`$0.294`、缓存 `$0.00294`）未动；官方 `deepseek-flash` 价不变（闲时 `$0.15`/`$0.6`、峰时 `$0.3`/`$1.2`，缓存命中 `$0.003`/`$0.006`）。 **权重读数见第三章第 `1` 节；调价见第一章第 `2` 节**。 [附录 106](details.html) |")

add(R42, "`XingChen-AGI` `Xing-VL2.0-Decision-20261215`",
    "🟢 **`XingChen-AGI` `Xing-VL2.0-Decision-20261215`（**`Qwen3.8-27B` 底座 · 图像多选决策模型 · `26.1B` 总参 · `Apache-2.0`**）**",
    "**无截止日（开放权重；官方未给回收日）**",
    "🟢 **`created 2026-12-15T12:16:47Z`（北京 `12/15 20:16`、窗口外）、`lastModified 12/15 12:30Z`、`zero-shot-classification`、`48` 文件、`safetensors.total 26,085,330,160`、`usedStorage 52,224,546,216 B`、`downloads 34`（`+1`、微增）/ `likes 0`**。 README 自报 `Decision Index 0.3 Public Vision Suite` **`83.84`**（`self-reported`，私有集另行评测）；**只做图像多选分类（`1–255` 个选项），不生成文本、坐标或检测框**。 [附录 106](details.html) |")

add(R42, "腾讯 `LIVoice-Simul-4B`",
    "🟢 **腾讯 `LIVoice-Simul-4B`（**流式同传 · `6.3B` · `audio-to-audio` · `gated: auto`**）**",
    "**无截止日（开放权重；官方未给回收日）**",
    "🟢 **`created 2026-12-14T11:42:36Z`（北京 `12/14 19:42`，`100` 期窗口内漏登、`101` 期补登）、`lastModified 12/17 09:22Z`、`BF16` `6,318,465,280` 参、`usedStorage 15,069,027,174 B`、`27` 文件、`audio-to-audio`、`gated: auto`、`downloads 211`（`+46`）/ `likes 22`（`+1`）**。 卡头 `license: apache-2.0`；**README 为 `gated: auto` 授权制，只记仓元数据、不引文案**。 [附录 106](details.html) |")

add(R42, "`Perplexity` `Hydra 1 Flash` 开放权重",
    "🟢 **`Perplexity` `Hydra 1 Flash` 开放权重（**`321B` MoE（`288` 专家取 `8`）· 由 `zai-org/GLM-5.3-Flash` 经异步 RL 后训练 · `MIT` · `FP8-GPTQ` · `328 GB`**）**",
    "**无截止日（开放权重；官方未给回收日）**",
    "🟢 **`created 2026-12-15T21:06:56Z`（北京 `12/16 05:06`，`101` 窗口内漏登、`103` 期补登）、`lastModified 12/16 16:36Z`、`downloads 1,089`（`+227`）/ `likes 246`（`+40`）、`safetensors.total 321,323,031,390`、`74` 个文件、`gated false`**。 README：纯 RL 后训练（`rank-32 LoRA`、`CISPO`）；自报 `WANDR K=1` 比 `GLM-5.3-Flash` 高 `35pp+`、`Vals AI` 独立评测 `Legal Research Bench v2` `55.77% @ $0.09`（`#1 open-weight`）、`Finance Agent v2.1` `63.52% @ $0.06`。 **权重与边界见第一章第 `3` 条**。 [附录 106](details.html) |")

add(R42, "`Mistral` `Mistral 5 Nano` / `Flash` 开放权重",
    "🟢 **`Mistral` `Mistral 5 Nano` / `Flash` 开放权重（**代号 `NemoChonk` · `Nano 95B` 总参 / `7B` 激活、`Flash 422B` / `24B` 激活 · `1M` 上下文 · 多模态 + agentic + reasoning + coding · 与 `NVIDIA` 联合、`Mistral Ecosystem Open-Weight 5`（改版 `MIT`）**）**",
    "**无截止日（开放权重；`license: other` 须读原文，模型托管商 / 大营收公司须另签）**",
    "🟢 **`HF` 仓 `mistralai/NemoChonk-Nano-95B-A7B-Preview`（`created 12/16 13:29Z`、`downloads 20,465`（`+4,949`）、`likes 2,064`（`+264`）、`lastModified 2026-12-21T09:41:08Z` ＝ 北京 `12/21 17:41` 窗口内）与 `…-Flash-422B-A24B-Preview`（`downloads 5,548`（`+1,114`）/ `likes 769`（`+100`）、`lastModified 12/18 17:04:41Z`），均 `gated false`**；`OpenRouter` 两条 `mistral-5-flash` `$0.084`/`$0.24`、`mistral-5-nano` `$0.042`/`$0.12` 本期未再动，`is_open_weight` 仍 `false` —— **权重免费下载、API 按量付费、未进免费池**。 [附录 106](details.html) |")

add(R42, "`Google` `EmbeddingGemma for Biomedicine` 开放权重",
    "🟢 **`Google` `EmbeddingGemma for Biomedicine` 开放权重（**医疗多模态嵌入 · 文本 `270M` / 图文 `440M` / 统一 `740M`（含 `300M` 音频编码器）· `768` 维 · `8192` 上下文 · `HAI-DEF Terms of Use`**）**",
    "**无截止日（开放权重；`license: other` → `HAI-DEF Terms`，须读原文）**",
    "🟢 **`google/embeddinggemma-biomed`（`created 11/20 23:42Z`、`lastModified 12/17 16:52Z`、`downloads 1,588`（`+455`）/ `likes 229`（`+40`）、`16` 文件、`safetensors.total 744,371,512`）；端侧 `litert-community/embeddinggemma-biomed-740m-litert-lm` `36` 下载（`+24`）/ `4` 赞（`+1`）、`5` 文件；`ggml-org/embeddinggemma-biomed-GGUF` `3,044` 下载（`+400`）/ `3` 赞（`0`）、`6` 文件（三仓 `lastModified` 仍 `12/17`）**。 官方博客 `Dec 17, 2026`：映射医学影像 / 临床文本 / 单细胞基因表达到同一嵌入空间，配合 `MedGemma 2` 做本地 `RAG`，自报 `33` 项基准中 `32` 项超基线。 三仓连续第 `4` 天起量（避坑 `450` / `453`）。 [附录 106](details.html) |")

add(R42, "`Meta` `Muse Glimmer 1.5 30B` 开放权重",
    "🟢 **`Meta` `Muse Glimmer 1.5 30B` 开放权重（**`30B` dense · `BF16 29.8B` · `Apache-2.0` · 文本 + 图像 + 视频 → 文本 · `1M` 上下文（`OpenRouter`）**）**",
    "**无截止日（开放权重；`Apache-2.0`）**",
    "🟢 **`meta-models/Muse-Glimmer-1.5-30B`（`created 12/10 21:32:05Z`、`lastModified 12/18 21:19:44Z`、`downloads 14,907`（`+10,262`）/ `likes 1,190`（`+343`，详情口径）、`24` 文件、`gated false`、`BF16 29,776,626,688`、`apache-2.0`）；同族 `8` 仓合计 `702,182`（作者列表逐仓相加），其中 `GGUF` 单仓 `600,942` / `295`（`7` 文件）、`ExecuTorch` `64,799` / `15`、`NVFP4` `7,489` / `183`、`INT4` `2,773` / `44`、`assistant` `5,428` / `16`、`NVFP4-assistant` `4,333` / `10`、`INT4-assistant` `1,511` / `9`；`OpenRouter` `meta/muse-glimmer-1.5` `$0.30`/`$1.20` 未变（`1M`、`is_open_weight: true`）**。 [附录 106](details.html) |")

add(R42, "`Prime Intellect` `INTELLECT-4` 开放权重",
    "🟢 **`Prime Intellect` `INTELLECT-4` 开放权重（**`284B` MoE / `13B` 激活 · `MIT` · `1M` 上下文 · 递归语言模型（`RLM`）· 由 `DeepSeek-V4-Flash-Base` 后训练**）**",
    "**无截止日（开放权重；`MIT`）**",
    "🟢 **`PrimeIntellect/INTELLECT-4`（`created 12/18 04:49:23Z`、`lastModified 12/19 19:03:11Z`、`downloads 593`（`+530`）/ `likes 125`（`+56`）、`safetensors.total 284,334,567,511`、`55` 文件、`gated false`）；同批 `PrimeIntellect/INTELLECT-4-BF16`（`created 12/19 01:22:38Z`、`lastModified 12/19 19:03:15Z`、`downloads 192`（`+190`）/ `likes 1`（`+1`））。`OpenRouter` `prime-intellect/intellect-4` `$0.10`/`$0.40`（缓存读 `$0.01`）、`:free` `$0`/`$0`、`1M` 本期未动 —— 新开源与 `:free` 同在目录**。 [附录 106](details.html) |")

add(R42, "`Nex-AGI` `Nex-IC` 开放权重",
    "🟢 **`Nex-AGI` `Nex-IC` 开放权重（**半导体 IC 设计多模态 Agent · `MIT` · 约 `749B`（`F8_E4M3` 约 `747B`）· `262,144` 上下文 · 基座 `DeepSeek-V4.1-Flash-1017`**）**",
    "**无截止日（开放权重；`MIT`）**",
    "🟢 **`nex-agi/Nex-IC`（`created 12/14 15:12:14Z`、`lastModified 12/17 01:19:48Z`、`downloads 210`（`+117`）/ `likes 10`（`0`）、`68` 文件、`safetensors.total 748,979,953,264`）；同族 `nex-agi/Nex-IC-Flash`（`created 12/14 15:12:15Z`、`lastModified 12/16 08:57:49Z`、`downloads 107`（`+60`）/ `likes 10`（`0`）、`135` 文件、`safetensors.total 179,999,981,459`、`license: other`）；`OpenRouter` `nex-agi/nex-ic` `$0.60`/`$2.40`、缓存读 `$0.012`、`262,144` 上下文本期未动**。 [附录 106](details.html) |")

add(R42, "`NVIDIA` `Nemotron-Labs-Cascade-3-30B-A3B` 开放权重",
    "🟢 **`NVIDIA` `Nemotron-Labs-Cascade-3-30B-A3B` 开放权重（**`31.6B` `BF16` · MoE · `reasoning` / `agentic-coding` / `tool-use` · `license: other` → `openmdw-1.1`**）**",
    "**无截止日（开放权重；`openmdw-1.1`，须读原文）**",
    "🟢 **`nvidia/Nemotron-Labs-Cascade-3-30B-A3B`（`created 12/18 05:31:50Z`（北京 `12/18 13:31`）、`lastModified 12/19 00:12:06Z`、`downloads 4,868`（`+3,476`）/ `likes 554`（`+276`）、`31` 文件、`safetensors.total 31,577,937,344`、`license: other` → `openmdw-1.1`）；本抓次 `OpenRouter` 全量 `480` 条仍无对应 id**。 [附录 106](details.html) |")
