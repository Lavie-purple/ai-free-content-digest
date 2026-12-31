# -*- coding: utf-8 -*-
"""生成 b116_rows.py：115 期 4.1/4.2 全行跳期 + 本期实质改写行覆盖（116 期最终值）。"""
import io
import re
import sys

sys.path.insert(0, "C:/Users/lavie/WorkBuddy/automation-2026-09-14-00-49-15/.workbuddy")
import rowtools116 as T

r41o, r42o = T.load_rows()
r41 = [T.bump(r) for r in r41o]
r42 = [T.bump(r) for r in r42o]


def patch(rows, idx, pairs):
    s = rows[idx - 1]
    for old, new in pairs:
        assert s.count(old) == 1, (idx, old[:70], s.count(old))
        s = s.replace(old, new)
    rows[idx - 1] = s


def setrow(rows, idx, text):
    rows[idx - 1] = text


# ---------------- 4.1 整行覆盖 ----------------
setrow(r41, 75,
    "|🟢 **`火山引擎`（方舟）`Seedance 2.6 flash` 限时优惠（**所有分辨率按刊例价 `8` 折计费 · 以 `480p` 为例最低约 `0.24` 元 / 秒 · 页面时间戳 `2026.12.29 17:43:07`**）**| **`1/14` 24:00（个人档 · UTC+8；官方逐字「个人用户：2026 年 12 月 22 日 21:00 至 2027 年 1 月 14 日 24:00」· 企业档至 2027 年 1 月 31 日 24:00 · 距今 `14` 天）** | 🟢 **生效中（首记 · 第 `9` 天）。** 官方逐字 `Seedance 2.6 flash 开启限时优惠活动，所有分辨率均按刊例价 8 折计费。以 480p 为例，最低降至约 0.24 元 / 秒。`；**本期 `volcengine.html` 退化为 JS 骨架壳**：`1,973,723 → 1,088,948`（`−884,775`、`md5 7e8ce59a`），可见文本仅 `1,546` 字符（`You need to enable JavaScript to run this app.` ＋ 文档导航），可见文本 `8折` `0` / `2027 年 1 月 14 日` `0` / `0.24` `0` 命中（数据仍在脚本里：`8折` `12`、`2027 年 1 月 14 日` `2`、`Kimi-K3.2-Flash` `2`、时间戳 `2026.12.29 17:43:07` `1`）→ **骨架壳只作「页面结构变化」记录、不作条款依据**；同日 `volcengine_free.html` 仍完整 `1,973,723`（同字节、`md5` 变 `debe29d7`、可见文本 `20,926` 字符**零 diff**；可见 `8折` `6` / `2027 年 1 月 14 日` `1` / `0.24` `4`、原始 `8折` `12` / `2027 年 1 月 14 日` `2`），本行条款以完整页与 `115` 期全文为准。 **这是限时折扣、不是免费额度**（避坑 `441`）。 [附录 116](details.html) |")

setrow(r42, 16,
    "|🟢 **`OpenRouter` 免费档（**官方 API 目录口径 · `488/17/14/18`**）**| 未公布（动态目录） | 🟢 **`488`（`−3`）：进 `0` / 出 `3` / 留 `488`；`max_price=0` `17`、`:free` `14`、`prompt=0` `18`、`:batch` `92`（`−1`）、`:tee` `27` 五格中仅 `:batch` 减 `1`。** **出 `3`：`microsoft/phi-4`、`mistralai/codestral-2508`、`mistralai/codestral-2508:batch`（三条 `expiration_date` 均 `2026-12-31`，到期摘除）**；**零价 `18` 与 `:free 14` 逐条不变（`zero diff` / `free diff` 均空）**；同抓次 `pricing` 字典 `12` 行变动（`10` 行数字、`2` 行仅字段）：`deepseek/deepseek-v4-pro` 输出 `$1.7 → $2.6`（`+52.9%`）/ 缓存 `$0.08 → $0.1`（`+25.0%`）/ 输入 `$0.9 → $1.3`（`+44.4%`）、`reflection/beam-1.0-501b-a23b` 输出 `$0.4 → $1`（`+150.0%`）/ 缓存 `$0.015 → $0.04`（`+166.7%`）/ 输入 `$0.125 → $0.26`（`+108.0%`）、`qwen/qwen4-35b-a3b` 输出 `$0.36 → $0.15`（`−58.3%`）/ 输入 `$0.06 → $0.02`（`−66.7%`）/ 缓存 `$0.000003 →（删）`（`115` 期 `+200.0%` / `+140.0%` 全撤回）、`google/gemma-4-26b-a4b-it` 输出 `−1.8%` / 缓存 `−39.3%` / 输入 `−39.3%`、`google/gemma-4-31b-it` 输出 `−4.9%` / 缓存 `−6.5%` / 输入 `−3.3%`、`qwen/qwen3.8-27b:batch` 三项各 `−25.0%`、`google/gemma-3-4b-it` 输出 `−50.0%` / 输入 `−20.0%` / 新增 `input_cache_read $0.00000002`、`deepseek/deepseek-v4.1-flash` 缓存 `+33.3%`、`qwen/qwen3-30b-a3b-instruct-2507` 输出 `+6.7%` / 输入 `+11.1%` / 新增缓存 `$0.00000005`、`amazon/ergo-1.0:batch` 输出 `−3.3%` / 输入 `−5.6%`、`openai/gpt-oss-120b:batch` 与 `20b:batch` 各仅新增缓存字段（`$0.0000000148` / `$0.000000012`）；另 `8` 处非价格字段（`anthropic/claude-fable-5.2` 与别名 `is_moderated False → True`、`openai/gpt-6-astra` `True → False`、`deepseek-v4-pro` `max_completion_tokens 393,216 → 943,718`、`gemma-3-4b-it` `16,384 → 117,964`、`qwen3-30b-a3b-instruct-2507` `235,929 → 65,536`、`qwen4-35b-a3b` `context_length 1,048,576 → 500,000`、`beam-1.0-501b-a23b` `131,072 → 943,718`）；全量 `alias` `29` 持平、`is_open_weight` `200 → 199`、`expiration_date` `22 → 19`（三条到期摘除、无新增无改期）、`is_moderated` `142 → 143`；`:free 14` 名单未动；`tencent/hy4-flash` 与 `1214` 均不在变动表（未动）。 [附录 116](details.html) |")

