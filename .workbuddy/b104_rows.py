# -*- coding: utf-8 -*-
"""104 期第四章定点改写行（4.1 12 行 + 4.2 28 行）。needing 键为 103 期行名片段。"""

R41 = []
R42 = []


def add(bucket, needle, name, deadline, status):
    status = status.rstrip()
    if status.endswith("|"):
        status = status[:-1].rstrip()
    row = "|" + name + "| " + deadline + " | " + status + " |"
    assert row.count("|") == 4, row[:120]
    bucket.append((needle, row))


# ---------------- 4.1 ----------------
add(R41, "`Qoder` 国际版 / 国内版",
    "⚪ **`Qoder` 国际版 / 国内版 `MiniMax M4` 每日限免（**活动 `12/8 01:00`–`12/12 24:00`（北京）· 每日专属额度内按 `0×` 计费、不消耗任何 `Credits` · 超额按限时 `8` 折 `0.16×` 续用**）**",
    "**`12/12` 24:00（官方逐字「至 2026 年 12 月 12 日 24:00」· 已过 `6` 天 `18` 小时 `7` 分）**",
    "⚪ **已结束（`12/13 00:00` 收口，已过 `6` 天 `18` 小时 `7` 分）。 两版活动页 `867,243` / `290,549` 字节（`.com` `+281`、`.cn` `−328,955`、均未摘页）、可见文本不变（`已结束` `8` / `4` 处、`12 月 12 日` 各 `2` 处、`MiniMax M4` 各 `29` 处）、原始 HTML 的 `已结束` `.com` `24` 处 / `.cn` `12 → 10` 处；`.com` 的「极致（`Ultimate`）」档仍在（另一档的限时免费，不是本活动复活）；每日额度 `00:00` 重置不结转、过期不能补领。 [附录 104](details.html) |")

add(R41, "`fal` 上线阿里 `HappyWan`",
    "🟢 **`fal` 上线阿里 `HappyWan`（**`Wan 3.0` 之后的新视频模型 · 单次最长 `45` 秒一致视频 / 最多 `70` 个参考 · 登录送 `2` 段 `480p` · 首 `7` 天 `5` 折**）**",
    "**`12/21`（付费计划内额度领取截止，官方页逐字 `Everyone on a fal plan by December 21`、未给时刻 · 距今 `2` 天；`101` 期按旧文案 `December 14` 写）**",
    "🟢 **生效中（领取日顺延一周，第 `13` 天）。 免费 `2` 段仍在页（第 `12` 次复核）；`launch week` 逐字从 `12/7` 起、官方未给止日；`250` 段 `720p` 文案 `by December 21`（`to use by January 31` 不变）、页 `530,679` 字节（`+1,119`）**（可见文本 `December 21` `2` 处 / `January 31` `2` 处 / `250` `3` 处 / `launch week` `1` 处）—— **文案日期会改，不是关活动**（避坑 `441`）。 `5` 折不是免费，额度不结转。 [附录 104](details.html) |")

add(R41, "`Cognition Devin` 的 `SWE-2.1` 限免",
    "⚪ **`Cognition Devin` 的 `SWE-2.1` 限免（**付费档 `Pro`/`Max`/`Teams` **无截止日** · 试用档已到期**）**",
    "**`12/9` 15:59（仅试用档 · 已过 `10` 天 `2` 小时 `8` 分；付费档无截止日）**",
    "⚪ **试用档已收口（`12/8 23:59 PT` ＝ 北京 `12/9` 15:59）。 官方页仍写 `through December 8, 2026`（未改过去时）、`free with no end date` 仍 `6` 处；页 `742,821` 字节（`+153`）、`through December 8` 仍 `2` 处。 `pricing` 页 `404` 第 `9` 期。 [附录 104](details.html) |")

add(R41, "腾讯混元 `Hy4 flash` · `WorkBuddy`",
    "🟠 **腾讯混元 `Hy4 flash` · `WorkBuddy` 限时免费（**`220.25B` 实测总参（含 `64B` Engram）/ 激活 `11.3B` + `0.43B` / `1M` 上下文 · 官方口径「`11/30` 前」**）**",
    "**`12/31`（官方公众号逐字「延期至 `12月31日`」· 距今 `12` 天）**",
    "🟢 **生效中（第 `39` 天）。 官方原文逐字「延期至 `12月31日`」，另附两条边界：图片/视频任务切模型照扣积分、每日额度分级触顶可耗积分**。 三仓 `32,023` / `4,702` / `3,623`（合计 `40,348`，`−2,128`）、`likes 676`（`0`）—— **三仓齐跌、点赞持平（首次回落）**。 [附录 104](details.html) |")

