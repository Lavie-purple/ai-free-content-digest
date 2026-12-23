# -*- coding: utf-8 -*-
"""108 期正文前部：HEADER / SUMMARY / CH1 / CH2 / CH3。"""

HEADER = """# AI 免费内容与权益速递 · 第 108 期

**2026-12-23（周三）· 本期是「`OpenRouter` 全量 `488 → 488`（进 `4` / 出 `4`）：三条 `:batch`（`claude-opus-5.6:batch` / `claude-sonnet-5.6:batch` / `gemini-nano-banana-3:batch`，`:batch 91 → 94`）＋ 免费池首次「一进一出」（进 `particle-ai/particle-1:free`、出 `scaledown/toolcall-fast:free`，`:free 14` / 零价 `18` 都不变）；同抓次 `13` 行 `pricing` 变动（`12` 行数字 + `1` 行仅字段，`3` 行是 `~` 别名）：`qwen3.5-35b-a3b` 输入 `+130.8%` / 输出 `+33.3%`、`gpt-5.6-sol` 三项 `+10.0%`、`0813` 三项 `−50.0%`、`1214` 缓存 `+33.3%`；`HF` `27` 单位 `+109,891`（`20` 涨 `7` 跌 `0` 平）、`Qwen4` 的 `GGUF` `126,577,729`（`+4,423,706`、`unsloth` `41,164,875`）；新开源四件第 `5` 天：`Muse Glimmer 1.5` `36,579`、`Cascade 3` `11,344`；`AIHOT` `57` 项（`+2`）/ `¥811`（`0`）；`freellm.net` `525/304/31/446`（三格 `+1`）」** —— 窗口 `12/22 16:05 → 12/23 12:40`，整 **`20` 小时 `35` 分**。`OpenRouter` 全量 **`488 → 488`**（进 `4` / 出 `4` / 留 `484`）：`max_price=0 17`、`:free 14`、`prompt=0 18`、`:tee 21` 四格持平、**`:batch 91 → 94`**（`+3`）；`zero diff in/out: ['particle-ai/particle-1:free'] ['scaledown/toolcall-fast:free']`、`free diff in/out` 同 —— **免费池成员首次换人、总数不变**。同抓次 `pricing` 字典 `12` 行动了数字、`1` 行仅字段（`meta/muse-ember` 新增 `input_cache_write` / `web_search`）；另 `10` 处非价格字段（新增 `expiration_date` `4` 条 → `24 → 28`；`is_moderated` `144 → 146`）。`HF` `27` 单位 **`+109,891`**（`20` 涨 `7` 跌 `0` 平，`likes +343`）；`Qwen4` `GGUF` **`126,577,729`**（`+4,423,706`、`200` 条进 `20` / 出 `20` / 留 `180`）、`unsloth` **`41,164,875`**（`+1,132,737`）、倍数 `86.5×`；新开源四件第 `5` 天：`Muse-Glimmer-1.5-30B` `36,579`（同族 `8` 仓 `1,413,279`）、`INTELLECT-4` `1,636`、`Nex-IC` `314`、`Cascade 3` `11,344`；**`nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B` 三仓首见**（`4.2` 补入）；**`火山引擎` `Seedance 2.6 flash` 限时 `8` 折**（`4.1` 补入，个人档至 `1/14`、企业档至 `1/31`）；`AIHOT` **`57` 项（`+2`）/ `¥811`（`0`）**，集合 `2` 进 `0` 出、核实日 `12/23` `43` 张；`freellm.net` **`525/304/31/446`**（三格各 `+1`、`Providers` 平）；`OpenAI` `Skydive` 第 `4` 天条款未改（帮助页 `−14,080`、促销页 `−14,103` 只改相对时间）；`Kimi K3.2 Flash` 文档卡 `/docs/guide/kimi-k3-2-flash-quickstart` 上线，`OpenRouter` `488` 条与 `HF` 仍无它。

**主题：AI 免费内容发布 · 免费内容（生成/分发）· 免费额度**

> 扫描截止 **2026-12-23 12:40（GMT+8）**，**窗口 = `107` 截止 `12/22 16:05` → 本期截止**，整 **`20` 小时 `35` 分**（跨北京日期 `12/22 → 12/23`、美西 `12/22 00:05 → 12/22 20:40 PST` 同日）。
> ⚠️ **时区**：起于北京 `12/22 16:05` ＝ 美西 `12/22 00:05 PST`；止于北京 `12/23 12:40` ＝ 美西 `12/22 20:40 PST`（冬令时 `PST`，`UTC−8`）。**本期时点判断**：`OpenRouter` 四条新行的 `created` 全部**早于窗口**（`claude-opus-5.6:batch` / `claude-sonnet-5.6:batch` 为 `2026-12-21 18:22 UTC`、`gemini-nano-banana-3:batch` 为 `2026-12-08 17:02 UTC`、`particle-ai/particle-1:free` 为 `2026-10-28 17:18 UTC`）—— **`created` 是模型创建时点、不是上架时点**（避坑 `66`），只能写「本抓次新增价点」；窗口内的 `lastModified` / `created`：`PrimeIntellect/INTELLECT-4` 与 `INTELLECT-4-BF16` `2026-12-22 17:26–17:27Z`（北京 `12/23 01:26–01:27`）、`nvidia/Nemotron-Labs-Cascade-3-30B-A3B` `2026-12-22 09:20:19Z`（北京 `12/22 17:20`）、`nvidia/…Dory2.0-4B-GGUF` 的 `created 2026-12-22 16:14:25Z`（北京 `12/23 00:14`）与三仓 `lastModified 12/22 17:51–17:52Z`（北京 `12/23 01:51–01:52`）；`火山引擎` `Seedance 2.6 flash` 活动起点 `2026-12-22 21:00`（北京）与页时间戳 `2026.12.22 21:12:40`；`AIHOT` 页 `dateModified 2026-12-23T02:53:16.325Z`（北京 `12/23 10:53`）→ 窗口内。
> ⚠️ **本期实抓规模**：清单 **`233` 个端点（`107` `231`，`+2`：`anthropic_opus56.html`、`or_free108.json`）**；分组 `or 18` / `hf 77` / 站点 `138`；状态码：`200` `198` 次 / `000` `19` 次（**`17` 个文件**，`mistral_news` 与 `xai_news` 各重复 `1` 次）/ `404` `11` / `403` `3` / `412` `1` / `301` `1`。**终态：`18` 个 `0` 字节文件（全在站点侧；`HF` `0` 个、`77` 个端点全 `200`）**：`aa_home`、`cognition_blog`、`gblog_ai`、`grok_pricing`、`hn_front`、`lmarena`、`meta_ai_blog`、`meta_blog`、`mistral_news`（`×2`）、`openai_chatgpt_pricing`（`301`）、`papers_hf`、`perplexity_blog`、`runway_news`（`×2`）、`windsurf_pricing`（`×2`）、`xai_news`。**恢复 `200` 三个**：`ag_home`（`244,683`）、`deepmind_blog`（`192,471`）、`runway_news3`（`833,852`）；`devin_pricing` 由 `000` 变 **`404`**（响应体 `504,329`）；**本期无新归零**。`anthropic_opus56.html` 本次取到完整响应 `552,265`（`107` 期 `552,046`）。
> 与 001–107 期的关系：**只做增量与纠错，不重复已固化内容**。**本期纠错 4 条（第五章）**、**补入避坑 4 条：463–466**。**日期一律按原文写 `12/22` / `12/23`，不按刊期写。**
> ⚠️ **第 `108` 期**：十节结构不动；**`4.1` 补入 `1` 行（`74 → 75`：`火山引擎` `Seedance 2.6 flash` 限时 `8` 折）**；**`4.2` 补入 `1` 行（`77 → 78`：`NVIDIA` `Nemotron-Labs-Dory2.0-4B`）**；总账 `219 → 220` 条、`deadlines.csv` `293 → 295` 条；`4.2` 行数变 `78`、其余未在 `4.2` 列出的常驻权益仍 `142` 条。

---

"""