setrow(r42, 21,
    "|🟡 **`OpenCode` 免费模型清单（`Free models` 段 `11` 条）**| **未公布（`limited time` 均无结束日）** | 🟡 **`137,198` 字节（`+719`、`md5` 变 `1547609c`，`115` 期为 `136,479` / `f2815e69` 逐字节未变）**、免费段 `11` 个唯一 `id`（原 `10` 个逐条不变：`deepseek-v4.1-flash-free` / `flint-v1.1-free` / `hy4-flash-free` / `iceman-free` / `jev-1.13-free` / `mimo-v2.6-flash-free` / `muse-ember-1.1-free` / `nemotron-3.5-lightning-free` / `nemotron-3.5-super-vl-free` / `tidepool-alpha-free`；**新增第 `11` 个 `crux-alpha-free`**，逐字 `Crux-Alpha Free crux-alpha-free https://opencode.ai/inference/openai/v1/chat/completions @ai-sdk/openai-compatible`，描述 `Crux-Alpha Free is a stealth model that's free on OpenCode for a limited time. The team is using this time to collect feedback and improve the model…`）。 原始 HTML `-free` `11 → 12` 处、`limited time` `15 → 16` 处、`Free models` `4` 处、`subq-savant` `2` 处；免责声明新增 `Crux-Alpha Free: Trial use only — do not submit personal or confidential data… Hosted outside the US and EU; not available in the US`（`Trial use only` `2 → 3`、`stealth model` `3 → 4`、`Hosted outside the US` `0 → 1`），句 `EU.` 改为 `EU, except as noted below.`。 `SubQ Savant 1.5` / `1.4`（`$0.10` / `$0.50` / `$0.01`）仍在页 —— **付费条目、不是免费池**。 [附录 116](details.html) |")

setrow(r42, 37,
    "|🟡 **`AIHOT` 的「Token 羊毛」免费额度聚合页（**第三方聚合层 · 逐项标注核实日**）**| 未公布（动态页面） | 🟡 **`53` 项（`−2`）/ `¥751`（`−1`）/ 页 `196,402`（`−4,256`、`md5 7aed1a7b`）/ 卡册 `53`**。 描述改为「截至12月31日，共 53 项免费大模型额度（可折算 ¥751），其中 33 项能通过 API 调用」（`33` 项 API 持平）；**集合比对 `115`/`116` 的 `Offer`：`in` `1`、`out` `3` → 真实下架 `2` 张、改价 `1` 张** —— `in` 为 `Rime 每月 50 美元语音模型额度（≈¥333）`（`115` 为 `≈¥334`、`position` `12 → 11`，系改价不是新卡）；`out` 为 `海绵音乐每天登录领 100 积分（100 积分）`（原 `position 1`）、`Rime …（≈¥334）`、`华为云码道新用户送 300 积分（300 积分）`（原 `position 29`、`validThrough 2026-12-30T16:00:00Z` 已到期）；`华为云码道免费版每日签到领 50 积分` 由 `position 2` 升至 `1`、`validThrough` 由 `2026-12-31T15:59:59Z` 延至 `2027-02-28T15:59:59Z`；核实日 `12/31` `44` 张、`12/29` `2` 张、`12/28` `2` 张、`12/27` `1` 张，另 `12/24` / `12/25` / `12/11` / `12/5` 各 `1` 张；`dateModified 2026-12-31T10:41:00.053Z`；**只引页面自报折算，不配平**。 [附录 116](details.html)  |")

setrow(r42, 78,
    "|🟢 **`NVIDIA` `Nemotron-Labs-Dory2.0-4B` 开放权重（**`4B` 级 · 四仓 `BF16` / `NVFP4` / `GGUF` / `NVFP4-GGUF` · `license: other` · `108` 期首见**）**| **无截止日（开放权重；`license: other` 须读原文）** | 🟢 **生效中（第 `10` 期）。** 三仓详情（本期重取）：`…-GGUF` `206,344` / `722` 赞（`+32,398` / `+74`；`created 12/22 16:14:25Z`、`lastModified 12/31 06:12:20Z`、`13` 文件、`license other`）；`…-NVFP4` `5,023` / `199` 赞（`+615` / `+34`；`created 12/20 00:57:35Z`、`lastModified 12/31 06:03:37Z`、`22` 文件）；`…-BF16` `12,247` / `470` 赞（`+1,939` / `+40`；`created 12/20 00:56:37Z`、`lastModified 12/31 06:02:09Z`、`21` 文件）；三仓合计 `223,614` / `1,391`（`+34,952` / `+148`）。 **第 `4` 仓 `…-NVFP4-GGUF`**（`created 12/28 18:57:24Z`、`lastModified 12/31 06:17:05Z`、`2,069` 下载 / `11` 赞（`+1,511` / `+5`）、`13` 文件、`license other`）；四仓合计 `225,683` / `1,402`（`+36,463` / `+153`）；**`?author=nvidia` 列表 `8` / `705` / `197` / `469` 分别滞后 `3` / `17` / `2` / `1`（下载已相等）；四仓 `lastModified` 全落 `12/31 06:02–06:17Z`（北京 `14:02–14:17`，窗口内）**。 [附录 116](details.html)  |")

setrow(r42, 79,
    "|🟢 **腾讯混元 `Hy4.1 flash` 开放权重（**`220.26B` 实测总参（`safetensors`）/ `INT4` 量化 `91.74B` · `151` 个文件 · `1M` 上下文（`OpenRouter`）· `Tencent Hy License`**）**| **无截止日（开放权重；`license: other` → `tencent-hy-license`，须读 `LICENSE` 原文）** | 🟢 **生效中（首记 · 第 `9` 天）。** `HF` 两仓：`tencent/Hy4.1-flash`（`created 12/22 12:27:47Z`、`lastModified 12/24 08:06:30Z`（**本期未变**）、`downloads 10,681` / `likes 756`（`+1,330` / `+51`；详情口径；`?author=tencent` 列表 `10,681` / `756` 同值）、`151` 文件、`safetensors.total 220,257,630,765`、`image-text-to-text`、`gated false`）；`tencent/Hy4.1-flash-INT4`（`created 12/22 12:28:13Z`、`lastModified 12/24 08:06:46Z`、`5,381` / `67`（`+704` / `+4`）、`151` 文件、`safetensors.total 220,628,826,669`）；两仓合计 `16,062` / `823`（`+2,034` / `+55`）。 `OpenRouter` `tencent/hy4.1-flash` 本期不在变动表（`$0.035` / `$0.1405`、`1M`、`is_open_weight true` 同）。 [附录 116](details.html) |")