add(R41, "百度 `ERNIE 5.5 Flash Preview` 发布",
    "🟢 **百度 `ERNIE 5.5 Flash Preview` 发布（**`280B` 总参 / `14B` 激活 / `1M` 上下文 · 官方逐字「权重将于 `11月25日前` 开源」· 同日在 `OpenRouter` 出现 `:free` 零价条目**）**",
    "**`11/25` 前（官方逐字 `权重将于11月25日前开源` —— 是「前」不是「当天」· 已过 `26` 天）**",
    "⚪ **已兑现（`11/23 17:00` 上线三仓，已过 `26` 天）。 三仓 `28,190` / `3,023` / `5,478`（合计 `36,691`，`+642`）、`likes` `434` + `21` + `18`（`473`，`−28`）。 `?author=baidu` 仍 `43` 仓**；**另：`OpenRouter` 的 `:free` 端点连续第 `7` 期缺席，基座仍 `$0.28`/`$1.13`（第一章第 `1` 条）**。 [附录 104](details.html) |")

add(R41, "MiniMax `H3-Image` `4K` 生图限时",
    "🟠 **MiniMax `H3-Image` `4K` 生图限时 `5` 折（**官方定价页横幅逐字「4K 生图限时 5 折」· 要求最终交付图片宽 × 高 ≥ 1660 万像素**）**",
    "**`11/18 00:00`（北京 · 旧版逐字「即日起至 2026 年 11 月 18 日 00:00」· 已过 `31` 天）**",
    "⚪ **旧版已过期（`11/18 00:00` 到期）；现行版本是第二版（无截止日、`1660` 万像素门槛），见 `4.2`。 本行只记「旧版过期」。** 第二版第 `31` 天、页 **`286,301` 字节（`−814`；`www.minimaxi.com/pricing` 促销口径未变：`1660` `2` 处、`2026-11-18` `0` 命中、`4K` `14` 处、`5 折` `4` / `5折` `12` 处）**；**横幅撤 ≠ 折扣停**。 截止日不跨版本。 [附录 104](details.html) |")

add(R41, "Runway 平台 `Kling 4.0` 五折",
    "🟠 **Runway 平台 `Kling 4.0` 五折（**`promoBanners` 数组第三条 · 逐字 `25% off on every plan through November 30`**）**",
    "**`11/30`（官方逐字 `through November 30` · 已过 `18` 天 `10` 小时 `12` 分）**",
    "🟠 **已过 `18` 天 `10` 小时 `12` 分仍挂（两次同字节：均 `1,344,521` 字节（`+4,317`、完整抓取、结尾 `</html>`）、数组仍 `3` 条、`Kling` `18` 处 / `November` `8` 处）。 `Kling` 过期第 `18` 天仍挂。 [附录 104](details.html) |")

add(R41, "Runway 企业版「最多",
    "🟠 **Runway 企业版「最多 `2` 个月用量免费」（**官方横幅逐字 `Enterprises get up to 2 months of usage free. Sign by 12/31.`**）**",
    "**`12/31`（官方逐字 `Sign by 12/31`；`expiresAt 2027-01-01T05:00:00Z` ＝ 北京 `1/1 13:00` · 距今 `12` 天）**",
    "🟠 **生效中（距截止 `12` 天）。 可见文本里 `up to 2 months` `2` 处、`Sign by 12/31` `2` 处（原始 HTML 双份 `4`/`4`）；三要件口径未变、仍缺两个（`up to` 是上限、`terms` 页此前 `404`）**。 [附录 104](details.html) |")

add(R41, "免费档三个第三方模型",
    "🟠 **`Google Antigravity` 免费档三个第三方模型 `11/30` 移除（`Claude Sonnet 4.6` / `Claude Opus 4.6` / `GPT-OSS-120B`）**",
    "**`11/30`（官方脚注逐字 `Will be removed on November 30, 2026.` · 已过 `19` 天，本期为执行后第 `14` 期读数）**",
    "⚪ **已执行（第 `14` 期读数）。 `/pricing` 连续第 `5` 期 `200`（`209,194` 字节、`+3,699`）：个人档 `data-tier=\"freeAndPlus\"`、`$0/month`、`Models included` `2` 个（`Gemini Helium` + `Gemini Hydrogen`）、`Baseline agent quota refreshed weekly`；页头横幅 `New Gemini Helium in Google Antigravity`（`Read post` `1` 处），付费档列 `Gemini Neon` / `Gemini Carbon` / `Gemini Helium` / `Gemini Hydrogen` / `Orchestrator` / `Claude Sonnet 5.5` / `Claude Opus 5.5`；`Will be removed` `0` 处、`Gemini 4 Hydrogen` `0` 命中** —— **三个第三方模型已不在页面**；**`ag_home` 本期 `000`**，首页字节不替代定价页。 [附录 104](details.html) |")

add(R41, "科研 / 安全 6 个月免费档",
    "🟡 **`Google Antigravity` 科研 / 安全 6 个月免费档（**官方逐字 `for 6 months` · **本报告至今唯一一条「官方明写期限 + 明写条件」的免费额度**）**",
    "**6 个月（官方逐字 `free of charge for 6 months` · 起点是获批日，非固定日历日）**",
    "🟡 **以申请通过为准（官方逐字 `free of charge for 6 months`，未给统一截止日）。 `/pricing` 本期 `200`（`209,194`）、免费档 `2` 个模型（`Gemini Helium` + `Gemini Hydrogen`）；个人档 `$0/month` 与 `Models included` 两行均在，周配额只写 `Baseline agent quota refreshed weekly`；`ag_home` 本期 `000`。 [附录 104](details.html)** |")