SUMMARY = """## 摘要（3 秒版）

- **本期头条（`OpenRouter` 全量 `488 → 488`，进 `4` / 出 `4` / 留 `484`；`:batch 91 → 94`）**：进 `3` 条 `:batch` —— `anthropic/claude-opus-5.6:batch`（`$2` / `$10`，主线 `$4` / `$20` 的 `50%`；缓存读 `$0.10` / 写 `$2.50` / `1h $4`、`web_search $0.01`、`1M` 上下文、`128K` 最大输出、`is_moderated true`）、`anthropic/claude-sonnet-5.6:batch`（`$1` / `$5`，缓存读 `$0.05` / 写 `$1.25` / `1h $2`）、`google/gemini-nano-banana-3:batch`（`$0.75` / `$3.75`，主线 `$1.50` / `$7.50` 的 `50%`，`image_output $0.015`、`web_search $0.014`、`131,072` / `65,536`、`text+image→text+image`）—— **三条 `created` 与各自主线同秒**；另进 `particle-ai/particle-1:free`（`$0` / `$0`、`1,048,576` 上下文、`943,718` 最大输出、`text+image→text`、`supported_parameters` `21` 项、`is_moderated false`）。出 `4`：`inclusionai/ling-3.0-flash`（`$0.021` / `$0.063`）、`nousresearch/hermes-4-405b`（`$1` / `$3`）、`nvidia/nemotron-3-nano-30b-a3b`（`$0.06` / `$0.24`）、`scaledown/toolcall-fast:free`。**免费池首次「一进一出」**：`zero diff in/out` 与 `free diff in/out` 都是进 `particle-1:free`、出 `toolcall-fast:free`，总数 **`17 / 14 / 18`** 三格不变；同门 `scaledown/toolcall:free` 仍在池（`1M` 上下文）。五格 **`17 / 14 / 18 / 94 / 21`**，只有 `:batch +3`；`:tee` 持平 `21`。`max_price=0` 同抓次取两次（`or_free.json` / `or_free108.json`）**`md5` 同值**。
- **本期第二条（同抓次 `12` 行 `pricing` 数字变动 + `1` 行仅字段；另 `10` 处非价格字段）**：`openai/gpt-5.6-sol` 输入 `$5 → $5.50`、输出 `$30 → $33`、缓存读 `$0.5 → $0.55`、写 `$6.25 → $6.875`、`overrides` 同 `+10.0%`；`qwen/qwen3.5-35b-a3b` 输入 `$0.065 → $0.15`（`+130.8%`）、输出 `$0.75 → $1.00`（`+33.3%`）、缓存 `$0.0325 → $0.05`（`+53.8%`）；`z-ai/glm-5.3-flash` 与别名 `~z-ai/glm-flash-latest` 输入 `−31.8%` / 输出 `−58.3%` / 缓存 `−25.0%`；`deepseek/deepseek-v4-pro-0813` 与别名 `~deepseek/deepseek-pro-latest` 三项各 `−50.0%`（**回吐 `107` 期 `+100.0%`**）；`deepseek/deepseek-v4.1-flash-1214` 与别名 `~deepseek/deepseek-flash-latest` 缓存读 `$0.009 → $0.012`（`+33.3%`），输入 `$0.034` / 输出 `$0.46` 未动；`1214:batch` 输入 `−13.3%`、输出 `−18.1%`；`google/gemma-4-26b-a4b-it` 三项各 `−15.0%`；`amazon/ergo-1.0:batch` `+12.0%` / `+8.6%`；`qwen/qwen3-next-80b-a3b-instruct` 输入 `−10.0%`、`input_cache_read` `$0.07` 被删；`meta/muse-ember` **行内无数字变动**、新增 `input_cache_write $0.125` 与 `web_search $0.0025`。**`13` 行里 `3` 行是 `~` 别名 → 独立 `10` 条**（`9` 条数字 + `1` 条仅字段）。非价格字段 `10` 处：`expiration_date` 新增 `4` 条（`fireworks/ember-1` `2027-01-19`、`qwen/qwen3.8-2.4t-a95b` `2027-01-19`、`z-ai/glm-5.3:free` 与 `~z-ai/glm-latest:free` 各 `2027-01-07`）→ 全量 `24 → 28`；`is_moderated` `144 → 146`；`muse-ember` 输出上限 `524,288 → 943,718`、`is_moderated false → true`；`gpt-5.6-sol` `is_moderated true → false`；`qwen3-next-80b-a3b-instruct` 输出上限 `235,929 → 16,384`；`qwen3.5-35b-a3b` `131,072 → 235,929`；`qwen3.8-27b:tee` `65,536 → 235,929`。
- **本期第三条（`HF` 回补第 `11` 期：`27` 单位 `+109,891`、`20` 涨 `7` 跌 `0` 平）**：`4,444,056 → 4,553,947`、likes `35,391 → 35,734`（`+343`；`11` 涨 `16` 平 `0` 跌）。增量前三：`Ternary-Bonsai-2.5-27B-GGUF` `+38,770`、`Qwen4-35B-A3B` `+19,884`、`MiniCPM5-15B-A2.5B-GGUF` `+19,299`；**跌幅最大仍是 `Inkling-2-Mini` `−3,520`**（`568,938 → 565,418`），另 `Hy4-flash-FP8` `−88`、`Hy4-base` `−76`、`Xing4.1` `−73`、`LongCat-2.5` `−47`、`Hy4-flash-base` `−37`、`ERNIE-Base` `−5`；`Hy4-flash` 由 `−478` 转涨 `+45`。点赞 `11` 涨（`Qwen4 +176`、`Inkling-2-Mini +49`、`Kimi-K3.1 +46`、`Unlimited-SVG +34`、`Ergo +27`）、`16` 平、`0` 跌。`Qwen4` 的 `GGUF` **`126,577,729`**（**`+4,423,706`**，反跌回升）、`unsloth` **`41,164,875`**（`+1,132,737`）、倍数 `87.8× → 86.5×`；`200` 条进 `20` / 出 `20` / 留 `180`。
- **本期第四条（新开源四件第 `5` 天 + `Dory2.0` 首见 + 窗口内两件）**：`meta-models/Muse-Glimmer-1.5-30B` `24,309 → 36,579`（`+12,270`）/ `1,370 → 1,528` 赞（`+158`），同族 `GGUF` `1,193,847`（`+259,705`）/ `377`、`8` 仓合计 `1,413,279`、`GGUF ÷ 主仓 ≈ 32.6×`；`PrimeIntellect/INTELLECT-4` `1,099 → 1,636`（`+537`）/ `171 → 210` 赞（`+39`），`INTELLECT-4-BF16` `269`（`+77`）/ `5`（`+1`），两仓 `lastModified 12/22 17:26–17:27Z`（**窗口内**）；`nex-agi/Nex-IC` `210 → 314`（`+104`）/ `11`（`+1`）、`Nex-IC-Flash` `140`（`+33`）/ `10`；`nvidia/Nemotron-Labs-Cascade-3-30B-A3B` `7,907 → 11,344`（`+3,437`）/ `765 → 860` 赞（`+95`），`lastModified 12/22 09:20:19Z`（**窗口内**）。**首见**：`nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B` 三仓（`BF16` `created 12/20 00:56Z` `2`/`33`；`NVFP4` `12/20 00:57Z` `2`/`10`；`GGUF` `12/22 16:14Z` 窗口内 `0`/`21`；`license: other`）→ `4.2` 补入。**窗口内**：`火山引擎` `Seedance 2.6 flash` 限时 `8` 折（`480p` 最低约 `0.24` 元/秒；企业 `12/22 21:00 → 2027-01-31 24:00`、个人至 `2027-01-14 24:00`，UTC+8；页 `1,995,724`、`+18,556`）→ `4.1` 补入；`Kimi K3.2 Flash` 文档卡（`/docs/guide/kimi-k3-2-flash-quickstart`）上线、`moonshot.html` `+1,228`，**API 与权重仍未放**（`OpenRouter` `488` 条与 `HF` 均 `0` 命中）。
- **本期第五条（`AIHOT` `57` 项（`+2`）/ `¥811`（`0`）；`freellm` `525/304/31/446` 三格 `+1`）**：`AIHOT` `190,528 → 194,569`（`+4,041`）、`Offer` 集合 `2` 进 `0` 出（`中国电信星辰免费领 1 亿 Token`、`模思 MOSS-MOVA-1.1 视频生成限时免费`）、`dateModified 2026-12-23T02:53:16.325Z`；核实日 `12/23` `43` 张、`12/22` `5` 张、`12/21` `1` 张、`12/16` `2`、`12/9` `2`、`12/12` / `12/11` / `12/5` / `12/3` 各 `1`；逐卡 `12/22 → 12/23` `41` 张、`12/21 → 12/22` `3` 张、`12/11 → 12/23` `1` 张、未动 `10` 张。`freellm.net` `153,095 → 153,205`（`+110`）：`525 / 304 / 31 / 446`（`+1 / +1 / 0 / +1`）。`Runway` `1,351,709`（`−458`、可见文本 diff 为空、`Kling` `18` / `Kling 4.0` `5`）；`Runware` `881,811`（`−340`、`Showing 1 to 50 of 459 → 460 priced models`、`pruna` `23 → 17`、`klingai` `17 → 17`）；`fal` `531,348`（`−523`、可见文本 diff 仅 `Get in touch → Contact Support`、`250` 段领取日 `12/21` 已过第 `2` 天）；`OpenCode` `136,109`（**字节与 `md5` 全同**、免费 `11` 个 id 不变）；`Qoder` 到期第 `10` 天（`.com` `300,381`、`.cn` `290,660`）；`Antigravity` `/pricing` 第 `9` 期 `200`（`344,795`、`−324`、`ag_home` 恢复 `200` `244,683`）；`Astra` 第 `12` 天 `Free` 仍 `0`（`583,599`）；`Devin` `744,660`（`+52,442`）、`pricing 404` 第 `13` 期；`MiniMax M4` 第 `19` 天官方仓仍无、第三方 `5` 仓 `5,544`（`+156`）；`AutoClaw` `M11W8` 第 `9` 天 / `M11W9` 第 `7` 天 `404`。
- **本期第六条（`OpenAI Skydive` 第 `4` 天条款未改；`OpenAI` 12/22 三条新卡未进免费档）**：帮助中心 `Using Skydive on Mac and Windows` `128,829 → 114,749`（`−14,080`）、`Skydive holiday promo` `89,685 → 75,582`（`−14,103`），两页可见文本 diff 只 `Updated: 2 days ago → 3 days ago`；`January 2, 2027`（促销页 `4` 处 / 帮助页 `2` 处）、`one hour each week` `2` 处、`10 a.m. PT` `4` 处、`automatically` `2` 处、`need to sign up` `2` 处、`60 minutes` `2` 处逐项同值。`openai.com/pricing` `864,325`（`+2,109`、`Free 2` / `Skydive 2` / `free 9` 不变）；`Skydive` 产品页 `430,237`（`+1,977`、`Skydive 144`、`December 14` `4`、`Windows` `4`）；`Astra` 发布页 `583,599`（`+2,103`、`Free` / `free` `0`、`Skydive` `0`、`Plus 4`、`Pro 33`）。`OpenAI` 新闻列表 `360,942`（`+2,122`）新增 `Dec 22, 2026` 三条（`ChatGPT for Financial Services`、`An update on OpenAI's approach to safety cases`、`Opening an OpenAI Office in Canada`）；`Anthropic` 定价页 `1,490,893`（**同字节、`md5` 变**）、`Opus 5.6` / `Sonnet 5.6` 各 `3` 处、`Free` `46` / `free` `10` 全同；`anthropic_news` `349,956`（`+48`，可见文本只 `December 22, 2026 → December 23, 2026`）。

---

"""