setrow(r42, 80,
    "|🟢 **智谱 `zai-org/GLM-5.4` 开放权重（**首个 `Loop Transformer` 旗舰 · `GlmLoopForConditionalGeneration` / `model_type glm_loop` · `292` 文件 / `282` 分片 · `mxfp8` · `arXiv 2602.15763`**）| **无截止日（开放权重；`license: other` 须读原文）** | 🟢 **生效中（首记 · 第 `8` 天）。 主仓 `downloads 23,342`（`+3,660`）/ `likes 1,450`（`+78`）、`created 12/1 12:44:53Z`、`lastModified 12/31 05:21:01Z`（`115` 期为 `12/23 15:32:13Z`，**窗口内更新**，北京 `13:21`）、`753,985,860,610`、`gated false`；`BF16` `24,565`（`+2,342`）/ `224`（`+4`）、`lastModified 12/31 05:24:02Z`；`FP8` `11,625`（`+1,643`）/ `31`（`+2`）、`lastModified 12/31 05:24:02Z`，三仓合计 `59,532` / `1,705`（`+7,645` / `+84`）；`?author=zai` `30` 条、主仓列表 `23,342` / `1,449`（点赞滞后 `1`）、`BF16` `223`、`FP8` `30`、`?search=GLM-5.4` `30` 条（`zai` `3` 条、社区 `27` 条，首位 `AtomicChat/GLM-5.4-Uncensored-GSQ-RCO-GGUF` `92,947` / `378`）；`OpenRouter` `$1.4` / `$4.4`、`1M` 本期未在变动表；`Devin` 已上 `GLM-5.4` High/Low/Max。 [附录 116](details.html) |")

# ---------------- 4.1 定点改写 ----------------
patch(r41, 1, [
    ("（同字节、`md5` 变 `9b74caaa` / `2f57e378`，`.com` `qoder_m4` 同值 `9b74caaa`、可见文本相同、未摘页）；`qoder_events` 仍 `404`（`117,404` 字节响应体、`md5` 变 `4649e359`）",
     "（同字节、`md5` 变 `1cc19f58` / `2f57e378`；`.com` 第二份 `qoder_m4b` 同字节同 `md5 9b74caaa` 逐字节未变、`.cn` `qoder_cn_m4` 同 `md5 2f57e378` 逐字节未变、可见文本相同、未摘页）；`qoder_events` 仍 `404`（`117,404` 字节响应体、`md5 4649e359` 逐字节未变）"),
])

patch(r41, 2, [
    ("生效中（第 `10` 天；页改版、活动口径整体更换）。 `fal_happywan.html` `530,934 → 326,468`（`−204,466`、`md5 630cbfc1 → dd645d8f`）：",
     "生效中（第 `10` 天；页改版后再改文案、套餐表与领取口径未变）。 `fal_happywan.html` `530,934 → 324,113`（`−206,821`、`md5 630cbfc1 → fae42640`；`115` 期为 `326,468` / `dd645d8f`）："),
    ("旧「`Sign in for 2 free HappyWan videos in launch week`」「`Everyone on a fal plan by December 21 gets up to 250 more at 720p, to use by January 31`」整段撤下（`December 21` `4 → 0` / `January 31` `4 → 0` / `480p` `7 → 0` / `2 free` `0`）；新表逐字 `Launch offer: everyone on a plan by Dec 31, 11:59pm PT gets its free generations once, current subscribers and upgrades included. Use them by Jan 31.`，`Starter 5` / `Standard 15` / `Pro 100` / `Max 250`（`Works on` 列 `Starter`/`Standard` 为 `Meta Muse Video 2, HappyWan, Nano Banana 3`，`Pro`/`Max` 另含 `Seedance 2.5, Flux 3 Max, H3 Max`）；`Try HappyWan` `0 → 3`、`Dec 31, 11:59pm PT` `2` 处、`HappyWan` `155`、`250` `12 → 8`。",
     "`115` 期改版后的 `Free generations on fal plans` 套餐表仍在：`Launch offer` `2` 处、`Dec 31, 11:59pm PT` `2` 处、`Jan 31` `2` 处、`Try HappyWan` `3` 处、`50% off` `4` 处均与 `115` 同；本期页文案整体精简改写（`Alibaba's newest video model, also known as Wan 4.0:` → `Generate videos up to 45 seconds long, with sound, consistent characters…`），`HappyWan` `155 → 143`、`45 seconds` `27 → 22`、`Wan 4.0` `27 → 25`，可见文本 `28,560 → 27,364` 字符 —— **套餐表与领取口径未变，变的是营销文案**。"),
])

patch(r41, 3, [
    ("页 `746,611` 字节（同字节、`md5` 变 `25dff551`）", "页 `746,611` 字节（同字节、`md5` 变 `6043f1f8`）"),
    ("`md5 adc27a5a`", "`md5 cd2c2e2c`"),
    ("`md5 2c994fff`", "`md5 a5d7c74a`"),
])

patch(r41, 4, [
    ("（同字节、`md5` 变 `36fb7506`）", "（同字节、`md5` 变 `a1680ca1`）"),
])

patch(r41, 5, [
    ("三仓 `28,668` / `3,247` / `4,041`（合计 `35,956`，`+78`）、`likes` `628` + `30` + `33`（`691`，`+1`）—— 三仓下载两涨一跌、`lastModified 12/23 12:35–12:38Z` 全平。",
     "三仓 `28,482` / `3,264` / `4,058`（合计 `35,804`，`−152`）、`likes` `630` + `30` + `33`（`693`，`+2`）—— 三仓下载一涨两跌（`FP8 +17`、`base +17`、主仓 `−186`）、`likes` 主仓 `+2`、`lastModified 12/23 12:35–12:38Z` 全平。"),
])

patch(r41, 7, [
    ("三仓 `27,578` / `2,682` / `6,245`（合计 `36,505`，`−877`）、`likes` `411` + `22` + `18`（`451`，`+1`）。",
     "三仓 `26,603` / `2,526` / `6,102`（合计 `35,231`，`−1,274`）、`likes` `413` + `23` + `19`（`455`，`+4`）。"),
    ("`OpenRouter` 全量 `491` 条内", "`OpenRouter` 全量 `488` 条内"),
])

patch(r41, 9, [
    ("第一份 `pricing` 完整（`1,510,550` 字节、`+284`、`md5` 变 `4fe8a203`、完整到 `</html>`、可见文本同）",
     "第一份 `pricing` 完整（`1,510,550` 字节、`+0`、`md5` 变 `5241389f`、完整到 `</html>`、可见文本零 diff）"),
    ("第二份 `pricing2` 本期恢复完整：`600,456 → 1,510,550`（`+910,094`、`md5 4fe8a203`，与第一份同字节同 `md5`），两份一致",
     "第二份 `pricing2` 同字节、`md5 5241389f`（与第一份同字节同 `md5`），两份一致"),
])