add(R41, "微信小程序（云开发）送",
    "🟢 **微信小程序（云开发）送 `10` 亿 Token + `10` 万张生图（**聚合层逐字 · 限云开发内、需实名 · 生文 `hy4-flash`/`hy4`/`DeepSeek V4.1 Flash／1017`、生图 `hy-image-v3.5-preview`**）**",
    "**`12/31`（聚合层逐字「到 `12月31日`」· 距今 `12` 天）**",
    "🟢 **生效中（`AIHOT` 羊毛页仍在，核实日随全页转向 `12/19`（上期为 `12/18`））。 卡面列 `生文：hy4-flash、hy4、DeepSeek V4.1 Flash／1017`、`生图：hy-image-v3.5-preview`，`hy4-preview` `0` 命中 —— **模型清单未变，活动到 `12/31` 没变**。 [附录 104](details.html) |")

add(R41, "电信星辰 `MaaS` 领",
    "⚪ **电信星辰 `MaaS` 领 `10` 亿 Token（**`Xing4.1-Preview` · 每账号限领一次 · 电脑端核销**）**",
    "**`12/15`（聚合层逐字「到 `12月15日`」· 已过 `4` 天）**",
    "⚪ **已结束（`12/15` 23:59 期满，已过 `4` 天）。 `AIHOT` `12/19` 页 `56` 项（`+2`）/ `¥809`（`0`），卡册 `56` 张；`12/15` 三张到期卡已不在页。 `Xing4.1-Preview` 权重 `11/25` 已开放（`apache-2.0`、`59` 文件）、`20,188` 下载（`+50`）/ `1,287` 赞（`−10`）；**官方 `MaaS` 页仍未核到**（第 `7` 期缺口）。 [附录 104](details.html) |")

# ---------------- 4.2 ----------------
add(R42, "OpenAI `GPT-6.3 Astra` 发布",
    "🟡 **OpenAI `GPT-6.3 Astra` 发布（`Plus`/`Pro`/`Business`/`Edu`/`Enterprise`，**无 `Free`** · `1.05M` 上下文 · 原生音视频输入**）**",
    "**无截止日（模型发布；无免费档配额）**",
    "🟡 **第 `8` 天。** 发布页 `577,088` 字节（`−34,067`）、整页 `Free` / `free` `0` 命中、`Plus` 原始 HTML `4` 处 / 可见文本 `2` 处、`Pro` `10` 处；可用性段仍只列五档；`3×` 只覆盖 `Plus`/`Pro`/`Business`；API `$8`/`$40` 未变；`openai.com/pricing` `857,940` 字节（`−35,181`，出现 `Skydive` `1` 处）。 `$200` 档 `2,650` 任务为聚合层口径，**未在一手页核到**。 [附录 104](details.html) |")

add(R42, "`TouchWAM` 触觉灵巧操作模型全栈开源",
    "🟢 **`TouchWAM` 触觉灵巧操作模型全栈开源（**破晓智能 `PHANES AI` × 哈工大（深圳）· `8,048` 小时跨本体预训练 · 四项仿真基准与十项真机任务第一**）**",
    "**无截止日（开放权重；`4` 个 `apache-2.0`、`1` 个 `license:other`）**",
    "🟢 **第 `2` 期（媒体 `12/10 16:54`，仓比公告早 `6` 天 `22` 小时）。** `HF` `PHANES-AI` `5` 个模型仓（`TouchAnything-v2` `0`、`UniVTAC` `0`、`HandsOn` `72`、`DexJoCo-VA` `104`、`Pretrain` `146`（`+5`）；`likes` `5` / `3` / `2` / `4` / `12`）＋ 数据集仓 `TouchWAM-DexMulti`；代码 `PhanesAI/TouchWAM`。 **`Infra` 未核到独立仓；基准为官方自报。** [附录 104](details.html) |")

add(R42, "豆包工作「教师专属会员」赠送",
    "🟢 **豆包工作「教师专属会员」赠送 `6` 个月（**全国教师 · 每人总价值 `1,000` 元 · `68` 元/月标准套餐等额额度 ＋ 每月超百元创作额度包（`Seedance` 视频 / `Seedream` 图片）**）**",
    "**未公布（官方未给领取截止日，也未给名额上限）**",
    "🟢 **本期（媒体一手，稿子 `12/10 10:55:45`）。** `IT之家` 逐字「面向全国教师赠送 6 个月教师专属会员套餐，每人总价值 1000 元，完成身份认证即可领取」；领取：**豆包内发口令「教师认证」**或扫公众号二维码。 **官方两页 `教师`/`免费`/`1000`/`认证` 各 `0` 命中（第 `29` 期；`doubao_work` `57,769` 字节）** —— 额度与资格全部标「媒体转述」。 [附录 104](details.html) |")