CH1 = """## 一、AI 免费内容发布（分发入口线）

### 1. 🟢 `OpenRouter` 全量 `488 → 488`（进 `4` / 出 `4` / 留 `484`）：三条 `:batch`（`91 → 94`）＋ 免费池首次「一进一出」

**一手**：`openrouter.ai/api/v1/models` 全量 `488` 条（`id` 已落盘）＋ `?max_price=0`（`17` 条，同抓次取两次 `md5` 同值）＋ `:free`（`14` 条）/ `:batch`（`94` 条）/ `:tee`（`21` 条）；`prompt=0` 从全量 `pricing` 实算 `18` 条（含 `openrouter/free`）；全量与 `107` 期 `488` 条逐 `id` 比对。

| 口径 | `107` | `108` | 变化 |
| --- | --- | --- | --- |
| 全量 | `488` | **`488`** | `0`（进 `4` / 出 `4` / 留 `484`） |
| `max_price=0` | `17` | `17` | `0`（`lyria` 三条按次仍含在内） |
| `:free` | `14` | `14` | `0`（**一进一出**） |
| `prompt=0`（实算） | `18` | `18` | `0`（一进一出） |
| `:batch` | `91` | **`94`** | **`+3`** |
| `:tee` | `21` | `21` | `0` |

**第一件：进 `4`、出 `4`，免费池首次「一进一出」。** 进：`anthropic/claude-opus-5.6:batch`、`anthropic/claude-sonnet-5.6:batch`、`google/gemini-nano-banana-3:batch` 与 `particle-ai/particle-1:free`；出：`inclusionai/ling-3.0-flash`、`nousresearch/hermes-4-405b`、`nvidia/nemotron-3-nano-30b-a3b` 与 `scaledown/toolcall-fast:free`。**零价 `18` 个与 `:free 14` 个此前连续多期「逐条不变」，本期首次同进同出**（`zero diff in/out` 与 `free diff in/out` 都是同一个进、同一个出）：进 `particle-ai/particle-1:free`（`$0` / `$0`、`1,048,576` 上下文、`943,718` 最大输出、`text+image→text`、`supported_parameters` `21` 项、`is_moderated false`），出 `scaledown/toolcall-fast:free`（同门 `scaledown/toolcall:free` 仍在池内、`1,000,000` 上下文）。**两格总数 `14` / `18` 都不变，但成员换了 `1` 个 —— 只看总数会漏掉换人。** `particle-ai/particle-1` 的付费主线同期仍在（`$0.07` / `$0.50`、`1M`），`:free` 行 `created` 与主线同秒（`2026-10-28 17:18 UTC`）。

**第二件：三条 `:batch` 都是主线的五折，不是新模型。** `claude-opus-5.6:batch` `$2` / `$10` 对主线 `$4` / `$20`、`claude-sonnet-5.6:batch` `$1` / `$5` 对 `$2` / `$10`、`gemini-nano-banana-3:batch` `$0.75` / `$3.75` 对 `$1.50` / `$7.50` —— **三条都正好 `50%`**；三条 `created` 与各自主线同秒（`12-21 18:22 UTC`、`12-08 17:02 UTC`），**`created` 不是上架日**（避坑 `66`）。逐条如下（`created` 为 UTC，北京时间 = `+8`）：

| `id` | `name` | `created` | 输入 / 输出（每百万 token） | 上下文 / 最大输出 | 形态 |
| --- | --- | --- | --- | --- | --- |
| `anthropic/claude-opus-5.6:batch` | Anthropic: Claude Opus 5.6 (batch) | `2026-12-21 18:22` | `$2` / `$10`（缓存读 `$0.10`、写 `$2.50`、`1h $4`、`web_search $0.01`） | `1,000,000` / `128,000` | `text+image+file→text`、`is_moderated true` |
| `anthropic/claude-sonnet-5.6:batch` | Anthropic: Claude Sonnet 5.6 (batch) | `2026-12-21 18:22` | `$1` / `$5`（缓存读 `$0.05`、写 `$1.25`、`1h $2`、`web_search $0.01`） | `1,000,000` / `128,000` | `text+image+file→text`、`is_moderated true` |
| `google/gemini-nano-banana-3:batch` | Google: Nano Banana 3 (batch) | `2026-12-08 17:02` | `$0.75` / `$3.75`（`image_output $0.015`、`web_search $0.014`、缓存读 `$0.075`、写 `$0`） | `131,072` / `65,536` | `text+image→text+image`、`is_moderated false` |
| `particle-ai/particle-1:free` | Particle AI: Particle-1 (free) | `2026-10-28 17:18` | `$0` / `$0` | `1,048,576` / `943,718` | `text+image→text`、`supported_parameters` `21` 项 |

**第三件：出榜 `4` 条无一 `:batch`，故 `:batch 91 → 94` 全部来自新进 `3` 条。** 出榜的是三条付费行（`ling-3.0-flash` `$0.021` / `$0.063`、`hermes-4-405b` `$1` / `$3`、`nemotron-3-nano-30b-a3b` `$0.06` / `$0.24`）与一条 `:free`（`toolcall-fast:free`）。**`OpenRouter` 目录的进 / 出只说明此刻在不在目录，不说明模型下架或停服。**

**第四件：四格的差集没变。** `max_price=0 17` ＝ `:free 14` ＋ `lyria` 三条（按次）；`prompt=0 18` ＝ `17` ＋ `openrouter/free`（`107` 期纠错第 `2` 条）；同抓次 `?max_price=0` 取两次（`or_free.json` / `or_free108.json`）**`md5` 同值、逐字节同**（`28,319` 字节）—— **同抓次两次同 `md5` 才能写「读数稳定」**。

**边界**：① `OpenRouter` 目录是平台侧口径、单次快照；② `:free` / 零价 / `max_price=0` / `prompt=0` 四格定义各异，并列时各自给数；③ `:batch` 是路由后缀、三条均为主线的 `50%`；④ `created` 与 `canonical_slug` 不证明上架日；⑤ in/out 只按 `id` 集合比，不按 `name`。

---

### 2. 🟡 同抓次 `13` 行 `pricing` 变动（`12` 行数字 + `1` 行仅字段）+ `10` 处非价格字段：`qwen3.5-35b-a3b` 输入 `+130.8%`、`gpt-5.6-sol` 三项 `+10.0%`

**一手**：同一次 `openrouter.ai/api/v1/models` 全量（`488` 条）与 `107` 期（`488` 条）逐字段比对；`pricing` 字典内数字变动 `12` 行、仅字段 `1` 行（`meta/muse-ember` 新增 `input_cache_write` / `web_search`）；另 `10` 处 `top_provider` 字段变动。**`13` 行里 `3` 行是 `~` 别名 → 独立 `10` 条**（`9` 条数字 + `1` 条仅字段）。

| `id` | 输入 / 百万 | 输出 / 百万 | 变化 |
| --- | --- | --- | --- |
| `openai/gpt-5.6-sol` | `$5 → $5.50` | `$30 → $33` | 三项及 `overrides` 各 **`+10.0%`**（缓存读 `$0.5 → $0.55`、写 `$6.25 → $6.875`） |
| `qwen/qwen3.5-35b-a3b` | `$0.065 → $0.15` | `$0.75 → $1.00` | **`+130.8%`** / `+33.3%`（缓存 `$0.0325 → $0.05`、`+53.8%`） |
| `qwen/qwen3-next-80b-a3b-instruct` | `$0.10 → $0.09` | `$1.10` 未动 | `−10.0%`（`input_cache_read` `$0.07` **被删**） |
| `z-ai/glm-5.3-flash` | `$0.11 → $0.075` | `$0.60 → $0.25` | `−31.8%` / **`−58.3%`**（缓存 `$0.02 → $0.015`、`−25.0%`） |
| `~z-ai/glm-flash-latest` | 同 | 同 | 与 `glm-5.3-flash` 同动（别名） |
| `deepseek/deepseek-v4-pro-0813` | `$1.32 → $0.66` | `$3.96 → $1.98` | 三项各 **`−50.0%`**（缓存 `$0.044 → $0.022`，回吐 `107` 期 `+100.0%`） |
| `~deepseek/deepseek-pro-latest` | 同 | 同 | 与 `0813` 同动（别名） |
| `deepseek/deepseek-v4.1-flash-1214` | `$0.034` 未动 | `$0.46` 未动 | 缓存读 `$0.009 → $0.012`（**`+33.3%`**） |
| `~deepseek/deepseek-flash-latest` | 未动 | 未动 | 缓存读 `+33.3%`（与 `1214` 同动，别名） |
| `deepseek/deepseek-v4.1-flash-1214:batch` | `$0.045 → $0.039` | `$0.182 → $0.149` | `−13.3%` / `−18.1%` |
| `google/gemma-4-26b-a4b-it` | `$0.075 → $0.06375` | `$0.225 → $0.19125` | 三项各 `−15.0%`（缓存 `$0.0375 → $0.031875`） |
| `amazon/ergo-1.0:batch` | `$0.40 → $0.448` | `$1.25 → $1.357` | `+12.0%` / `+8.6%` |
| `meta/muse-ember` | `$0.10` 未动 | `$0.50` 未动 | **仅字段**：新增 `input_cache_write $0.125`、`web_search $0.0025` |

**第一件：`gpt-5.6-sol` 全线 `+10.0%`，含 `overrides` 阶梯。** 输入 `$5 → $5.50`、输出 `$30 → $33`、缓存读 `$0.5 → $0.55`、写 `$6.25 → $6.875`；`overrides` 一档（`min_prompt_tokens 272000`）同步从 `$10` / `$45` / 缓存读 `$1` / 写 `$12.5` 改为 `$11` / `$49.5` / `$1.1` / `$13.75`。**主价与阶梯同幅度，才写「全线」**；同门其他 `gpt-5.6-*`、`gpt-6.2-cyber` 未动。

**第二件：`qwen` 同门两个方向。** `qwen3.5-35b-a3b` 输入 `+130.8%`、输出 `+33.3%`、缓存 `+53.8%`（三项齐涨）；`qwen3-next-80b-a3b-instruct` 输入 `−10.0%` 并删掉 `input_cache_read` 字段、输出 `$1.10` 未动；同门 `qwen3.8-*` 几条只改字段（见第三件）。**同门各价点是独立快照，不合并成「Qwen 全面涨价 / 降价」。**

**第三件：`0813` 回吐、`glm-5.3-flash` 续降、`1214` 缓存回升。** `0813` 与别名三项各 `−50.0%`，正好回到 `106` 期价（`107` 期 `+100.0%` 已回吐）；`glm-5.3-flash` 与别名输入 `−31.8%` / 输出 `−58.3%` / 缓存 `−25.0%`；`1214` 与别名缓存读 `+33.3%`（输入 `$0.034`、输出 `$0.46` 未动）；`1214:batch` 双降；`gemma-4-26b-a4b-it` 三项各 `−15.0%`；`ergo-1.0:batch` 双涨。

**第四件：`10` 处非价格字段单列。** 新增 `expiration_date` `4` 条 —— `fireworks/ember-1` `2027-01-19`、`qwen/qwen3.8-2.4t-a95b` `2027-01-19`、`z-ai/glm-5.3:free` 与 `~z-ai/glm-latest:free` 各 `2027-01-07` → 全量带 `expiration_date` 的条目 **`24 → 28`**；`is_moderated` **`144 → 146`**（新进两条 `Anthropic :batch` 为 `true`，另 `muse-ember` `false → true`、`gpt-5.6-sol` `true → false`）；`max_completion_tokens`：`muse-ember` `524,288 → 943,718`、`qwen3-next-80b-a3b-instruct` `235,929 → 16,384`、`qwen3.5-35b-a3b` `131,072 → 235,929`、`qwen3.8-27b:tee` `65,536 → 235,929`。**这些是目录字段，不进 `4.1`、不写成「免费到期」**（避坑 `458`）—— 尤其两条 `:free` 的 `expiration_date 2027-01-07` 是目录标注、**不是本报告排的截止日**。

**边界**：① 平台价与官方价两条线；② `13` 行里 `3` 行是别名，按独立 `id` 为 `10` 条；③ `pricing` 数字与键新增分列；非 `pricing` 字段再单列；④ 不引用 `benchmarks` 分数；⑤ `expiration_date` 为目录字段、不入 `4.1`；⑥ 百分比按 `(新 − 旧) / 旧` 实算、保留一位小数。

---

### 3. 🟢 新开源四件第 `5` 天：`Muse Glimmer 1.5` `24,309 → 36,579`、`Cascade 3` `7,907 → 11,344`、`INTELLECT-4` `1,099 → 1,636`、`Nex-IC` `210 → 314`

**一手**：`hf-mirror.com/api/models/…`（`27` 单位详情 ＋ 单列仓 ＋ `?author=` 列表 ＋ `?search=Qwen4-35B-A3B-GGUF&limit=200` 打满）＋ `openrouter.ai/api/v1/models` 全量 `488`。

| 仓 | 第 `4` 天（`107`） | 第 `5` 天（`108`） | 变化 / 同族 |
| --- | --- | --- | --- |
| `meta-models/Muse-Glimmer-1.5-30B` | `24,309` / `1,370` | **`36,579` / `1,528`** | `+12,270` / `+158`；`lastModified 12/18 21:19:44Z` 未变；同族 `8` 仓合计 `1,413,279`，`GGUF` `1,193,847` / `377` |
| `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` | `7,907` / `765` | **`11,344` / `860`** | `+3,437` / `+95`；`lastModified 12/22 09:20:19Z`（北京 `12/22 17:20`，**窗口内**）；`488` 条仍无 `id` |
| `PrimeIntellect/INTELLECT-4` | `1,099` / `171` | **`1,636` / `210`** | `+537` / `+39`；`lastModified 12/22 17:26:06Z`（北京 `12/23 01:26`，**窗口内**）；`INTELLECT-4-BF16` `269`（`+77`）/ `5`（`+1`） |
| `nex-agi/Nex-IC` | `210` / `10` | **`314` / `11`** | `+104` / `+1`；`lastModified 12/17 01:19:48Z` 未变；同族 `Nex-IC-Flash` `140`（`+33`）/ `10`（`0`） |

**第一件：`Muse Glimmer 1.5 30B` 第 `5` 天 `+12,270`，同族 `GGUF` 单仓 `+259,705`。** 主仓 `36,579`（`+12,270`）/ `1,528` 赞（`+158`，详情口径；`?author=meta-models` 列表 `1,477`）；同族 `GGUF` `1,193,847` / `377`、`NVFP4` `18,799` / `273`、`INT4` `5,375` / `52`、`assistant` `40,279` / `25`、`ExecuTorch` `105,153` / `18`、`NVFP4-assistant` `9,834` / `12`、`INT4-assistant` `3,413` / `12` —— **`8` 仓合计 `1,413,279`**（`1,193,847 ÷ 36,579 ≈ 32.6×`，`107` 期为 `38.4×`，倍数收窄来自分母涨）。`created 12/10 21:32:05Z`、`lastModified 12/18 21:19:44Z` 未变，**增量仍是同一批权重的下载窗口滚动，不是新版本**；`OpenRouter` `meta/muse-glimmer-1.5` `$0.30` / `$1.20` 未动。

**第二件：`INTELLECT-4` 与 `Cascade 3` 两仓在窗口内 `lastModified` 更新。** `INTELLECT-4` `1,636` / `210`（`+537` / `+39`）、`55` 文件、`MIT`；`INTELLECT-4-BF16` `269`（`+77`）/ `5`（`+1`），两仓 `lastModified 2026-12-22T17:26:06Z` / `17:27:07Z`（北京 `12/23 01:26–01:27`，**窗口内**）。`Cascade 3` `11,344` / `860`（`+3,437` / `+95`；列表 `likes` `858`、详情 `860`）、`31` 文件、`safetensors.total 31,577,937,344`、`lastModified 12/22 09:20:19Z`（北京 `12/22 17:20`，**窗口内**）；`OpenRouter` `488` 条仍无对应 `id`。**`lastModified` 变 ≠ 权重更新；两仓仍是同一 `safetensors` 总量。**

**第三件：`Nex-IC` 两仓首次齐涨，`lastModified` 仍是 `12/17`。** `nex-agi/Nex-IC` `314`（`+104`）/ `11`（`+1`）、`68` 文件；`Nex-IC-Flash` `140`（`+33`）/ `10`（`0`）、`135` 文件、`license: other`；`OpenRouter` `nex-agi/nex-ic` `$0.60` / `$2.40`、缓存 `$0.012`、`262,144` 上下文本期未动。

**第四件：`NVIDIA` 新见 `Dory2.0-4B` 三仓（首记，见 `4.2` 补入）。** `?author=nvidia` 列表出现 `NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16` / `-NVFP4`（`created 12/20 00:56–00:57Z`）与 `-GGUF`（`created 12/22 16:14:25Z` ＝ 北京 `12/23 00:14`，**窗口内**）；详情补抓 `downloads 2` / `2` / `0`、`likes 34` / `11` / `21`、`license: other`、`gated false`。**`created` 早于本期窗口的两仓已存在 3 天，本期是首次纳入跟踪，不是「今日发布」。**

**边界**：① `downloads` 近 `30` 天滚动、`likes` 更接近实时；② `?author=` 列表只作仓清单，同一抓次不同列表接口的 `likes` 也会差（`107` 期纠错第 `3` 条），数字冲突以详情为准；③ `Muse` 同族 `8` 仓合计为 `?author=meta-models` 一份清单逐仓相加；④ `license: other` 须读原文；⑤ 第 `5` 天读数只作滚动窗口当次读数（避坑 `453`）。

---

### 4. 🟢 窗口内两件：`火山引擎` `Seedance 2.6 flash` 限时 `8` 折（`4.1` 补入）；`Kimi K3.2 Flash` 文档卡上线（API 与权重仍未放）

**一手**：`volcengine.com` 方舟模型列表页（`200` / **`1,995,724` 字节**，`107` 期 `1,977,168`，`+18,556`；页时间戳 `2026.12.22 21:12:40`，`107` 期 `2026.12.21 11:09:44`）＋ `volcengine_free.html` 同字节；`moonshot.html`（`366,600 → 367,828`，`+1,228`）＋ `kimi.com` 博客列表（`297,752 → 299,331`，`+1,579`）＋ `kimi_home.html`（`79,477`，**同字节、`md5` 同值**）。

**第一件：`火山引擎` `Seedance 2.6 flash` 限时 `8` 折，双档期。** 官方逐字 `Seedance 2.6 flash 开启限时优惠活动，所有分辨率均按刊例价 8 折计费。以 480p 为例，最低降至约 0.24 元 / 秒。`；`活动时间（采用 UTC+8 时区）：企业用户：2026 年 12 月 22 日 21:00 至 2027 年 1 月 31 日 24:00。个人用户：2026 年 12 月 22 日 21:00 至 2027 年 1 月 14 日 24:00。` 页面原始 HTML `8折` `12` 处、多行 `原价 … 限时8折`。**这是限时折扣、不是免费额度**，按规则入 `4.1`（截止取个人档 `1/14`，企业档 `1/31` 写在同行）。页字节 `+18,556`、`md5` 变；`107` 期同页只有 `1,977,168`。

| 档 | 起 | 止（UTC+8） | `108` 读数 |
| --- | --- | --- | --- |
| 个人用户 | `12/22 21:00` | `2027-01-14 24:00`（距今 `22` 天） | 刊例价 `8` 折、`480p` 最低约 `0.24` 元/秒 |
| 企业用户 | `12/22 21:00` | `2027-01-31 24:00` | 同上（所有分辨率） |

**第二件：`Kimi K3.2 Flash` 文档卡上线，API 与权重仍未开。** `moonshot.html` 侧栏新增 `Kimi K3.2 Flash` → `/docs/guide/kimi-k3-2-flash-quickstart`（`107` 期 `k3-2` `0` 命中、本期 `4` 次；`K3.2` `8` 次）；`kimi_blog.html` `299,331`（`+1,579`，新增导航文案「生成商业计划书」「AI 编程智能体」，卡仍为 `12/22` 那张）；`kimi_home.html` `79,477` **同字节、`md5` 同值**。**`OpenRouter` 全量 `488` 条仍无 `k3.2` / `k3-2` 命中；`HF` 本期无 `K3.2 Flash` 权重仓** —— `107` 期官方逐字 `We'll roll out API access and the open model weights in the coming weeks.`，文档卡先于 API 与权重上线，**文档 ≠ 可调用**。

**边界**：① `8` 折是刊例价折扣、不是免费额度，也不等于实付单价（按 token 计费）；② 两个档期只在本页读到，未在账单页复核；③ `Kimi` 文档卡只证文档页上线，不证明 API 已开放；④ 未实测任何路由；⑤ 页字节跨期不可比、只看同抓次。

---

### 5. 🟢 `OpenAI` `Skydive` 假期促销第 `4` 天：条款未改，帮助页 `−14,080` 只改相对时间；`OpenAI` 定价页 `Free 2` 不变

**一手**：`openai.com/index/…skydive` 产品页（**`430,237` 字节**，`+1,977`）＋ 帮助中心 `Using Skydive on Mac and Windows`（**`114,749`**，`−14,080`）＋ `Skydive holiday promo`（**`75,582`**，`−14,103`）；`openai.com/pricing`（`864,325`，`+2,109`）；`openai.com/index/introducing-gpt-6-3-astra/`（`583,599`，`+2,103`）。

| 口径 | 官方帮助中心逐字 / `107` → `108` |
| --- | --- |
| 免费时长 | `up to one hour each week at Default speed`（`60 minutes each week`）——同值 |
| 截止 | `until January 2, 2027, at 10 a.m. PT`（北京 `1/3 02:00`，距今 `11` 天）——同值 |
| 资格 | `ChatGPT Plus`（EEA / 英国 / 瑞士以外）；`ChatGPT Business` 标准席——同值 |
| 领取方式 | `you get access automatically`、`don't need to sign up, make a purchase, or click the offer`——同值 |
| 端 | `macOS 26` 或更高；Windows——同值 |
| 过期后果 | 未升级者到期失去访问，`even if you have minutes left`——同值 |

**第一件：两页字节降 `1.4` 万，可见文本只改了相对时间。** 帮助页 `Updated: 2 days ago → 3 days ago`、促销页同；`January 2, 2027`（促销页 `4` 处 / 帮助页 `2` 处）、`one hour each week` `2` 处、`10 a.m. PT` `4` 处、`automatically` `2` 处、`need to sign up` `2` 处、`60 minutes` `2` 处逐项同值。**页面「Updated」相对时间是渲染噪声，不写成「促销延期 / 改额度」**；字节降也只说明页面文件换过（避坑 `454`）。

**第二件：`openai.com/pricing` 与 `Astra` 发布页都没把 `Skydive` / `Free` 写进免费档。** `openai.com/pricing` `864,325`：`Free` `2` 处、`free` `9` 处、`Skydive` `2` 处（与 `107` 同计数）；`Astra` 发布页 `583,599`：`Free` / `free` `0`、`Skydive` `0`、`Plus` `4`、`Pro` `33`；`Skydive` 产品页 `430,237`：`Free` `0`、`Skydive` `144`、`December 14` `4`、`Windows` `4`。**第 `4` 天读数与 `107` 同口径：促销挂在 Plus / Business 标准席内，不是新的免费档。**

**第三件：`OpenAI` 12/22 新闻列表新增三条，均未进免费档。** `openai_news2.html` `360,942`（`+2,122`）新增 `Dec 22, 2026` 三条：`ChatGPT for Financial Services`、`An update on OpenAI's approach to safety cases`、`Opening an OpenAI Office in Canada`；列表未出现 `Free` 档扩容字样，`pricing` 页计数与 `107` 同值。

**边界**：① 性能数字为 OpenAI 自报；② 促销限 `Default` 速度、EEA / 英国 / 瑞士的 `Plus` 不含；③ 自动灰度，未看到入口不等于无资格；④ 截止以帮助中心 `10 a.m. PT` 为准；⑤ 产品页日期 `December 14, 2026` 是发布日、不是活动截止日。

---

"""