patch(r41, 10, [
    ("第一份完整件（`1,510,550` 字节、`+284`、`md5 4fe8a203`）", "第一份完整件（`1,510,550` 字节、`+0`、`md5 5241389f`）"),
])

patch(r41, 11, [
    ("`md5 4fe8a203`", "`md5 5241389f`"),
])

patch(r41, 19, [
    ("第 `12` 次实证**（`11/15` / `11/17` / `11/19` / `11/23` ×2 / `11/30` / `12/31` 未到期）",
     "第 `13` 次实证**（`11/15` / `11/17` / `11/19` / `11/23` ×2 / `11/30` / `12/31` 未到期；`endsAt` `7` 条日期集合仍逐项相同）"),
])

patch(r41, 53, [
    ("列表 `72,494` 字节（`103`–`115` 共 `13` 期同长；`md5 1bec256a` 与 `114` 同值、`103`–`113` 为 `311eb250`）",
     "列表 `72,494` 字节（`103`–`116` 共 `14` 期同长；`md5 1bec256a` 与 `114`–`116` 同值、`103`–`113` 为 `311eb250`）"),
    ("（`11/23`–`12/30`）成立**", "（`11/23`–`12/31`）成立**"),
])

patch(r41, 60, [
    ("`/pricing` `310,376` 字节（`−1,287`、`md5` 变 `d2d23603`、完整、可见文本 diff 仅新增 `Skip to content`）",
     "`/pricing` `310,376` 字节（`+0`、`md5` 变 `3f18db24`、完整、可见文本零 diff）"),
    ("`ag_home` `245,956` 字节（`−1,092`、`md5` 变 `64d2d5f1`、可见 diff 同仅 `Skip to content`；",
     "`ag_home` `245,956` 字节（`+0`、`md5` 变 `4aa4ccac`、可见文本零 diff；"),
])

patch(r41, 61, [
    ("`/pricing` `310,376` 字节（`−1,287`、`md5` 变 `d2d23603`、完整、可见文本仅新增 `Skip to content`）",
     "`/pricing` `310,376` 字节（`+0`、`md5` 变 `3f18db24`、完整、可见文本零 diff）"),
])

patch(r41, 69, [
    ("定价页本期未取；**未见「`Fable` 一周」促销字样**，**未逐字比对该段，不作因果判断**。",
     "定价页 `1,490,893` 同字节（`md5` 变 `55d84a9d`）；**本期未逐字比对「`Fable` 一周」促销段，不作因果判断**。"),
])

patch(r41, 70, [
    ("生效中（`AIHOT` 羊毛页仍在，核实日 `12/30`）。 页 `55` 项（`+1`）/ `¥752`（`+49`）；卡面列 `生文：hy4-flash、hy4、DeepSeek V4.1 Flash／1017`、`生图：hy-image-v3.5-preview`，`hy4-preview` `0` 命中 —— **模型清单未变，活动到 `12/31` 没变**。",
     "生效中（`AIHOT` 羊毛页仍在，核实日 `12/31`；`validThrough 2026-12-31T15:59:00.000Z`、`position` `35 → 33`）。 页 `53` 项（`−2`）/ `¥751`（`−1`）；卡面列 `生文：hy4-flash、hy4、DeepSeek V4.1 Flash／1017`、`生图：hy-image-v3.5-preview`，`hy4-preview` `0` 命中 —— **模型清单未变，活动到 `12/31` 没变（今天最后一天）**。"),
])

patch(r41, 71, [
    ("`AIHOT` `12/30` 页 `55` 项（`+1`）/ `¥752`（`+49`），卡册 `55` 张；`12/15` 三张到期卡仍不在页。 `Xing4.1-Preview` 权重 `11/25` 已开放（`apache-2.0`、`59` 文件）、`9,731` 下载（`−1,251`）/ `1,285` 赞（`0`）；",
     "`AIHOT` `12/31` 页 `53` 项（`−2`）/ `¥751`（`−1`），卡册 `53` 张；`12/15` 三张到期卡仍不在页。 `Xing4.1-Preview` 权重 `11/25` 已开放（`apache-2.0`、`59` 文件）、`7,775` 下载（`−1,956`）/ `1,287` 赞（`+2`）；`?author=XingChen` `19` 仓、新仓 `Xing4.1-Flash`（`created 12/30 07:27Z`、`0` 下载 / `65` 赞）；"),
])

patch(r41, 72, [
    ("本期核实日 `12/30`、`到 12月31日`）", "本期核实日 `12/31`、卡面 `validThrough 2027-01-31T15:59:00.000Z`、`position` `45 → 43`）"),
])

patch(r41, 73, [
    ("帮助页 `115,804`（`−2`、`md5` 变 `0a51584e`，可见文本 diff 仅 `Updated: 15 hours ago → 2 days ago`；`January 2, 2027` `2` / `10 a.m. PT` `2` / `automatically` `4` / `60 minutes` `2`）、促销页 `75,582`（`−54`、`md5 5b23e8d3`，可见文本 diff 同 `Updated: 15 hours ago → 2 days ago`；`January 2, 2027` `4` / `10 a.m. PT` `4` / `automatically` `2`）、产品页 `431,146`（同字节、`md5` 变 `aeb479da`）；`pricing` `864,699`（`−90`、`md5 d9cedd9c`、`Free` `2` / `Skydive` `2` / `free` `9`）、`openai_index_astra` `583,922`（`+63`、`md5 a64aeac7`）**。",
     "帮助页 `115,991`（`+187`、`md5` 变 `dbea2d0d`，可见文本 diff 仅 `2 days → 14 hours`、`steps. → steps:`、`Default. → Default .`；`January 2, 2027` `2` / `10 a.m. PT` `2` / `automatically` `4` / `60 minutes` `2`）、促销页 `75,616`（`+34`、`md5 194e726a`，可见文本 diff `2 days → 13 hours`、`one → 1`、`click → select`、`seven → 7` ×2；`January 2, 2027` `4` / `10 a.m. PT` `4` / `automatically` `2`）、产品页 `430,533`（`−613`、`md5` 变 `b5e12d77`、可见文本同）；`pricing` `864,700`（`+1`、`md5 243c2c67`、可见文本同、`Free` `2` / `Skydive` `2` / `free` `9`）、`openai_index_astra` `583,859`（`−63`、`md5 3aec087b`、可见文本同）**。"),
])