add(R42, "`Cognition Devin` `SWE-2.1` 付费档长期免费",
    "🟢 **`Cognition Devin` `SWE-2.1` 付费档长期免费（**`Pro`/`Max`/`Teams` · `Devin Desktop` 与 `Devin CLI` · 官方逐字 `free with no end date`**）**",
    "**无截止日（官方逐字 `no end date`；`Devin cloud` 会话与 `Ultrafast` 不参与）**",
    "🟢 **生效中（第 `2` 期）。 官方页把付费档与试用档分开写：付费档免费且无截止；试用档 `12/8 23:59 PT` 止、其后 `$0.50`/`$2.50`/`$0.05` 至 `2027/1/30`。 页 `742,821` 字节（`+153`）、`through December 8` `2` 处、`no end date` `6` 处；`pricing` `404` 第 `9` 期。 本报 `093` 曾把试用档条款当成整条活动（`103` 期纠错第 `1` 条）。 [附录 104](details.html) |")

add(R42, "亚马逊 `Ergo` 开放权重",
    "🟢 **亚马逊 `Ergo` 开放权重（**`1.1T` 总参 / `55B` 激活 / `1M` 上下文 · `MXFP4` `626 GB` 起 · 自有许可可商用**）**",
    "**无截止日（开放权重；三档精度同时公开）**",
    "🟢 **三仓 `69,969` / `8,628` / `8,193`（合计 `86,790`，`+3,090`）、`likes` `3,536`（`+1`）**。 **回补第 `7` 期三仓齐涨（涨幅收窄：`+2,703` / `+218` / `+169`）；另 `nvidia/Amazon-FMR-Ergo-NVFP4`（`created 12/12 03:48` 北京、`632.0B` / `659.8 GB`、`299` 下载（`+89`）/ `7` 赞（`+1`）、`license other`）是量化派生、不计入三仓**；许可可商用，**`MaaS` 年营收超 `$20M` 须另签**。 [附录 104](details.html) |")

add(R42, "百度文心 `Unlimited-SVG` 开放权重",
    "🟢 **百度文心 `Unlimited-SVG` 开放权重（**约 `0.5B` 激活 · 图片转可编辑 `SVG` · `MIT` · 单分片 · 本地可跑**）**",
    "**无截止日（开放权重，无活动期；建仓与更新时间只写在状态列）**",
    "🟢 **生效中（第 `15` 期 · 续涨）。 `downloads 52,133`（`+2,226`）/ `likes 3,508`（`+31`）、`20` 文件、`MIT`、单分片**；`lastModified` `12/16 07:41Z`（与上期同值）、`created 11/25 03:40Z`、`safetensors.total 3,336,106,240`、`usedStorage 13,357,741,436 B`。 **读数统一以落盘 JSON 为准**；**总参未读出，不写。** [附录 104](details.html) |")

add(R42, "智谱 `AutoClaw` 小红书分享活动",
    "🟢 **智谱 `AutoClaw` 小红书分享活动（**关注官方号 ＋ 发帖 · `10M` Tokens 档**）**",
    "**未公布（按周发放）**",
    "🟢 **`M11W8` 第 `5` 天 `404`、`M11W9` 第 `3` 天 `404`**；索引页 `72,494` 字节**八期同值**、列表仍只有 `M11W1`–`M11W4`。 **「连续三周缺席（`11/30`–`12/13`）」成立**；`M11W5` `404` 第 `28` 期。 [附录 104](details.html) |")

add(R42, "`OpenRouter` 免费档",
    "🟢 **`OpenRouter` 免费档（**官方 API 目录口径 · `479/17/14/18`**）**",
    "未公布（动态目录）",
    "🟢 **`479`（`+6`）：进 `12` / 出 `6` / 留 `467`；`max_price=0` `17`、`:free` `14`、`prompt=0` `18`、`:batch 91`、`:tee 16`（三格同涨 `+1`、`:batch +3`、`:tee +3`）**。 进 `google/gemini-helium`、`meta/muse-glimmer-1.5`、`nex-agi/nex-ic`、`prime-intellect/intellect-4` 与 `:free`、`google/gemini-helium:batch`、`amazon/ergo-1.0:batch`、`qwen/qwen4-35b-a3b:batch`、`deepseek/deepseek-v4.1-flash-1214:tee`、`moonshotai/kimi-k3:tee`、`~google/gemini-helium-latest`、`~moonshotai/kimi-latest:tee`；出 `meta/muse-spark-1.2-contributor`、`meta/muse-spark-1.3-contributor`、`z-ai/glm-4.5`、`z-ai/glm-4.5v`、`z-ai/glm-5-turbo`、`~google/gemini-hydrogen-latest`。 同抓次 `37` 行 `pricing` 字段变动（`24` 行数字变动：`qwen3.8-27b` 输入 `−86.7%`、`1214` 输出 `+63%` 等；`13` 行仅删字段）。 [附录 104](details.html) |")