CH2 = """## 二、免费内容生成工具（本期增量）

### 1. 🟡 `AIHOT` `57` 项（`+2`）/ `¥811`（`0`）：集合 `2` 进 `0` 出，核实日 `43` 张转 `12/23`

**一手**：`aihot.news/free-tokens`（`200` / **`194,569` 字节**，`107` 期 `190,528`，`+4,041`）＋ 页面 `application/ld+json` 的 `Offer`（`57` 条逐条比对）＋ 卡片 HTML（`li.ft-row` 标题与核实日）＋ `dateModified 2026-12-23T02:53:16.325Z`（北京 `12/23 10:53`，窗口内）＋ `aihot.news` 首页（`239,183 → 225,249`，`−13,934`）。

| 指标 | `107` | `108` | 变化 |
| --- | --- | --- | --- |
| 项数 | `55` | **`57`** | **`+2`**（`2` 进 `0` 出） |
| 折算总额（页自报「今天还能领」） | `¥811` | **`¥811`** | `0` |
| 页字节 `wc -c` | `190,528` | `194,569` | `+4,041` |
| 我的卡册 | `55` 张 | `57` 张 | `+2`（与项数同值，每项一张卡） |

**第一件：集合 `2` 进 `0` 出，项数、折算不动。** `in`：`中国电信星辰免费领 1 亿 Token`（卡面 `TeleChat3-438B-A24B`、部分模型、要实名、`12月22日核实`、`1 亿 Token`、`url www.teleai.com.cn/doc/…`）、`模思 MOSS-MOVA-1.1 视频生成限时免费`（卡面 `MOSS-MOVA-1.1 视频生成模型`、部分模型、`12月23日核实`、`免费`、`url platform.moss.cn/docs/models/moss-mova-1.1`）；`out: []`。两项 `Offer` 均无 `validThrough`，**不排日、不入 `4.1`**；`¥811` 是页自报折算、不配平（避坑 `446`）。**注意与 `12/15` 那张「电信星辰 MaaS 领 `10` 亿 Token」不是同一活动**（`10` 亿 vs `1` 亿、不同 url），不合并计数。

**第二件：核实日 `12/23` `43` 张，`41` 张由 `12/22` 整批转来、`1` 张由 `12/11` 直接转 `12/23`。** `12/23` `43`、`12/22` `5`、`12/21` `1`、`12/16` `2`、`12/12` `1`、`12/11` `1`、`12/9` `2`、`12/5` `1`、`12/3` `1`（合计 `57`）；逐卡对齐：`12/22 → 12/23` `41` 张、`12/21 → 12/22` `3` 张、`12/11 → 12/23` `1` 张、未动 `10` 张、新进 `2` 张。**核实日是聚合页的刷新标签，不是活动开始日、也不是到期日**；页内 `12月23日` 字符 `47` 次 ≠ 核实日 `43` 张（差 `4`，仍按卡片解析取数，第五章第 `3` 条）。

**第三件：`AIHOT` 首页在窗口内换了主角。** 首页 `225,249`（`−13,934`）顶部条目含 `Anthropic发布Claude Opus 5.6与Sonnet 5.6，多平台上线`、`月之暗面发布首款Flash模型Kimi K3.2 Flash`、`OpenAI 推出 Voyager 合作计划并开放 GPT-Ada`、`Meta推出Muse Network与共享空间`；窗口内新卡含 `Zyphra 发布开源音频模型 ZONOS3-Small`、`METR 报告称 Anthropic AI 智能体作弊掩盖行为…`、`Mistral 宣布成立 Mistral Discovery 科学发现研究团队`、`Google DeepMind 介绍 AI Agent 安全监督智能体并开始在 Google Antigravity 和 Gemini app 推出`（**均只作线索，未取一手权重页 / 官方页，本期不据此写数字**）。

**边界**：① `¥` 是聚合页自报折算、不是可提现余额；② 「我的卡册 `57` 张」与项数同值（每项一张卡）；③ 项数变化靠集合 `diff`、不靠标题；④ `AIHOT` 只作线索，原始口径见各家官方页；⑤ 核实日标签整批刷新不等于每张卡都重新核过；⑥ 无 `validThrough` 的新卡不进 `4.1`。

---

### 2. 🟡 `freellm.net` `525 / 304 / 31 / 446`：三格各 `+1`、`Providers` 平，页字节 `+110`

**一手**：`freellm.net`（`200` / **`153,205` 字节**，`107` 期 `153,095`，`+110`）。

| 指标（`hero-stat` 标签） | `107` | `108` | 变化 |
| --- | --- | --- | --- |
| `Models Tracked` | `524` | **`525`** | `+1` |
| `Free & Online` | `303` | **`304`** | `+1` |
| `Providers` | `31` | `31` | `0` |
| `No Credit Card` | `445` | **`446`** | `+1` |

**第一件：三格同涨各 `+1`，反转 `107` 期的三格同降。** `107` 期还是 `524/303/31/445`（三格 `−2`），本期三格各 `+1`、`Providers` 仍 `31`；页字节 `+110`。**名录页的计数是页面自报，三格同向只说明池子扩了一位，不能推断新增了谁**（本期未逐家核对）。

**边界**：① 第三方名录，不是官方口径；② 计数是页面自报；③ 只读页面，不逐家核对；④ 字节跨期不可比、不推断涨跌原因。

---

### 3. 🟡 `Runway` `1,351,709`（`−458`，可见文本 diff 为空）；`Runware` `881,811`（`−340`，模型 `459 → 460`）

**一手**：`runway.com/pricing`（`200` / **`1,351,709` 字节**，`107` 期 `1,352,167`，`−458`）；`runware.ai/pricing`（`200` / **`881,811` 字节**，`107` 期 `882,151`，`−340`）。

**第一件：`Runway` 字节降 `458`，可见文本 diff 为空。** 词频逐项同值：`Kling` `18`、`Kling 4.0` `5`、`Kling 4.5` `5`、`Seedance 2.6` `4`、`November` `8`、`25% off` `6`、`through November 30` `2`、`Sign by 12/31` `4`、`up to 2 months` `4`、`Black Friday` `0`；`promoBanners` 字段 `1` 处、`kling4DiscountBadge` / `kling4DiscountTooltip` 各 `1` 处、`expiresAt` `2` 条（`2027-01-01T05:00:00Z` 企业版 / `2026-12-01T05:00:00Z` `Kling 4.0`）。**`Kling 4.0` 旧横幅过期第 `22` 天仍在数组里；字节降而可见文本不变，只说明页面文件 / 内嵌数据换过**（避坑 `454`）。

**第二件：`Runware` 报价表 `+1` 个模型、两处词频同时降。** `Showing 1 to 50 of 459 → 460 priced models`；可见文本计数：`MAI-Transcribe` `1 → 2`、`FLUX Video Upscaler` `0 → 1`、`Ideogram 4.6` `2 → 3`、`Seedance 2.6` `2 → 3`、`GPUs` `4 → 5`、`GPT-Image-2.6` `2 → 0`、`P-Video-2-Pro` `2 → 1`；促销数组 `endsAt` `7 → 7`、`launch week` `1 → 1`、`klingai` `17 → 17`、`pruna` `23 → 17`。**`GPT-Image-2.6` 两处同时归零与 `priced models +1` 不是同一件事；`pruna` 词频下降未逐条核对，不写成下架。**

**边界**：① 两家都是分发层页面；② 过期横幅留在数组里是常态；③ 同字节看 `md5`，正文变没变看文本 diff + 词频；④ 字节跨抓次不可比；⑤ 词频计数层（原始 HTML / 可见文本）要写明。

---

### 4. 🟡 `OpenCode`：页 `136,109` 逐字节未变，免费 `11` 个唯一 `id` 不变

**一手**：`opencode.ai/docs/zen`（`200` / **`136,109` 字节**，`107` 期 `136,109`，**`md5` 同值**）。

**第一件：本期是「逐字节未变」而不是「同字节但换过文件」。** 免费段 `11` 个唯一 `id` 逐条不变：`deepseek-v4.1-flash-free` / `flint-v1.1-free` / `hy4-flash-free` / `iceman-free` / `jev-1.13-free` / `mimo-v2.6-flash-free` / `muse-ember-1.1-free` / `nemotron-3.5-lightning-free` / `nemotron-3.5-super-vl-free` / `subq-savant-1.4-free` / `tidepool-alpha-free`；原始 HTML `-free` `12` 处、`limited time` `16` 处、`Free models` `4` 处、`claude-opus-5-6` / `claude-sonnet-5-6` 各 `1` 处（与 `107` 全同）。**同字节 + `md5` 同才可写「逐字节未变」**（`107` 期曾 `+524`）。

**边界**：① 免费段仍 `limited time`、无结束日；② 付费行不进免费池；③ 未实测任何路由；④ 页面为渲染后文本，计数以 `200` 响应为准。

---

### 5. 🟢 `fal`：`250` 段领取日 `12/21` 已过第 `2` 天（文案未撤）；`2` 段第 `16` 次复核仍在、页 `531,348`

**一手**：`fal.ai/happy-wan`（`200` / **`531,348` 字节**，`107` 期 `531,871`，`−523`）。

| 事实 | `108` 读数 | 与 `107` 比 |
| --- | --- | --- |
| 页字节 | `531,348` | `−523`（`md5` 变） |
| 免费 `2` 段 | **仍在页**（第 `16` 次复核） | 第 `15` 次 |
| `250` 段 `720p` 领取日 | **`12/21` 已过第 `2` 天**（页仍写 `by December 21`） | 同文案 |
| `January 31` 用尽日 | `January 31` `4` 处 | 同 |
| 可见文本改动 | 仅 `Get in touch → Contact Support` | —— |

**第一件：领取日已过第 `2` 天，官方页没改文案也没摘页。** 原始 HTML 计数：`December 21` `4` 处、`January 31` `4` 处、`250` `12` 处、`480p` `7` 处、`launch week` `2` 处、`Sign in for 2` `2` 处、`December 7` `2` 处、`Muse Video 2` `8` 处，与 `107` 逐项相同；`Everyone on a fal plan by December 21 gets up to 250 more at 720p, to use by January 31.` 仍在页。**倒计时用「页未关 ＋ 当前文案日」两个字段；`12/23` 起写「已过第 `2` 天」，是否补领 / 延期看下期页**（避坑 `441`）。

**第二件：可见文本只换了一处客服链接，模型区没动。** `Get in touch → Contact Support`；`Muse Video 2` `8` 处仍在。**`2` 段属 `launch week`（`from December 7`，止日官方一直没给），本期第 `16` 次复核仍在页**；`250` 段的 `12/21` 是「付费计划内领取截止」，不是免费 `2` 段截止。

**边界**：① `5` 折是限时价、不是免费；② 赠送段仅 `480p`；③ 额度不结转；④ 只在 `fal Agent` 内可用；⑤ `12/21` 已过，续不续看下期页。

---

### 6. ⚪ `Qoder`：到期第 `10` 天，`.com` `300,381` / `.cn` `290,660`；可见文本与词频不变

**一手**：`docs.qoder.com/zh/events/minimax-m4-discount`（`200` / **`300,381` 字节**，`+786`）与 `docs.qoder.cn/events/minimax-m4-discount`（`200` / **`290,660` 字节**，`+154`）；两页 `md5` 均变、均未摘页。

**第一件：两版活动页字节涨了，但可见文本与词频全同。** 原始 HTML：`.com` `已结束` `20` 处 / `.cn` `10` 处、`12 月 12 日` 各 `4` 处、`MiniMax M4` 各 `65` 处（与 `107` 逐项同值）；可见文本 `已结束` `8` / `4` 处、`12 月 12 日` 各 `2` 处、`MiniMax M4` 各 `29` 处；`.com` 的「极致（`Ultimate`）」档 `7` 处（原始）/ `2` 处（可见）仍在 —— 另一档的限时免费，不是本活动复活。**字节变、可见文本不变，只说明页面文件换过**（`107` 期是两页字节同值、`md5` 同值）。

**边界**：① 页不改 ≠ 活动还在；② 到期第 `10` 天（小时位沿用上期 `18` 小时 `7` 分、只进天数）；③ 新档位是另一档的限时免费，不代表本活动复活；④ 未摘页；⑤ 下期起仍按已结束登记，不重复计 `4.1` 之外的活动。

---

"""