patch(r41, 74, [
    ("定价页 `1,490,893`（同字节、`md5` 变 `39535f31`；`Opus 5.6` / `Sonnet 5.6` 各 `3`、`Free` `46` 同）、新闻页 `349,867`（同字节、`md5` 变 `8c4b3a6b`、日期 `December 30, 2026`）、`opus56` 页 `554,476`（同字节同 `md5 e42fc7eb` 逐字节未变）、`anthropic_engineering` `349,163`（`+43`、`md5 a00b1a30`）。",
     "定价页 `1,490,893`（同字节、`md5` 变 `55d84a9d`；`Opus 5.6` / `Sonnet 5.6` 各 `3`、`Free` `46` 同）、新闻页 `349,867`（同字节、`md5` 变 `e66271be`、日期 `December 31, 2026`）、`opus56` 页 `554,476`（同字节同 `md5 e42fc7eb` 逐字节未变）、`anthropic_engineering` `349,163`（同字节、`md5` 变 `f89432fc`）。"),
])

patch(r41, 76, [
    ("`sf_models` `546,748`（`+344`、`md5 1f47afe1`，旧 API Key 失效公告仍为「`2027 年 1 月 1 日 0 点失效`」）；`HF` 两仓 `9,351` / `705` 与 `4,677` / `63`（合计 `14,028` / `768`）。",
     "`sf_models` `546,748`（同字节、`md5` 变 `0f17daff`，旧 API Key 失效公告仍为「`2027 年 1 月 1 日 0 点失效`」）；`HF` 两仓 `10,681` / `756` 与 `5,381` / `67`（合计 `16,062` / `823`）。"),
])

# ---------------- 4.2 定点改写 ----------------
patch(r42, 1, [
    ("发布页 `583,922` 字节（`+63`）", "发布页 `583,859` 字节（`−63`）"),
    ("`openai.com/pricing` `864,699` 字节（`−90`、`md5 d9cedd9c`，`Free` `2` 处、`Skydive` `2` 处、`free` `9` 处）",
     "`openai.com/pricing` `864,700` 字节（`+1`、`md5 243c2c67`、可见文本同，`Free` `2` 处、`Skydive` `2` 处、`free` `9` 处）"),
])

patch(r42, 2, [
    ("`TouchWAM-Pretrain` `214`（`+5`）/ `12` 赞（`0`）、`TouchWAM-DexJoCo-VA` `161` / `4`、`TouchWAM-HandsOn` `114` / `2`、`TouchWAM-UniVTAC` `0` / `3`、`TouchWAM-Bench2Dex` `0` / `0`（`created 12/29 01:51Z`）；",
     "`TouchWAM-Pretrain` `222`（`+8`）/ `12` 赞（`0`）、`TouchWAM-DexJoCo-VA` `166`（`+5`）/ `4`、`TouchWAM-HandsOn` `114` / `2`、`TouchWAM-UniVTAC` `0` / `3`、`TouchWAM-Bench2Dex` `0` / `1`（`+1`，`created 12/29 01:51Z`）；"),
])

patch(r42, 3, [
    ("`doubao_work` `61,970` 字节（`+630`、`md5 bf0f205c`）", "`doubao_work` `62,770` 字节（`+800`、`md5 0feaff87`、可见文本零 diff）"),
])

patch(r42, 4, [
    ("页 `746,611` 字节（同字节、`md5` 变 `25dff551`）", "页 `746,611` 字节（同字节、`md5` 变 `6043f1f8`）"),
])

patch(r42, 5, [
    ("三仓 `96,103` / `11,122` / `9,285`（合计 `116,510`，`+3,496`）、`likes` `3,468` + `157` + `46`（`3,671`，`+4`）**。 **三仓续涨（`+3,168` / `+241` / `+87`），`likes` 主仓 `+4`；另 `nvidia/Amazon-FMR-Ergo-NVFP4`（`1,235`（`+78`）/ `10` 赞（`0`）",
     "三仓 `98,411` / `11,396` / `9,364`（合计 `119,171`，`+2,661`）、`likes` `3,475` + `157` + `46`（`3,678`，`+7`）**。 **三仓齐涨（`+2,308` / `+274` / `+79`），`likes` 主仓 `+7`、另两仓 `0`；另 `nvidia/Amazon-FMR-Ergo-NVFP4`（`1,305`（`+70`）/ `10` 赞（`0`）"),
])

patch(r42, 9, [
    ("`downloads 75,893`（`+1,797`）/ `likes 3,671`（`+5`）、`20` 文件、`MIT`、单分片**；`lastModified 12/16 07:41Z` 未变、`created 11/25 03:40Z`。",
     "`downloads 77,536`（`+1,643`）/ `likes 3,675`（`+4`）、`20` 文件、`MIT`、单分片**；`lastModified 12/16 07:41Z` 未变、`created 11/25 03:40Z`。"),
])

patch(r42, 10, [
    ("索引页 `72,494` 字节**十八期同值、`md5` 同值 `1bec256a`**", "索引页 `72,494` 字节**十九期同值、`md5` 同值 `1bec256a`（逐字节未变）**"),
    ("（`11/23`–`12/30`，按 `M11W9` = `12/21`–`12/27` 反推）", "（`11/23`–`12/31`，按 `M11W9` = `12/21`–`12/27` 反推）"),
])

patch(r42, 33, [
    ("本期主仓 `5,378`（`−40`）、`BF16` `3,314`（`+26`）、`likes` `304` + `48`（`352`，`0`）**。 **主仓转跌 `−40`、`BF16` 续涨 `+26`、点赞持平**",
     "本期主仓 `5,331`（`−47`）、`BF16` `3,284`（`−30`）、`likes` `305` + `48`（`353`，`+1`）**。 **主仓与 `BF16` 双跌（`−47` / `−30`）、点赞主仓 `+1`、`BF16` `0`**"),
])

patch(r42, 34, [
    ("三仓 `27,578` / `2,682` / `6,245`（合计 `36,505`，`−877`）、`likes` `411` + `22` + `18`（`451`，`+1`）**；`?author=baidu` 仍 `43` 仓。 `Apache-2.0`、主仓 `143` 文件。 **三仓续跌（`−776` / `−80` / `−21`）、`likes` 主仓 `−1` / `BF16` `+1` / `FP8` `+1`**。",
     "三仓 `26,603` / `2,526` / `6,102`（合计 `35,231`，`−1,274`）、`likes` `413` + `23` + `19`（`455`，`+4`）**；`?author=baidu` 仍 `43` 仓。 `Apache-2.0`、主仓 `143` 文件。 **三仓续跌（`−975` / `−156` / `−143`）、`likes` 三仓齐涨（`+2` / `+1` / `+1`）**。"),
])