add(R42, "`OpenCode` 免费模型清单",
    "🟡 **`OpenCode` 免费模型清单（`Free models` 段 `11` 条）**",
    "**未公布（`limited time` 均无结束日）**",
    "🟡 **`130,781` 字节（`+1,718`）、免费段 `11` 个唯一 `id` 不变（`deepseek-v4.1-flash-free` / `flint-v1.1-free` / `hy4-flash-free` / `iceman-free` / `jev-1.13-free` / `mimo-v2.6-flash-free` / `muse-ember-1.1-free` / `nemotron-3.5-lightning-free` / `nemotron-3.5-super-vl-free` / `subq-savant-1.4-free` / `tidepool-alpha-free`）**。 `Free models` 段 `12` 行文案逐字不变（仍含 `DeepSeek V4.1 Flash 1214 Free is free on OpenCode for a limited time.`）；`limited time` 出现次数 `14 → 16`，新增可见付费／临时行 `glm-5.3-fast`、`kimi-k3.1-pro-fast`、`jev-1.16` —— **免费段没有变**。 [附录 104](details.html) |")

add(R42, "百度开源 `ERNIE-5.5-Flash-Base`",
    "🟢 **百度开源 `ERNIE-5.5-Flash-Base`（**060 期首次登记 · `FP8` 与 `BF16` 双仓库 · `280B` 总参 / `14B` 激活 · `33.5T` tokens · `43` 层 · `128K` 训练上下文 / `1M` 推理上下文 · **未经中训练与后训练的 `Base` 权重**）**",
    "**无结束日（`license:other` 自定义许可，无活动期）**",
    "🟢 **`060` 期首次登记。 本期主仓 `5,860`（**`−156`**）、`BF16` `3,361`（`−44`）、`likes` `317` + `50`（`367`，`−3`）**。 **主仓连续第 `6` 期回算下调、`BF16` 本期同向下跌**；**基座权重面向训练者，不是「拿来就跑」的档**（避坑 `363`）。 [附录 104](details.html) |")

add(R42, "百度 `ERNIE-5.5-Flash-Preview` 开放权重",
    "🟢 **百度 `ERNIE-5.5-Flash-Preview` 开放权重（**`Apache-2.0` · `280B` 总参 / `14B` 激活 · `1M` 上下文 · `062` 期补登**）**",
    "**无结束日（`Apache-2.0` 开放权重；建仓时点见状态列）**",
    "🟢 **三仓 `28,190` / `3,023` / `5,478`（合计 `36,691`，`+642`）、`likes` `434` + `21` + `18`（`473`，`−28`）**；`?author=baidu` 仍 `43` 仓。 `Apache-2.0`、主仓 `143` 文件。 **下载三仓齐涨、点赞三仓齐跌**。 [附录 104](details.html) |")

add(R42, "`AIHOT` 的「Token 羊毛」",
    "🟡 **`AIHOT` 的「Token 羊毛」免费额度聚合页（**第三方聚合层 · 逐项标注核实日**）**",
    "**未公布（动态页面）**",
    "🟡 **`56` 项（`+2`）/ `¥809`（`0`）/ 页 `190,314` / 卡册 `56`**。 **逐条集合比对 `103`/`104` 的 `Offer.name`：新增 `讯飞 AStudio 体验版每天登录领 100 积分`、`超算互联网新用户免费领 1 亿 Token`（`validThrough 2026-12-31T15:59Z`），无撤下；核实日 `12/19` `42` 张、`12/16` `3` 张、`12/18` `3` 张、`12/11` `2` 张、`12/9` `2` 张、`12/12` / `12/5` / `12/17` / `12/3` 各 `1` 张（合计 `56`，避坑 `446`）**；**只引页面自报折算 `¥809`（`0`），不配平**；「卡册」是登录用户的个人收藏、非全站计数。 [附录 104](details.html) |")

add(R42, "`Google Antigravity` 个人免费档",
    "🟢 **`Google Antigravity` 个人免费档（**官方定价页逐字 `$0/month` · 免费档 `Models included` `2` 个模型**）**",
    "**未公布（长期免费档）**",
    "🟢 **`/pricing` 连续第 `5` 期 `200`（`209,194` 字节、`+3,699`）：免费档 `$0/month`、`Models included` 列 `Gemini Helium` + `Gemini Hydrogen`（`2` 个；`103` 期为 `1` 个）、`Baseline agent quota refreshed weekly`**；页头横幅 `New Gemini Helium in Google Antigravity`，付费档列 `Gemini Neon` / `Gemini Carbon` / `Gemini Helium` / `Gemini Hydrogen` / `Orchestrator` / `Claude Sonnet 5.5` / `Claude Opus 5.5`；`Gemini 4 Hydrogen` `0` 命中；`ag_home` 本期 `000`，**首页字节不替代定价页读数**。 [附录 104](details.html) |")