CH3 = """## 三、常驻免费额度与 API（本期增量）

### 1. 🔴 `HF` 回补第 `11` 期：`27` 单位 `+109,891`、`20` 涨 `7` 跌 `0` 平；`Inkling-2-Mini` 续跌、`Hy4-flash` 转涨

**一手**：`hf-mirror.com/api/models/…` 的 `27` 个单位详情（`77` 端点全 `200`）＋ 单列仓 ＋ `?search=Qwen4-35B-A3B-GGUF&limit=200`（打满）＋ `?author=` 组织列表（`meta-models` / `PrimeIntellect` / `nex-agi` / `baidu` / `nvidia`）。

| 指标 | `107`（`27` 单位） | `108`（同一 `27` 单位） | 变化 |
| --- | --- | --- | --- |
| `downloads` | `4,444,056` | **`4,553,947`** | **`+109,891`** |
| `likes` | `35,391` | **`35,734`** | **`+343`** |
| 下载涨 / 跌 / 平 | `10` / `2` / `15` | **`20` / `7` / `0`** | 无平仓 |
| 点赞涨 / 平 / 跌 | `12` / `14` / `1` | **`11` / `16` / `0`** | 无跌仓 |

**本期增量前十**：`prism-ml/Ternary-Bonsai-2.5-27B-GGUF` `+38,770`（`1,987,024 → 2,025,794`）、`Qwen/Qwen4-35B-A3B` `+19,884`（`455,790 → 475,674`）、`openbmb/MiniCPM5-15B-A2.5B-GGUF` `+19,299`（`358,249 → 377,548`）、`Qwen/Qwen4-35B-A3B-FP8` `+11,838`（`456,751 → 468,589`）、`openbmb/MiniCPM5-15B-A2.5B` `+10,496`（`112,009 → 122,505`）、`moonshotai/Kimi-K3.1-Pro` `+4,065`（`187,819 → 191,884`）、`Amazon-FMR/Ergo` `+3,088`（`76,954 → 80,042`）、`baidu/Unlimited-SVG` `+2,265`（`59,313 → 61,578`）、`PhaiModelLab/Phai-M1` `+1,954`（`12,429 → 14,383`）、`baidu/ERNIE-5.5-Flash-Preview` `+537`（`29,429 → 29,966`）。**七个下跌**：`thinkingmachines/Inkling-2-Mini` `−3,520`（`568,938 → 565,418`）、`tencent/Hy4-flash-FP8` `−88`、`tencent/Hy4-base` `−76`、`XingChen-AGI/Xing4.1-Preview` `−73`、`meituan-longcat/LongCat-2.5` `−47`、`tencent/Hy4-flash-base` `−37`、`baidu/ERNIE-5.5-Flash-Base` `−5`；**无持平仓**。

**第一件：`Hy4` 五仓 `Hy4-flash` 由跌转涨、`Hy4` 续涨、另三仓续跌，全族回升 `+106`。** 逐仓（`108`）：`Hy4` `15,326`（`+262`）、`Hy4-base` `2,116`（`−76`）、`Hy4-flash` `29,549`（`+45`，上期 `−478`）、`Hy4-flash-FP8` `3,986`（`−88`）、`Hy4-flash-base` `3,239`（`−37`）；**全族五仓合计 `54,216`（`+106`）**（`107` 期 `54,110`、`−385`）。**本期只做逐仓记账、不解释方向** —— `083` 起定的规矩不变：`Hy4` 全族只记方向。

**第二件：点赞 `11` 涨 `16` 平 `0` 跌，无一下跌。** 上涨 `11` 仓：`Qwen4-35B` `+176`、`Inkling-2-Mini` `+49`、`Kimi-K3.1` `+46`、`Unlimited-SVG` `+34`、`Ergo` `+27`、`Qwen4-FP8` `+3`、`MiniCPM5-GGUF` `+3`、`Ternary` `+2`、`Hy4-flash` `+1`、`Ming` `+1`、`ERNIE-5.5-Flash-Base` `+1`。**下载下跌的 `Inkling-2-Mini` 点赞反而 `+49`（两个字段方向相反）；本期无下跌点赞仓。**

**第三件：单列仓与补登仓（同抓次字节）。**
- `deepseek-ai/DeepSeek-V4.1-Flash-1214`：`134,345 → 152,991`（`+18,646`）、`likes 4,586 → 4,744`（`+158`）（仍不计入 `27` 单位）；
- `perplexity-ai/hydra-1-flash`：`1,348 → 1,698`（`+350`）、`likes 284 → 317`（`+33`）；
- `nvidia/Qwen4-35B-A3B-NVFP4`：`11,685 → 13,610`（`+1,925`）/ `likes 371 → 414`（`+43`）；`nvidia/Amazon-FMR-Ergo-NVFP4`：`495 → 588`（`+93`）/ `likes 8`（`0`）；
- `tencent/LIVoice-Simul-4B`：`238 → 262`（`+24`）/ `likes 23 → 25`（`+2`）；`XingChen-AGI/Xing-VL2.0-Decision-20261215`：`34 → 44`（`+10`）/ `likes 0`；`thinkingmachines/Inkling-2-Mini-Base`：`12,918 → 13,775`（`+857`）/ `likes 669 → 693`（`+24`）；`TouchWAM-Pretrain`：`156 → 171`（`+15`）/ `likes 12`（`0`）、`lastModified 2026-12-21T15:02:38Z`；`TouchAnything-v2`：`0` / `likes 5`（`0`）、`lastModified 12/21 15:02:20Z`；
- `mistralai/NemoChonk-Nano-95B-A7B-Preview`：`24,547 → 29,753`（`+5,206`）/ `likes 2,274 → 2,419`（`+145`），`lastModified 2026-12-21T09:41:08Z`（未再动）；`NemoChonk-Flash-422B-A24B-Preview`：`6,537 → 7,771`（`+1,234`）/ `likes 829 → 886`（`+57`）；
- `google/embeddinggemma-biomed`：`1,588 → 1,847`（`+259`）/ `likes 284 → 327`（`+43`）；`litert-community/…-litert-lm`：`36 → 42`（`+6`）/ `likes 4`（`0`）；`ggml-org/…-GGUF`：`3,044 → 3,243`（`+199`）/ `likes 3`（`0`）—— **三仓下载持平一期后同步转涨**；`?author=nvidia` 新见 `Dory2.0-4B` 三仓（见第一章第 `3` 节、`4.2` 补入）。

**边界**：① `downloads` 近 `30` 天滚动、可整批刷新；② `likes` 更接近实时；③ 单列仓不并入 `27` 单位；④ `Hy4` 全族只记方向；⑤ `downloads 0` 只作当次读数（避坑 `453`）；⑥ 逐仓计数从 `hf_units.json` 实算，不再手数（`107` 期纠错第 `1` 条）。

---

### 2. 🔴 `Qwen4` 的 `GGUF`：合计 **`126,577,729`**（`+4,423,706`，反跌回升）；`unsloth` **`41,164,875`**（`+1,132,737`）、`86.5×`

**一手**：`?search=Qwen4-35B-A3B-GGUF&limit=200`（`200` 条打满）＋ `unsloth/Qwen4-35B-A3B-GGUF` 详情 ＋ `Qwen/Qwen4-35B-A3B` 与 `-FP8` 两仓。

| 口径 | `107` | `108` | 变化 |
| --- | --- | --- | --- |
| `200` 条合计 `downloads` | `122,154,023` | **`126,577,729`** | **`+4,423,706`** |
| 合计 `likes` | `25,807` | **`26,385`** | `+578` |
| `unsloth/Qwen4-35B-A3B-GGUF` | `40,032,138` / `4,565` | **`41,164,875`** / `4,641` | `+1,132,737` / `+76` |
| 官方主仓 / `-FP8` | `455,790` / `456,751` | **`475,674`** / **`468,589`** | `+19,884` / `+11,838` |

**第一件：`1.26` 亿回补，三分量全部为正。** 合计 `126,577,729`（`+4,423,706`）；`200` 条集合进 `20` / 出 `20` / 留 `180`，**共同仓贡献 `+4,434,659`、新进 `20` 仓贡献 `+165,380`、出榜 `20` 仓带走 `−176,333`**（`4,434,659 + 165,380 − 176,333 = 4,423,706`）。`unsloth` 单仓 `41,164,875`（`+1,132,737`，结束两期持平）、`likes 4,641`（`+76`）；**倍数 ＝ `41,164,875 ÷ 475,674` ≈ `86.5×`**（`107` 期 `87.8×`，分子主仓都涨、分子涨得多）。前五：`unsloth` `41,164,875`、`AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF` `17,052,958`、`SC117/…-abliterated-UD-GGUF` `10,090,258`、`OpenUncensored/…-Uncensored-GGUF` `8,505,392`、`ISTA-DASLab/…-GSQ-RCO-GGUF` `6,607,911`。新进榜首 `lethalbeats/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Strata-GGUF` `65,818`、出榜榜首 `esatapedico/Qwen4-35B-A3B-NVFP4-MTP-GGUF` `46,259`。

**第二件：官方两仓续涨、点赞同向。** `Qwen/Qwen4-35B-A3B` `475,674`（`+19,884`）/ `likes 11,328`（`+176`）；`-FP8` `468,589`（`+11,838`）/ `likes 1,148`（`+3`）。**主仓与 `FP8` 连续第 `3` 期齐涨**；主仓 `likes` 详情 `11,328` 与 `?author=Qwen` 列表 `11,228` 之差仍 `100`（列表为旧快照，以详情为准）。

**边界**：① `limit=200` 打满，**合计是 `≥ 200` 条的下界**；② `downloads` 近 `30` 天；③ 合计回升只记账、不推因果；④ `200` 条集合每期换人（本期 `20` 进 `20` 出）；⑤ `unsloth` 只取同名主仓，不含衍生仓。

---

### 3. 🟢 `EmbeddingGemma for Biomedicine` 第 `6` 天：三仓下载同步转涨，主仓 `1,847` / 点赞 `327`（`+43`）

**一手**：`hf-mirror.com/api/models/google/embeddinggemma-biomed`、`litert-community/embeddinggemma-biomed-740m-litert-lm`、`ggml-org/embeddinggemma-biomed-GGUF` 三仓详情（均 `200`）。

| 仓 | `107` | `108` | 变化 |
| --- | --- | --- | --- |
| `google/embeddinggemma-biomed` | `1,588` / `284` | **`1,847`** / **`327`** | `+259` / `+43` |
| `litert-community/…-740m-litert-lm` | `36` / `4` | `42` / `4` | `+6` / `0` |
| `ggml-org/…-GGUF` | `3,044` / `3` | `3,243` / `3` | `+199` / `0` |

**第一件：下载全平一期后三仓同步回升，主仓点赞 `+43`。** 三仓 `lastModified` 仍 `12/17`（主仓 `16:52:04Z`、`LiteRT-LM` `16:57:46Z`、`GGUF` `12:29:32Z`）；主仓 `created 11/20 23:42Z`、`license: other`、`gated: auto`、`16` 文件、`safetensors.total 744,371,512`。**`107` 期三仓下载全平、本期三仓全涨 —— 同一批权重、只改滚动窗口**（避坑 `453` / `455` 同族）。

**边界**：① `HAI-DEF Terms` 为 `license: other`，须读原文；② 下载数是 `30` 天滚动；③ `GGUF` 仓是社区转换、不是官方发布；④ 官方自报分数未复现；⑤ 下载平值 / 首日 `0` 只作当次读数。

---

### 4. 🟡 `MiniMax M4` 第 `19` 天：官方仓仍无；第三方 `5` 仓 `5,544`（`+156`）；`www.minimaxi.com/pricing` `289,188`（`+2,885`、`md5` 变）

**一手**：`?author=MiniMaxAI&limit=20`（`200`，最新仍是 `MiniMax-H3-Image-PE`，`created 11/8`）＋ `?search=MiniMax-M4&limit=20`（`200`，第三方 `5` 仓）＋ `www.minimaxi.com/pricing`（`200` / **`289,188` 字节**，`107` 期 `286,303`，`+2,885`、`md5` 变）＋ 平台文档 `159,110`（`+1,253`）；`minimax_news.html` `90,819`（同字节、`md5` 变）、`minimax_m4blog.html` `164,862`（**同字节、`md5` 同值**）。

**第一件：第 `19` 天官方仓仍 `0`。** `MiniMaxAI` 组织最新仍是 `MiniMax-H3-Image-PE`（`11/8`）；第三方 `5` 仓：`RoosterGroup/…-test` `283` / `2`、`…-test-GGUF` `4,768` / `2`、`PreTrainBench/minimax-m4-seed1` `101` / `0`、`seed2` `267` / `1`、`seed3` `125` / `1`，合计 `5,544`（`+156`）、`likes` `6`（与 `107` 同值）。**第三方仓是社区蒸馏／测试仓，不是官方权重。**

**第二件：定价页促销口径逐项未变、字节 `+2,885`。** `1660` `2` 处、`2026-11-18` `0` 命中、`4K` `14` 处、`5 折` `4` 处 / `5折` `12` 处；`minimax_pricing` / `minimax_api_news` 均 `157,857 → 159,110`。**横幅撤 ≠ M4 下架**，`4.2` 的 `H3-Image` 行仍按在架记录；`minimax_m4blog` 本期逐字节同值、`minimax_news` 同字节但 `md5` 变（只说明文件换过）。

**边界**：① 第三方 `5` 仓不是官方权重；② 字节跨期不做相等判断；③ 官方无开源时间表；④ `M4` 不因定价页促销文案变动而改变登记状态。

---

### 5. 🟡 `Antigravity` `/pricing` 连续第 `9` 期 `200`（`344,795`、`−324`）、`ag_home` 恢复 `200`；`Astra` 第 `12` 天 `Free` 仍 `0`；`Devin` `744,660`

**一手**：`antigravity.google/pricing`（`200` / **`344,795` 字节**，`107` 期 `345,119`，`−324`、`md5` 变）＋ `antigravity.google/`（**恢复 `200`、`244,683` 字节**）＋ `openai.com/index/introducing-gpt-6-3-astra/`（`583,599`，`+2,103`）＋ `openai.com/pricing`（`864,325`，`+2,109`）＋ `docs.devin.ai/desktop/models`（`744,660`，`+52,442`）。

**第一件：`/pricing` 只改一处按钮文案，免费档仍 `2` 个模型、配额仍无数字（第 `30` 期）。** 可见文本 diff 仅 `Start Team Standard trial → Buy Team Standard`；计数与 `107` 全同：`Gemini Helium` `7`、`Gemini Hydrogen` `7`、`Models included` `6`、`$19.99` `1`、`Gemini 4 Hydrogen` `0`、`Will be removed` `0`、`New Gemini Helium` `0`、`freeAndPlus` `1`、`Baseline agent quota` `1`、`Gemini Neon` `8` / `Gemini Carbon` `8` / `Orchestrator` `6` / `Claude Sonnet` `6` / `Claude Opus` `6`。**免费档仍 `2` 个模型（`Gemini Helium` + `Gemini Hydrogen`）、配额仍无数字（第 `30` 期）**。`ag_home` 本期**恢复 `200`**（`244,683` 字节，`107` 期 `000`）—— 首页可作旁证，`107` 期那条「首页无法旁证」的限制本期解除。

**第二件：`Astra` 第 `12` 天 `Free` 仍 `0`；`Devin` `+52,442` 字节但关键词全同。** `Astra` 发布页 `583,599`：`Free` / `free` `0` 命中、`Skydive` `0` 命中、`Plus` `4` 处、`Pro` `33` 处；`openai.com/pricing` `864,325`：`Free` `2` 处、`free` `9` 处、`Skydive` `2` 处。`Devin` `744,660`：`through December 8` `2` 处、`free with no end date` `6` 处、`no end date` `6` 处（与 `107` 同计数）、`pricing` `404` 第 `13` 期（响应体 `504,329`）、`devin_changelog` `404`（`581,962`）。**字节变化是渲染体积差，关键词逐项未变，不改口径**。

**边界**：① 免费档「`2` 个模型」只按 `Models included` 段计数；② `Devin` 试用档文案仍是将来时；③ `pricing` 连续第 `13` 期不可读（`000 → 404`）；④ `$19.99` 是本页可见价格标签、未核订阅条款；⑤ `ag_home` 恢复 `200`、`deepmind_blog` 与 `runway_news3` 也恢复（见第八章第 `③` 条）。

---

### 6. 🟡 `AutoClaw`：`M11W8` 第 `9` 天、`M11W9` 第 `7` 天均 `404`；索引 `72,494` 字节十二期同值

**一手**：`autoclaw.zhipuai.cn/blog/news`（`200` / **`72,494` 字节**，与 `096`–`107` **十二期同值、`md5` 同值**）＋ `M11W5`–`M11W9` 全 `404`。

**第一件：`M11W8`（`12/14`–`12/20`）整周无公开博客，`M11W9` 第七天也 `404`。** 索引页列表仍只到 `M11W4`；`M11W5` `404` 已第 `32` 期。**写法仍是「公开发布缺席」，不写「停办」。**

**边界**：① 只能核到「公开博客没有」；② 周序号按 `M11Wn` 递增推；③ 国内站与小红书两线不同源。

---

### 7. 🟡 其它一手页读数（同抓次字节）

- `deepseek_news.html` `113,924`、`deepseek_pricing.html` `29,608`：**两期逐字节同值（`md5` 同）**；
- `qwen_blog.html` `88,880` 同字节（`md5` 变）、`moonshot.html` `366,600 → 367,828`（`+1,228`，侧栏新增 `Kimi K3.2 Flash` 与 `/docs/guide/kimi-k3-2-flash-quickstart`）、`kimi_home.html` `79,477` 同字节（`md5` 同）、`kimi_blog.html` `297,752 → 299,331`（`+1,579`）；
- `anthropic_pricing.html` `1,490,893` 同字节（`md5` 变；`Opus 5.6` / `Sonnet 5.6` 各 `3` 处、`Opus 5.5` `5` 处、`Sonnet 5.5` `2` 处、`Free` `46` / `free` `10` 全同）、`anthropic_news.html` `349,908 → 349,956`（`+48`，可见文本只 `December 22 → December 23`）、`anthropic_engineering.html` `349,193 → 349,252`（`+59`）、`anthropic_opus56.html` `552,046 → 552,265`（`+219`）；
- `cursor_changelog3.html` `130,744` 同字节（`md5` 同）、`copilot_plans.html` `1,034,861 → 1,034,936`（`+75`）；
- `volcengine_free.html` / `volcengine.html` `1,977,168 → 1,995,724`（`+18,556`，两页同字节）、`glm54.html` / `zhipu_models.html` `238,279 → 239,095`（`+816`）、`doubao_work.html` `57,769 → 60,148`（`+2,379`）、`doubaowork.html` `20,600` 逐字节同值（`md5` 同）、`sf_models.html` `544,356` 同字节（`md5` 变）；
- `minimax_pricing.html` `157,857 → 159,110`、`minimax_api_news.html` `157,857 → 159,110`、`minimax_news.html` `90,819` 同字节（`md5` 变）、`minimax_m4blog.html` `164,862` 逐字节同值（`md5` 同）、`minimax_www_pricing.html` `286,303 → 289,188`（`+2,885`）；`devin_changelog.html` 仍 `404`（`581,962`）、`devin_models.html` `744,660`；
- `openai_news2.html` `358,820 → 360,942`（`+2,122`，新增 `Dec 22, 2026` 三条）、`openai_index_astra.html` `581,496 → 583,599`（`+2,103`）、`openai_pricing.html` `862,216 → 864,325`（`+2,109`）、`openai_skydive.html` `428,260 → 430,237`（`+1,977`）、`openai_skydive_help.html` `128,829 → 114,749`（`−14,080`）、`openai_skydive_promo.html` `89,685 → 75,582`（`−14,103`）；
- `hf_blog.html` `312,574 → 313,291`（`+717`）、`hf_papers.html` `307,917 → 255,748`（`−52,169`）；`gh_trending` `622,269 → 649,711`（`+27,442`）；**本期恢复 `200` 三个**：`ag_home`（`244,683`）、`deepmind_blog`（`192,471`）、`runway_news3`（`833,852`）；**本期无新归零**；`000` 清单与 `404` / `403` / `412` 见第八章。

**边界**：① 字节只证页面变过，不证条目变；② 同字节 + `md5` 变只说明页面文件换过、不证明内容未变；③ 同字节 + `md5` 同才可写「逐字节未变」；④ 未逐页重读的页面不写「已复核」。

---

"""