patch(r42, 39, [
    ("已复核（`/pricing` `310,376` 字节、`−1,287`、`md5` 变 `d2d23603`、完整）：`$0/month` `1` 处、`Models included` `6` 处、`Gemini Helium` `7` / `Gemini Hydrogen` `7`、`Baseline agent quota refreshed weekly` `1`、`$19.99` `1`、`freeAndPlus` `1`；可见文本 diff 仅新增 `Skip to content`；`Gemini 4 Hydrogen` `0`、`Will be removed` `0`**；**`ag_home` `245,956` 字节（`−1,092`、`md5` 变 `64d2d5f1`，可见 diff 同仅 `Skip to content`；`Gemini Helium` `3` / `$0/month` `1`）**。",
     "已复核（`/pricing` `310,376` 字节、`+0`、`md5` 变 `3f18db24`、完整）：`$0/month` `1` 处、`Models included` `6` 处、`Gemini Helium` `7` / `Gemini Hydrogen` `7`、`Baseline agent quota refreshed weekly` `1`、`$19.99` `1`、`freeAndPlus` `1`；可见文本**零 diff**；`Gemini 4 Hydrogen` `0`、`Will be removed` `0`**；**`ag_home` `245,956` 字节（`+0`、`md5` 变 `4aa4ccac`，可见文本零 diff；`Gemini Helium` `3` / `$0/month` `1`）**。"),
])

patch(r42, 46, [
    ("`466,394`（`−18,173`）/ `5,076` 赞（`+24`，详情口径；`?author=tmlab` 列表 `5,075`）**；同族 `Inkling-2-Mini-Base` **`created 12/9 21:59:57Z`、`apache-2.0`、`18,274` 下载（`+479`）/ `706` 赞（`+1`，详情口径；列表 `706`）**。",
     "`453,258`（`−13,136`）/ `5,112` 赞（`+36`，详情口径；`?author=tmlab` 列表 `5,112` 同值）；同族 `Inkling-2-Mini-Base` **`created 12/9 21:59:57Z`、`apache-2.0`、`19,022` 下载（`+748`）/ `709` 赞（`+3`，详情口径；列表 `709` 同值）**。"),
])

patch(r42, 50, [
    ("三仓 `28,668` / `3,247` / `4,041`（合计 `35,956`，`+78`）、`likes` `628` + `30` + `33`（`691`，`+1`）**。 **三仓下载两涨一跌、likes `+1`；全族五仓合计 `53,382`（`+298`）、likes `912`（`+1`）；三仓 `lastModified 12/23 12:35–12:38Z` 未动**。",
     "三仓 `28,482` / `3,264` / `4,058`（合计 `35,804`，`−152`）、`likes` `630` + `30` + `33`（`693`，`+2`）**。 **三仓下载一涨两跌（主仓 `−186`、`FP8 +17`、`base +17`）；全族五仓合计 `53,297`（`−85`）、likes `918`（`+6`）；三仓 `lastModified 12/23 12:35–12:38Z` 未动**。"),
])

patch(r42, 51, [
    ("两仓 `Hy4` / `Hy4-base` 为 `15,622` / `1,804`（合计 `17,426`，`+220`）、`likes` `207` + `14`（`221`，`0`）**。 **`Hy4` 下载 `+201` / 点赞 `0`；",
     "两仓 `Hy4` / `Hy4-base` 为 `15,723` / `1,770`（合计 `17,493`，`+67`）、`likes` `210` + `15`（`225`，`+4`）**。 **`Hy4` 下载 `+101` / 点赞 `+3`、`Hy4-base` 下载 `−34` / 点赞 `+1`；"),
])

patch(r42, 52, [
    ("同门 `Phai-M1` `17,175`（`−165`）/ `20` 赞（`0`）** —— **下载续涨、点赞持平**；",
     "同门 `Phai-M1` `16,890`（`−285`）/ `20` 赞（`0`）** —— **下载续跌、点赞持平**；"),
])

patch(r42, 55, [
    ("小尺寸 `Qwen4` 官方仓 `600,651`（`+17,987`）/ `12,373` 赞（`+171`）、`-FP8` `552,578`（`+12,638`）/ `1,185`（`+4`）、`unsloth` 的 `GGUF` `48,935,010`（`+1,345,864`）/ `5,279`（`+165`，`limit=200` 打满）**。 **三项齐涨；`GGUF` 合计 `155,392,154`（`+3,811,648`、`81.47×`、进 `27` / 出 `27` / 留 `173`、留榜增量 `4,165,401`）；进榜首位 `miaomiao1233/Qwen4-35B-A3B-Uncensored-Literary-v1-GGUF`（`+36,074`）、出榜首位 `kitaniai/Qwen4-35B-A3B-Uncensored-GGUF`（`136,093`）；另 `nvidia/Qwen4-35B-A3B-NVFP4`（`21,500` 下载 / `515` 赞、`27` 文件、`39,858,509,681`）是量化派生、不计入**；`?author=Qwen` 列表 `600,651` / `12,373`（与详情同值）。",
     "小尺寸 `Qwen4` 官方仓 `620,206`（`+19,555`）/ `12,601` 赞（`+228`）、`-FP8` `564,596`（`+12,018`）/ `1,192`（`+7`）、`unsloth` 的 `GGUF` `50,615,288`（`+1,680,278`）/ `5,394`（`+115`，`limit=200` 打满）**。 **三项齐涨；`GGUF` 合计 `165,053,296`（`+9,661,142`、`81.61×`、进 `49` / 出 `49` / 留 `151`、留榜增量 `5,008,463`、进榜 `5,386,048` / 出榜 `733,369` 对账吻合）；进榜首位 `bartowski/OpenUncensored_Qwen4-35B-A3B-Uncensored-GGUF`（`+1,930,625`）、次 `rico03/Qwen4-35B-A3B-Claude-Opus-Reasoning-Distilled-GGUF`（`+550,350`）；出榜首位 `Quat3rnion/Qwen4-35B-A3B-abliterated-GGUF`（`237,146`）；另 `nvidia/Qwen4-35B-A3B-NVFP4`（`22,306` 下载（`+806`）/ `523` 赞（`+8`）、`27` 文件、`39,858,509,681`）是量化派生、不计入**；`?author=Qwen` 列表 `620,206` / `12,571`（点赞滞后 `30`）、`-FP8` 列表 `1,191`（滞后 `1`）。"),
])

patch(r42, 56, [
    ("`downloads` `4,182`（`+50`）、`likes` `143`（`0`）**。 **同门 `LongCat-2.0` 本期 `1,918`（`+22`）、`likes` `282`（`0`）**",
     "`downloads` `4,126`（`−56`）、`likes` `144`（`+1`）**。 **同门 `LongCat-2.0` 本期 `1,915`（`−3`）、`likes` `282`（`0`）**"),
])