add(R42, "`Gemini 4 Hydrogen` 对免费用户开放",
    "🟢 **`Gemini 4 Hydrogen` 对免费用户开放（**官方逐字 `free users will get access ... via auto model selection` · `$1.50` / `$7.50` 每百万 · `1M` 上下文**）**",
    "**无结束日（产品能力，非活动；官方未给任何期限）**",
    "🟢 **生效中（067 期补入 · `blog.google` 一手）。 免费路径只有两条：`Gemini` 应用（**自动选模，下拉里点不到**）与 `Google Search`（全部用户）。** ⚠️ 无额度、无次数、无开关；**`Antigravity` 免费个体档 `Models included` 本期列 `2` 个（`Gemini Helium` + `Gemini Hydrogen`；`103` 期为 `1` 个），页面改用 `Gemini Helium` 命名、`Gemini 4 Hydrogen` `0` 命中**。 [附录 104](details.html) |")

add(R42, "`thinkingmachines/Inkling-2-Mini` 开放权重",
    "🟢 **`thinkingmachines/Inkling-2-Mini` 开放权重（**`26.4B` 总参 / `3.4B` 激活 · 预训练基座同期开放**）**",
    "**无截止日（开放权重）**",
    "🟢 **`545,754`（`+12,528`）/ `4,619` 赞（`+27`）**；同族 `Inkling-2-Mini-Base` **`created 12/9 21:59Z`、`apache-2.0`、`10,130` 下载（`+1,894`）/ `560` 赞（`+37`）**。 [附录 104](details.html) |")

add(R42, "`thinkingmachines/inkling-2-mini` 进入 `OpenRouter`",
    "🟡 **`thinkingmachines/inkling-2-mini` 进入 `OpenRouter`（**`6` 个 provider / `6` 个价点 · 按量计费 · **无 `:free` 变体**）**",
    "**无截止日（按量计费；官方未承诺免费额度）**",
    "🟡 **（`076` 期观测位）本期未重取端点接口，沿用 `088` 读数：端点 `6`、provider `4`、价点 `6`，地板 `Darkbloom` `$0.02625` / `$0.105`，顶档 `PrimeIntellect` `$0.15` / `$0.60`，`5.71×`。 同抓次 `pricing` 输入 `$0.075 → $0.02475`（`−67%`）、输出 `$0.30 → $0.099`（`−67%`）**；**价点是快照，不作趋势**；**本期已有 `:tee` 变体，但「无 `:free`」口径不变（第 `25` 天）**。 [附录 104](details.html) |")

add(R42, "腾讯混元 `Hy4 flash` 开放权重",
    "🟢 **腾讯混元 `Hy4 flash` 开放权重（**`220.25B` 实测 · 激活 `11.3B` + `0.43B` · `1M` · `Tencent Hy License 1.0`**）",
    "**无截止日（权重永久开放；许可证 `§10` 有商用门槛，不是时间门槛）**",
    "🟢 **三仓 `32,023` / `4,702` / `3,623`（合计 `40,348`，`−2,128`）、`likes` `620` + `28` + `28`（`676`，`0`）**。 **三仓齐跌、点赞持平**。 许可 `Apache 2.0` 派生 + `§10`：对外 `MaaS` 过 `$50M` 或 `1` 亿 `MAU` 须另签。 [附录 104](details.html) |")

add(R42, "腾讯混元 `Hy4`（旗舰",
    "🟢 **腾讯混元 `Hy4`（旗舰 · 非 `flash`）开放权重（**`770B` 总参 / 激活 `49B` + 视觉 `1.23B` · `1M` · `78` 层 · `256` 路由专家取 `top-8` ＋ `1` 共享 · `Tencent Hy License`**）",
    "**无截止日（权重永久开放；`license: other` → `Tencent Hy License`，须读 `LICENSE` 原文）**",
    "🟢 **（`075` 期补登）两仓 `Hy4` / `Hy4-base` 为 `14,875` / `2,679`（合计 `17,554`，`+621`）、`likes` `202` + `13`（`215`，`+1`）**。 **`BF16` 约 `1.5TB`、`FP8` 约 `770GB` —— 开放≠可本地跑**；量化走 `AngelSlim/Hy4-GGUF`。 [附录 104](details.html) |")

add(R42, "范式（`Phai`）`Phai-A1-35B-1M`",
    "🟢 **范式（`Phai`）`Phai-A1-35B-1M` 开放权重（**`35.1B` 全 `BF16` · `1M` · `Apache-2.0` · 底座 `Qwen3.6-35B-A3B`**）**",
    "**无截止日（权重永久开放）**",
    "🟢 **（`073` 期补入）`Phai-A1` 本期未单独取；同门 `Phai-M1` `12,183`（`+11`）/ `19` 赞（`+1`）** —— **下载微涨、点赞涨 `1`**；`M1` 是 `LTX-2.x Community License`，**同门两个许可不能互套**。 [附录 104](details.html) |")