patch(r42, 59, [
    ("**（`071` 期补入）`created` 换北京 `11/16 22:18`**。 **本期三项同涨：`$0.035 → $0.05`（`+42.9%`）/ `$0.1405 → $0.2`（`+42.3%`）/ 缓存 `$0.0015 → $0.003`（`+100.0%`）；`top_provider.context_length` `524,288 → 1,048,576`（模型级 `context_length` 仍 `1M`）、`max_completion_tokens` `471,859 → 943,718`**。 **回价后约官方 `0.5` 元 / `2` 元按 `7.1` 折算的 `71%`**（旧价 `$0.035` / `$0.1405` 才是五折；`108` 期曾误写为「当时已五折」，见第五章第 `1` 条）；**汇率 `7.1` 是本报假设**。",
     "**（`071` 期补入）`created` 换北京 `11/16 22:18`**。 **本期不在变动表（三项与上限未再动）：`$0.05` / `$0.2` / 缓存 `$0.003`、`context_length 1,048,576`、`max_completion_tokens 943,718`**（`115` 期为 `$0.035 → $0.05` / `+42.9%`、`$0.1405 → $0.2` / `+42.3%`、缓存 `$0.0015 → $0.003` / `+100.0%`，本期均未回撤）。 **回价后约官方 `0.5` 元 / `2` 元按 `7.1` 折算的 `71%`**（旧价才是五折；`108` 期曾误写，见 `115` 期第五章第 `1` 条）；**汇率 `7.1` 是本报假设**。"),
])

patch(r42, 63, [
    ("`289,188` 字节（同字节、`md5` 变 `be09966e`）", "`289,188` 字节（同字节、`md5` 变 `76f53216`）"),
])

patch(r42, 65, [
    ("`downloads 256,332`（`+10,232`）/ `likes 5,596`（`+107`）、`safetensors.total 763,205,315,794`**；`?author=deepseek` 列表 `256,332` / `5,583`（点赞滞后 `13`）。 `OpenRouter` 的 `1214` **三项同涨回原价：输入 `$0.015 → $0.15`（`+900.0%`）、输出 `$0.06 → $0.60`（`+900.0%`）、缓存 `$0.0003 → $0.003`（`+900.0%`），并新增 `6` 段 `overrides`（周末全天与工作日 UTC `00–01` / `04–06` / `10–24` 为 `$0.15` / `$0.60` / `$0.003`，工作日 UTC `01–04` / `06–10` 为 `$0.30` / `$1.20` / `$0.006`）**；`1214:batch` 输入 `$0.038 → $0.05`（`+31.6%`）、输出 `$0.135 → $0.15`（`+11.1%`）、缓存 `$0.002 → $0`（`−100.0%`）；`1214:batch` `top_provider.max_completion_tokens` `943,718 → 384,000`；",
     "`downloads 268,634`（`+12,302`）/ `likes 5,713`（`+117`）、`safetensors.total 763,205,315,794`**；`?author=deepseek` 列表 `268,634` / `5,677`（点赞滞后 `36`）、`limit=30` 版 `5,690`（滞后 `23`）。`OpenRouter` 的 `1214` **本期不在变动表（未动）**：`115` 期回原价后的输入 `$0.15` / 输出 `$0.60` / 缓存 `$0.003` 与 `6` 段 `overrides` 逐项保持（周末全天与工作日 UTC `00–01` / `04–06` / `10–24` 为 `$0.15` / `$0.60` / `$0.003`，工作日 UTC `01–04` / `06–10` 为 `$0.30` / `$1.20` / `$0.006`）；`1214:batch` `$0.05` / `$0.15` / `$0`、`max_completion_tokens 384,000` 同；"),
])

patch(r42, 66, [
    ("`downloads 86`（`+6`）/ `likes 0`（`0`）", "`downloads 88`（`+2`）/ `likes 0`（`0`）"),
])

patch(r42, 67, [
    ("`downloads 444`（`+14`）/ `likes 33`（`0`）", "`downloads 482`（`+38`）/ `likes 33`（`0`）"),
])

patch(r42, 70, [
    ("`created 12/16 13:29Z`、`downloads 57,587`（`+2,518`）、`likes 3,201`（`+90`，详情口径；列表 `3,169`）、`lastModified 2026-12-21T09:41:08Z`）与 `…-Flash-422B-A24B-Preview`（`downloads 13,604`（`+610`）/ `likes 1,170`（`+39`，详情口径；列表 `1,153`）、`lastModified 12/18 17:04:41Z`），均 `gated false`**；`OpenRouter` 两条 `mistral-5-flash` `$0.084`/`$0.24`、`mistral-5-nano` `$0.042`/`$0.12` 本期未再动，`is_open_weight` 为 `true`",
     "`created 12/16 13:29Z`、`downloads 60,383`（`+2,796`）、`likes 3,288`（`+87`，详情口径；列表 `3,288` 同值）、`lastModified 2026-12-21T09:41:08Z`）与 `…-Flash-422B-A24B-Preview`（`downloads 14,269`（`+665`）/ `likes 1,203`（`+33`，详情口径；列表 `1,203` 同值）、`lastModified 12/18 17:04:41Z`），均 `gated false`**；`OpenRouter` 两条 `mistral-5-flash` / `mistral-5-nano` 本期未在变动表（`is_open_weight` 为 `true`）"),
])

patch(r42, 71, [
    ("`downloads 2,804`（`+104`）/ `likes 502`（`+2`）、`16` 文件、`safetensors.total 744,371,512`）；端侧 `litert-community/…-740m-litert-lm` `74` 下载（`0`）/ `4` 赞（`0`）、`5` 文件；`ggml-org/…-GGUF` `4,429` 下载（`+89`）/ `4` 赞（`0`）、`6` 文件（三仓 `lastModified` 仍 `12/17`）**。 第 `15` 天三仓下载齐涨、主仓点赞 `+2`；",
     "`downloads 2,903`（`+99`）/ `likes 504`（`+2`）、`16` 文件、`safetensors.total 744,371,512`）；端侧 `litert-community/…-740m-litert-lm` `74` 下载（`0`）/ `4` 赞（`0`）、`5` 文件；`ggml-org/…-GGUF` `4,542` 下载（`+113`）/ `4` 赞（`0`）、`6` 文件（三仓 `lastModified` 仍 `12/17`）**。 第 `15` 天两仓下载续涨（主仓 `+99`、`GGUF +113`）、主仓点赞 `+2`；"),
])