add(R42, "阿里 `Qwen4-Max` 发布",
    "🟡 **阿里 `Qwen4-Max` 发布（**`2.4T` 主干 / 每 token 激活 `71B` + `328B` `N-Gram Embedding` · `1M` 上下文 · 原生视觉 · `$1.5` / `$4.5` 每百万 token**）**",
    "**无截止日（付费旗舰；小尺寸 `Qwen4` 已开源 —— 型号与许可证见状态列）**",
    "🟡 **官方仓 `403,520`（`+24,955`）/ `10,638` 赞（`+251`）、`-FP8` `431,939`（`+44,396`）/ `1,157`（`+18`）、`unsloth` 的 `GGUF` `36,286,946`（`+1,327,078`，`limit=200` 打满）**。 **回补第 `7` 期三项齐涨；`GGUF` 合计 `107,442,421`（`+5,075,719`，`89.9×`）；另 `nvidia/Qwen4-35B-A3B-NVFP4`（`created 12/15 04:00` 北京、`39.9B` / `46.9 GB`、`6,679` 下载（`+3,587`）/ `263` 赞（`+78`））是量化派生、不计入。** [附录 104](details.html) |")

add(R42, "美团 `LongCat-2.5` 以 `MIT` 公开权重",
    "🟢 **美团 `LongCat-2.5` 以 `MIT` 公开权重（**`1.6T` 总参 / `48B` 激活 · `1M` 上下文 · 文本 + 图 + 视频 · `231` 个文件**）",
    "**无截止日（开放权重，官方未给回收 / 下线日）**",
    "🟢 **已公开。 `downloads` `4,344`（**`−126`**）、`likes` `143`（`0`）**。 **同门 `LongCat-2.0` 本期 `1,834`（**`−55`**）、`likes` `283`（`0`）—— 连续第 `3` 期同向下跌**；`083` 起定的规矩是「不解释、只记方向」。 [附录 104](details.html) |")

add(R42, "`MiniMax H3-Image` `4K` 五折 · 第二版",
    "🟠 **`MiniMax H3-Image` `4K` 五折 · 第二版（**新文案无截止日 · 新增「宽 × 高 ≥ `1660` 万像素」门槛**）**",
    "**无截止日（新版文案整句删掉日期：`2026-11-18` / `截止` / `结束` 各 `0` 命中）**",
    "🟠 **第二版第 `31` 天仍在架。 `www.minimaxi.com/pricing` 本期 `286,301` 字节（`−814`）：`1660` `2` 处、`2026-11-18` `0` 命中、`4K` `14` 处、`5 折` `4` 处 / `5折` `12` 处**。 **横幅撤 ≠ 折扣停；文案里没有任何日期 —— 不替它排日；字节不可跨页比**（避坑 `421`）。 [附录 104](details.html) |")

add(R42, "DeepSeek `V4.1-Flash-1214` 开放权重",
    "🟢 **DeepSeek `V4.1-Flash-1214` 开放权重（**`MIT` · `763.2B` 总参（`safetensors` 实算）· `1M` 上下文 · `85` 个文件 / `48` 分片**）**",
    "**无截止日（开放权重；官方未给回收日）**",
    "🟢 **`HF` `created 2026-12-12T15:40:56Z`（早于发布 `1` 天 `20` 小时）、`lastModified 2026-12-14T15:00:11Z`、`mit`、`gated false`、`downloads 90,338`（`+23,511`）/ `likes 3,915`（`+360`）、`usedStorage 510,322,937,404 B`（约 `510.3 GB`）**。 `OpenRouter` 的 `deepseek/deepseek-v4.1-flash-1214` 平台价 `$0.034`/`$0.75`（输出从 `$0.46` 涨 `+63%`、缓存读 `$0.009 → $0.0165`、`6` 段峰谷 `overrides` 仍未回填）；新切片 `1214:tee`（`$0.55`/`$1.40`）与 `1214:batch`（`$0.048`/`$0.19`）；官方 `deepseek-flash` 价不变（闲时 `$0.15`/`$0.6`、峰时 `$0.3`/`$1.2`，缓存命中 `$0.003`/`$0.006`）。 **权重与基准表见第一章第 `1` 条**。 [附录 104](details.html) |")

add(R42, "`XingChen-AGI` `Xing-VL2.0-Decision-20261215`",
    "🟢 **`XingChen-AGI` `Xing-VL2.0-Decision-20261215`（**`Qwen3.8-27B` 底座 · 图像多选决策模型 · `26.1B` 总参 · `Apache-2.0`**）**",
    "**无截止日（开放权重；官方未给回收日）**",
    "🟢 **`created 2026-12-15T12:16:47Z`（北京 `12/15 20:16`，窗口内）、`lastModified 12/15 12:30Z`、`zero-shot-classification`、`48` 文件、`usedStorage 52,224,546,216 B`（约 `52.2 GB`）、`downloads 31`（`+1`、微增）/ `likes 0`**。 README 自报 `Decision Index 0.3 Public Vision Suite` **`83.84`**（`12,210` 题 / `11` 个基准；`self-reported`，私有集另行评测）；**只做图像多选分类（`1–255` 个选项），不生成文本、坐标或检测框**。 **权重与边界见第一章第 `3` 条**。 [附录 104](details.html) |")