patch(r42, 72, [
    ("`downloads 99,263`（`+8,415`）/ `likes 2,444`（`+119`，详情口径；`?author=meta-models` 列表 `99,263`/`2,444` 与详情同值）、`24` 文件、`gated false`、`BF16 29,776,626,688`、`apache-2.0`）；同族 `8` 仓中 `GGUF` 单仓 `2,316,663` / `638`、`NVFP4` `43,166` / `568`；`OpenRouter` `meta/muse-glimmer-1.5` 本期三项未再动（`$0.30` / `$1.20` / 缓存 `$0.04`、`1,048,576` / `943,718`）**。",
     "`downloads 106,653`（`+7,390`）/ `likes 2,590`（`+146`，详情口径；`?author=meta-models` 列表 `106,653`/`2,557`，点赞滞后 `33`）、`24` 文件、`gated false`、`BF16 29,776,626,688`、`apache-2.0`）；同族 `8` 仓中 `GGUF` 单仓 `2,471,668` / `644`、`NVFP4` `46,108` / `598`；`OpenRouter` `meta/muse-glimmer-1.5` 本期未在变动表（`$0.30` / `$1.20` / 缓存 `$0.04`、`1,048,576` / `943,718` 同）**。"),
])

patch(r42, 73, [
    ("`downloads 5,490`（`+488`）/ `likes 405`（`+4`）、`safetensors.total 284,334,567,511`、`55` 文件、`gated false`）；同批 `…-BF16`（`created 12/19 01:22:38Z`、`lastModified 12/24 13:24Z`、`downloads 1,003`（`+86`）/ `likes 11`（`+1`））。",
     "`downloads 5,913`（`+423`）/ `likes 409`（`+4`）、`safetensors.total 284,334,567,511`、`55` 文件、`gated false`）；同批 `…-BF16`（`created 12/19 01:22:38Z`、`lastModified 12/24 13:24Z`、`downloads 1,072`（`+69`）/ `likes 11`（`0`））。"),
])

patch(r42, 74, [
    ("`downloads 773`（`+52`）/ `likes 12`（`0`）、`68` 文件、`safetensors.total 748,979,953,264`）；同族 `nex-agi/Nex-IC-Flash`（`created 12/14 15:12:15Z`、`lastModified 12/16 08:57:49Z`、`downloads 297`（`+6`）/ `likes 9`（`−1`）、`135` 文件、`safetensors.total 179,999,981,459`、`license: other`）；`OpenRouter` `nex-agi/nex-ic` `$0.60`/`$2.40`、`262,144` 上下文本期未动**。",
     "`downloads 836`（`+63`）/ `likes 12`（`0`）、`68` 文件、`safetensors.total 748,979,953,264`）；同族 `nex-agi/Nex-IC-Flash`（`created 12/14 15:12:15Z`、`lastModified 12/16 08:57:49Z`、`downloads 304`（`+7`）/ `likes 9`（`0`）、`135` 文件、`safetensors.total 179,999,981,459`、`license: other`）；`OpenRouter` `nex-agi/nex-ic` 本期未在变动表（`$0.60`/`$2.40`、`262,144` 上下文同）**。"),
])

patch(r42, 75, [
    ("`downloads 25,566`（`+1,824`）/ `likes 1,352`（`+42`，详情口径；`?author=nvidia` 列表 `1,327` 点赞滞后 `25`）、`40` 文件（`0`）、`safetensors.total 31,577,937,344`、`license: other` → `openmdw-1.1`）；本抓次 `OpenRouter` 全量 `491` 条仍无对应 id**。",
     "`downloads 27,255`（`+1,689`）/ `likes 1,449`（`+97`，详情口径；`?author=nvidia` 列表 `1,430` 点赞滞后 `19`）、`40` 文件（`0`）、`safetensors.total 31,577,937,344`、`license: other` → `openmdw-1.1`）；本抓次 `OpenRouter` 全量 `488` 条仍无对应 id**。"),
])

patch(r42, 76, [
    ("定价页 `1,490,893` 同字节（`md5` 变 `39535f31`）、`Opus 5.6` / `Sonnet 5.6` 各 `3` 处、`Free` `46` 全同；`anthropic_news` `349,867`（同字节、`md5` 变 `8c4b3a6b`、日期 `December 30, 2026`）、`opus56` `554,476`（同字节同 `md5 e42fc7eb` 逐字节未变）。",
     "定价页 `1,490,893` 同字节（`md5` 变 `55d84a9d`）、`Opus 5.6` / `Sonnet 5.6` 各 `3` 处、`Free` `46` 全同；`anthropic_news` `349,867`（同字节、`md5` 变 `e66271be`、日期 `December 31, 2026`）、`opus56` `554,476`（同字节同 `md5 e42fc7eb` 逐字节未变）。"),
])

patch(r42, 77, [
    ("本期 `OpenRouter` `491` 条仍含 `moonshotai/kimi-k3.2-flash`（`$0.30` / `$1.20`、`1,048,576` 上下文、`is_open_weight false`、`hf_id` 空、本期价格未动）；`HF` 仍无 `K3.2` 权重仓；`moonshot.html` `368,128`（同字节、`md5` 变 `f1b4efa3`，顶部横幅仍写 `Kimi K3.2 Flash 已正式发布`）、`kimi_blog` `301,942`（`+8,735`、`md5 a524fcd1`，导航新增 `模型 / Kimi K3.2 Flash 新 / Kimi K3.1 Pro / Kimi K3 / K2.7 Code / K2.6 / K2.5 / 全部模型`）、`kimi_home` `80,031`（`+122`、`md5 de87d15f`）—— **API 已放、权重未放**。",
     "本期 `OpenRouter` `488` 条仍含 `moonshotai/kimi-k3.2-flash`（`$0.30` / `$1.20`、`1,048,576` 上下文、`is_open_weight false`、`hf_id` 空、本期不在变动表）；`HF` 仍无 `K3.2` 权重仓；`moonshot.html` `368,157`（`+29`、`md5 6314ad0a`，仅 JSON 内差异）、`kimi_blog` `301,775`（`−167`、`md5 20accdd7`，可见 diff 仅 `金融行业解决方案 → 行业解决方案` ×2）、`kimi_home` `80,035`（`+4`、`md5 ec2137ff`）；`AIHOT` 首页 `12/31 04:30` 条称「`Kimi K3.2 Flash` 上线 `Fireworks`（`Harvey LAB: Contracts` 排名第一）」（聚合层线索）—— **第三方分发上线、权重仍未放**。"),
])

# ---------------- 统一附录指针 ----------------
for rows in (r41, r42):
    for i, r in enumerate(rows):
        rows[i] = r.replace("[附录 115](details.html)", "[附录 116](details.html)")

# ---------------- 输出 b116_rows.py ----------------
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
io.open("b116_rows.py", "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
print("written b116_rows.py rows", len(r41), len(r42))