add(R42, "腾讯 `LIVoice-Simul-4B`",
    "🟢 **腾讯 `LIVoice-Simul-4B`（**流式同传 · `6.3B` · `audio-to-audio` · `gated: auto`**）**",
    "**无截止日（开放权重；官方未给回收日）**",
    "🟢 **`created 2026-12-14T11:42:36Z`（北京 `12/14 19:42`，`100` 期窗口内漏登、`101` 期补登）、`lastModified 12/17 09:22Z`、`BF16` `6,318,465,280` 参、`usedStorage 15,069,027,174 B`、`27` 文件、`audio-to-audio`、`gated: auto`、`downloads 151`（`+18`）/ `likes 18`（`+4`）**。 卡头 `license: apache-2.0`，基座标签含 `Qwen/Qwen3.5-4B` / `Qwen3-0.6B` / `Voxtral-Mini-4B-Realtime-2602`；**README 为 `gated: auto` 授权制，只记仓元数据、不引文案**。 [附录 104](details.html) |")

add(R42, "`Perplexity` `Hydra 1 Flash` 开放权重",
    "🟢 **`Perplexity` `Hydra 1 Flash` 开放权重（**`321B` MoE（`288` 专家取 `8`）· 由 `zai-org/GLM-5.3-Flash` 经异步 RL 后训练 · `MIT` · `FP8-GPTQ` · `328 GB`**）**",
    "**无截止日（开放权重；官方未给回收日）**",
    "🟢 **`created 2026-12-15T21:06:56Z`（北京 `12/16 05:06`，`101` 窗口内漏登、`103` 期补登）、`lastModified 12/16 16:36Z`、`downloads 508`（`+338`）/ `likes 161`（`+92`）、`usedStorage 328,357,965,387 B`、`74` 个文件、`gated false`**。 README：纯 RL 后训练（`rank-32 LoRA`、`CISPO`）、约 `212B` tokens / `12,000` 沙盒 / `1,000` 张 `GB300` / 约 `5` 天；自报 `WANDR` `K=1` 比 `GLM-5.3-Flash` 高 `35pp+`、`K=1→4` 均值 `65.5% → 80.6%`、延迟 `97 → 69.3` 分；`Vals AI` 独立评测 `Legal Research Bench v2` `55.77% @ $0.09`（`#1 open-weight`）、`Finance Agent v2.1` `63.52% @ $0.06`。 **权重与边界见第一章第 `3` 条**。 [附录 104](details.html) |")

add(R42, "`Mistral` `Mistral 5 Nano` / `Flash` 开放权重",
    "🟢 **`Mistral` `Mistral 5 Nano` / `Flash` 开放权重（**代号 `NemoChonk` · `Nano 95B` 总参 / `7B` 激活、`Flash 422B` / `24B` 激活 · `1M` 上下文 · 多模态 + agentic + reasoning + coding · 与 `NVIDIA` 联合、`Mistral Ecosystem Open-Weight 5`（改版 `MIT`）**）**",
    "**无截止日（开放权重；`license: other` 须读原文，模型托管商 / 大营收公司须另签）**",
    "🟢 **`HF` 仓 `mistralai/NemoChonk-Nano-95B-A7B-Preview`（`created 12/16 13:29Z`、`downloads 6,081`、`likes 1,561`）与 `…-Flash-422B-A24B-Preview`（`created 12/16 13:27Z`、`downloads 1,840`、`likes 588`），均 `lastModified 12/18 17:04Z`、`gated false`**；`OpenRouter` 同抓次两条各降 `20%`：`mistral-5-flash` `$0.084`/`$0.24`、`mistral-5-nano` `$0.042`/`$0.12`（并补 `hugging_face_id`），`is_open_weight` 仍 `false` —— **权重免费下载、API 按量付费、未进免费池**。 [附录 104](details.html) |")

add(R42, "`Google` `EmbeddingGemma for Biomedicine` 开放权重",
    "🟢 **`Google` `EmbeddingGemma for Biomedicine` 开放权重（**医疗多模态嵌入 · 文本 `270M` / 图文 `440M` / 统一 `740M`（含 `300M` 音频编码器）· `768` 维 · `8192` 上下文 · `HAI-DEF Terms of Use`**）**",
    "**无截止日（开放权重；`license: other` → `HAI-DEF Terms`，须读原文）**",
    "🟢 **`google/embeddinggemma-biomed`（`created 11/20 23:42Z`、`lastModified 12/17 16:52Z`（北京 `12/18 00:52`）、`downloads 407` / `likes 146`）；端侧 `litert-community/embeddinggemma-biomed-740m-litert-lm` `8` 下载 / `3` 赞、`ggml-org/embeddinggemma-biomed-GGUF` `1,167` 下载 / `3` 赞（`103` 期主仓 `109`、两个端侧仓 `0` / `0`）**。 官方博客 `Dec 17, 2026`：映射医学影像 / 临床文本 / 单细胞基因表达到同一嵌入空间，配合 `MedGemma 2` 做本地 `RAG`，自报 `33` 项基准中 `32` 项超基线。 `HF`/`Gemini`/`Kaggle` 可下、`LiteRT-LM`/`GGUF`/`Ollama` 支持。 三仓同日起量（第五章第 4 条 / 避坑 `450`）。 [附录 104](details.html) |")
