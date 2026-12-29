# -*- coding: utf-8 -*-
"""114 期正文前部：HEADER / SUMMARY / CH1 / CH2 / CH3。"""

HEADER = """# AI 免费内容与权益速递 · 第 114 期

**2026-12-29（周二）· 本期是「`OpenRouter` 全量 `496 → 491`（进 `0` / 出 `5`，5 条 `expiration_date 2026-12-28` 到期下架）、同抓次 `9` 行 `pricing` 变动（8 行数字 + `meta/muse-wonder` 仅新增 `web_search` 字段）；`HF` `27` 单位下载 −17,013、likes +338；`Qwen4` `GGUF` `151,580,506`（+4,591,912、`81.675×`）；`AIHOT` `54` 项 / `¥703` / `32` 项 API 三项全平、Offer 集合零进出、核实日 `12/29` `40` 张；`freellm.net` 四格 `527/265/31/454 → 492/251/31/426`；`ag_pricing` `311,663` 新增 Antigravity Mobile 段、`runway_news` / `aa_home` / `ag_home` / `cognition_blog` / `windsurf_pricing` 恢复；`deepmind_blog` 恢复但为 gzip 载荷、`runway_pricing2` 半截作废」** —— 窗口 `12/28 20:10 → 12/29 16:40`，整 **`20` 小时 `30` 分**。`OpenRouter` 全量 **`496 → 491`**（进 `0` / 出 `5` / 留 `491`）：退出 `5` 条为 `anthropic/claude-opus-4.1:batch`、`google/gemini-2.5-pro-preview`、`google/gemini-3-pro-image-preview`、`google/gemini-3.1-flash-image-preview`、`google/gemini-3.1-flash-lite-preview`，五条 `expiration_date` 均为 `2026-12-28`（到期下架）；五格 `max_price=0` `17` / `:free` `14` / `prompt=0` `18` / `:batch` `94 → 93` / `:tee` `27`，零价 `18` 与 `:free 14` 逐条不变（`zero diff` / `free diff` 均空）；同抓次 `pricing` 字典 **`9` 行变动（8 行数字 + 1 行仅字段）**：`cognitivecomputations/dolphin-mistral-24b-venice-edition` 输入输出各 `−50.0%`、`deepseek/deepseek-v4.1-flash-1214`（及别名 `~deepseek/deepseek-flash-latest`）输入 `−25.0%` / 输出 `−40.0%` / 缓存 `−98.3%`、`deepseek/...-1214:batch` 输入 `+58.3%` / 缓存 `+100.0%` / 输出 `−5.6%`、`google/gemma-4-31b-it` 三项 `−47.1%`~`−47.6%`、`qwen/qwen3-235b-a22b-2507` 输入 `−35.7%` / 输出 `−31.2%` / 删 `input_cache_read`、`qwen/qwen3-coder-30b-a3b-instruct` 输入输出各 `−53.3%`、`thinkingmachines/inkling-2-small` 输入 `+26.7%` / 输出 `+200.0%` / 删 `input_cache_read`、`meta/muse-wonder` 仅新增 `web_search None → $0.0025`；另 `9` 处非价格字段。全量 `alias` `29`、`is_open_weight` `200`、`expiration_date` `26 → 21`（−5 即退出 5 条）、`is_moderated` `143 → 142`。`HF` `27` 单位 **`4,559,403 → 4,542,390`（`−17,013`、`15` 涨 `11` 跌 `1` 平）**、`likes` `36,938 → 37,276`（`+338`、`12` 涨 `15` 平）；`Qwen4` 的 `GGUF` **`151,580,506`**（`+4,591,912`、进 `23` / 出 `23` / 留 `177`、`81.675×`）；`AIHOT` **`54` 项 / `¥703` / `32` 项 API（三项全平）**；`freellm.net` **`492/251/31/426`**（`−35`/`−14`/平/`−28`）；`Antigravity` `/pricing` `311,663`（`+15,358`、新增 `Antigravity Mobile` 段）；`Runway` `pricing` 完整 `1,510,266`、`pricing2` `600,456` 半截作废、`runway_news` 由 `0` 恢复 `1,027,927`；`windsurf_pricing` 由 `0` 恢复 `429,736`（内容与 Devin 定价相同）。**纠错 4 条（对 113 期）**、**补入避坑 4 条：487–490**。

**主题：AI 免费内容发布 · 免费内容（生成/分发）· 免费额度**

> 扫描截止 **2026-12-29 16:40（GMT+8）**，**窗口 = `113` 截止 `12/28 20:10` → 本期截止**，整 **`20` 小时 `30` 分**（跨北京日期 `12/28 → 12/29`；美西 `12/28 04:10 → 12/29 00:40 PST`；`UTC`：`12/28 12:10 → 12/29 08:40`）。
> ⚠️ **时区**：起于北京 `12/28 20:10` ＝ 美西 `12/28 04:10 PST`；止于北京 `12/29 16:40` ＝ 美西 `12/29 00:40 PST`（冬令时 `PST`，`UTC−8`）。**本期时点判断**：窗口内的 `created` / `lastModified`：`AIHOT` 页 `dateModified 2026-12-29T04:41:00.054Z`（北京 `12/29 12:41`，**窗口内**）；`volcengine` 页时间戳 `2026.12.29 11:13:42`（**窗口内**）；`nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-NVFP4-GGUF` 第 `4` 仓 `created 12/28 18:57Z`（北京 `12/29 02:57`，**窗口内**）、`lastModified 12/28 19:18Z`（窗口内）；`inclusionAI/DT-OCR-1.0` `created 12/28 06:04Z`（北京 `12/28 14:04`，**早于窗口**）；`inclusionAI/Ling-3.3-flash` `created 12/24 06:30Z`、`tencent/Hy4.1-flash` `12/24 08:06Z`、`zai-org/GLM-5.4` `12/23 15:32Z`（**均早于窗口**、本期未变）。
> ⚠️ **本期实抓规模**：清单 **`248` 个端点**（较 `113` 期 `238` **新增 `10` 个、无删除**，全为 HF / 新仓详情与作者列表）；按 URL 分组：`or` `21` / `hf` `91` / 站点 `136`；`248` 行 ＝ `246` 个唯一文件名 ＋ `mistral_news.html` / `xai_news.html` 各重复 `1` 行。**新增 `10` 个文件名**：`ling33.json`、`hf_dory_{gguf,nvfp4,bf16}.json`、`hf_glm54{,_bf16,_fp8}.json`、`hf_hy41_{flash,int4}.json`、`hf_author_inclusion.json`。**终态状态码（按行 `248`）**：`200` `217` / `000` `15` / `404` `11` / `403` `3` / `412` `1` / `301` `1`。**`0` 字节文件 `14` 个（`16` 行：`000` `13` 文件 / `15` 行 ＋ `301` `1` 文件 / `1` 行 `openai_chatgpt_pricing`，无 `200` 空体）**：`aihot_vx`、`gblog_ai`、`grok_pricing`、`hn_front`、`lmarena`、`meta_ai_blog`、`meta_blog`、`mistral_news`（`×2`）、`mistral_news2`、`openai_chatgpt_pricing`（`301`）、`papers_hf`、`perplexity_blog`、`runway_news3`、`xai_news`（`×2`）。**本期恢复 `200` 八个**：`aa_home`（`0 → 924,928`）、`ag_home`（`0 → 247,048`）、`cognition_blog`（`0 → 401,606`）、`deepmind_blog`（`0 → 29,496`，**gzip 压缩包、非普通文本**）、`runway_news` / `runway_news2`（`0 → 1,027,927`、同字节同 `md5 d5baf962`）、`windsurf_pricing` / `windsurf_pricing2`（`0 → 429,736`、同字节不同 `md5 4f543803` / `7d7cf98e`）；**本期新归零 `0` 个**。`leiphone` 为 `404`（`1,289` 字节响应体，非 `0` 字节）；`devin_pricing` / `devin_changelog` 仍 `404`。长期缺口：`lmarena`（第 `45` 期）/ `grok.com/pricing`（第 `33` 期）。
> 与 001–113 期的关系：**只做增量与纠错，不重复已固化内容**。**本期纠错 4 条（第五章）**、**补入避坑 4 条：487–490**。**日期一律按原文写 `12/28` / `12/29`，不按刊期写。**
> ⚠️ **第 `114` 期**：十节结构不动；**`4.1` 行数 `76 → 76`（补入 `0` 行）**；**`4.2` 补入 `0` 行（`80 → 80`）**；总账 `222 → 222` 条、`deadlines.csv` `298 → 298` 条；`4.2` 行数仍 `80`、其余未在 `4.2` 列出的常驻权益仍 `142` 条。

---

"""

SUMMARY = """## 摘要（3 秒版）

- **本期头条（`OpenRouter` 全量 `496 → 491`、出 `5` 条到期下架；同抓次 `9` 行 `pricing` 变动、8 数字 + 1 仅字段）**：五条退出 `anthropic/claude-opus-4.1:batch`、`google/gemini-2.5-pro-preview`、`google/gemini-3-pro-image-preview`、`google/gemini-3.1-flash-image-preview`、`google/gemini-3.1-flash-lite-preview`，`expiration_date` 均为 `2026-12-28`；五格 `17/14/18/93/27`（`:batch` `94 → 93`），`zero diff` / `free diff` 均空。降价为主：`dolphin-mistral-24b-venice-edition` 输入输出各 `−50.0%`、`deepseek-v4.1-flash-1214` 及别名输入 `−25.0%` / 输出 `−40.0%` / 缓存 `−98.3%`、`gemma-4-31b-it` 三项 `−47.1%`~`−47.6%`、`qwen3-235b-a22b-2507` 输入 `−35.7%` / 输出 `−31.2%` / 删缓存字段、`qwen3-coder-30b-a3b-instruct` 各 `−53.3%`；涨价：`1214:batch` 输入 `+58.3%` / 缓存 `+100.0%`、`inkling-2-small` 输出 `+200.0%` / 输入 `+26.7%` / 删缓存字段；`meta/muse-wonder` 仅新增 `web_search None → $0.0025`。另 `9` 处非价格字段；`expiration_date` `26 → 21`、`is_moderated` `143 → 142`。
- **本期第二条（`HF` `27` 单位下载 `−17,013`、likes `+338`；`Qwen4` `GGUF` `151,580,506`、`+4,591,912`）**：`27` 单位 `4,559,403 → 4,542,390`（`15` 涨 `11` 跌 `1` 平），涨首位 `MiniCPM5-GGUF +19,121`、`Qwen4 +15,144`、`MiniCPM5 +13,313`、`Qwen4-FP8 +8,003`，跌首位 `Ternary −52,617`、`Inkling-2-Mini −19,743`、次 `Kimi-K3.1-Pro −2,322`；`likes` `36,938 → 37,276`（`12` 涨 `15` 平，首位 `Qwen4 +161`、`Kimi-K3.1-Pro +55`、`Inkling-2-Mini +55`）。`Qwen4` `GGUF`（`limit=200` 打满）`146,988,594 → 151,580,506`（`+4,591,912`）、likes `28,393 → 29,112`（`+719`）、进 `23` / 出 `23` / 留 `177`、`common_delta 4,446,217`；`unsloth/Qwen4-35B-A3B-GGUF` `47,589,146`（`+1,102,929`）/ `5,114` 赞、倍数 `81.675×`。
- **本期第三条（`AIHOT` `54` 项 / `¥703` / `32` 项 API 三项全平、Offer 集合零进出；核实日 `12/29` `40` 张）**：`aihot_free.html` `197,456 → 198,525`（`+1,069`、`md5 6ff0e1d4 → 0927d0b9`、`dateModified 2026-12-29T04:41:00.054Z`），描述仍「截至12月29日，共 **54** 项免费大模型额度（可折算 **¥703**），其中 **32** 项能通过 API 调用」；`Offer` 集合 `in 0 / out 0`；核实日 `12/29` `40` 张、`12/28` `8` 张、`12/27` `2` 张，另 `12/24`/`12/25`/`12/11`/`12/5` 各 `1`；首页 `233,838 → 272,254`（`+38,416`），新增 `分享` tab 与热点（只作线索）。
- **本期第四条（`freellm.net` 四格全线下调；`Dory2.0-4B` 新增第 `4` 仓、`GLM-5.4` 第 `6` 天、`Hy4.1 flash` 第 `7` 天）**：`freellm.net` `147,365 → 145,585`（`−1,780`、`md5 ddb58509 → 3cabf309`），四格 **`527/265/31/454 → 492/251/31/426`**（`−35`/`−14`/平/`−28`）、`Compare 527+ → 492+`、`Last updated Dec 29, 2026`。`Dory2.0-4B` 新增 `…-NVFP4-GGUF`（created 12/28 18:57Z、0 dl / 3 赞、13 文件），三仓合计 `132,676 → 161,114`（`+28,438`）/ `906 → 1,087`（`+181`）；`GLM-5.4` 三仓 `38,763 → 44,937` / `1,285 → 1,470`；`Hy4.1 flash` 两仓 `10,228 → 12,281` / `541 → 612`。
- **本期第五条（`Antigravity` `/pricing` `311,663` 新增 Antigravity Mobile；`Runway` `pricing2` 半截作废、`runway_news` 恢复；`windsurf_pricing` 恢复）**：`ag_pricing` `296,305 → 311,663`（`+15,358`、`md5 ae014e97 → 1ad53cfd`），可见 diff `Buy Team Standard`→`Get Team Standard`、新增 `Get Antigravity Mobile … Android / iOS and iPadOS App Store` 段，周配额仍无数字（第 `37` 期）；`ag_home` `0 → 247,048` 恢复。`Runway` 第一份 `pricing` `1,510,266` 同字节 `md5` 变 `b52469c3`、可见文本同；第二份 `pricing2` `1,510,266 → 600,456`（`−909,810`、无 `</html>`、半截响应整次作废）；`runway_news` / `runway_news2` `0 → 1,027,927` 恢复（同字节同 `md5 d5baf962`）。`windsurf_pricing` / `windsurf_pricing2` `0 → 429,736`（内容与 Devin 定价相同）。`deepmind_blog` `0 → 29,496` 为 gzip 压缩载荷、`gzip.decompress` 后 `190,067` 字节，不按普通文本计入 diff。
- **本期第六条（`OpenAI Skydive` 第 `11` 天；`Anthropic` 假期第 `7` 天；火山 `Seedance 2.6 flash` 第 `7` 天；`OpenCode` 新增付费条目）**：`Skydive` 三页字节微调（`431,146` / `115,806` / `75,636`、`md5` 变、促销页 `Updated: 15 hours ago`），截止 `2027-01-02 10:00 PT`（距今 `5` 天）；`Anthropic` `anthropic_news` 日期改 `December 29, 2026`，截止 `2027-01-03 16:00 PT`（距今 `6` 天）；火山 `volcengine` `1,955,762`（`−185`）、时间戳 `2026.12.29 11:13:42`、个人档 `1/14` 距今 `16` 天；`sf_models` `546,404`（`+766`）补「`2027 年 1 月 1 日 0 点失效`」；`OpenCode` `136,479`（`+777`）免费段 `10` 个唯一 `-free` id 不变、新增付费 `SubQ Savant 1.5 / 1.4`。

---

"""

CH1 = """## 一、AI 免费内容发布（分发入口线）

### 1. ⚪ `OpenRouter` 全量 `496 → 491`（进 `0` / 出 `5` / 留 `491`）：5 条 `expiration_date 12/28` 到期下架，零价 `18` 与 `:free 14` 逐条不变

**一手**：`openrouter.ai/api/v1/models` 全量 `491` 条（`id` 已落盘）＋ `?max_price=0`（`17` 条）＋ `:free`（`14` 条）/ `:batch`（`93` 条）/ `:tee`（`27` 条）；`prompt=0` 从全量 `pricing` 实算 `18` 条（含 `openrouter/free`）；全量与 `113` 期 `496` 条逐 `id` 比对。

| 口径 | `113` | `114` | 变化 |
| --- | --- | --- | --- |
| 全量 | `496` | **`491`** | **`−5`（进 `0` / 出 `5` / 留 `491`）** |
| `max_price=0`（API） | `17` | `17` | `0`（`lyria` 三条按次仍含在内） |
| `:free` | `14` | `14` | `0`（**逐条不变**） |
| `prompt=0`（实算） | `18` | `18` | `0`（逐条不变） |
| `:batch` | `94` | `93` | **`−1`** |
| `:tee` | `27` | `27` | `0` |

**第一件：退出 `5` 条全为 `expiration_date 2026-12-28` 到期下架。** `OUT = ['anthropic/claude-opus-4.1:batch'、'google/gemini-2.5-pro-preview'、'google/gemini-3-pro-image-preview'、'google/gemini-3.1-flash-image-preview'、'google/gemini-3.1-flash-lite-preview']`，`IN: []`；五条在 `113` 期全量中逐条核得 `expiration_date = 2026-12-28`，本期全量 `expiration_date` 计数 `26 → 21`（`−5` 与退出数吻合）。其中 `anthropic/claude-opus-4.1:batch` 是 `:batch` 唯一减少项（`94 → 93`），其余 `4` 条均为主行 / 预览行，未触及 `zero 18` 与 `:free 14`（`zero diff in/out: [] []`、`free diff in/out: [] []`）。**准点按到期日摘除，不是调价、不是改名同卡**（接避坑 `483` / `469`）。

**第二件：零价与 `:free` 集合连续第 `2` 期逐条不变。** `zero 18`（含 `google/lyria` 三条按次、`openrouter/free`、两条 `~` 别名）与 `:free 14` 名单与 `113` 期完全一致；`:tee 27`、主行 `moonshotai/kimi-k3.2-flash`（`$0.30` / `$1.20`）与 `z-ai/glm-5.4`（`$1.4` / `$4.4`）本期仍在目录；`inclusionai` 前缀仍 `4` 条；`openrouter/free` 仍在零价池。

**第三件：同抓次免费池取数一致。** `or_free.json` / `or_free108.json` / `or_free112.json` 均 `28,409` 字节、`or_free_suffix.json` / `free_models_json.json` 均 `24,819` 字节；免费池 `17` 条（`max_price=0` 接口口径）与 `113` 期逐条相同。

### 2. 🟡 同抓次 `9` 行 `pricing` 变动（8 行数字 + `1` 行仅字段）＋ `9` 处非价格字段：降价为主、`inkling-2-small` 输出 `+200.0%`

**一手**：同一份 `or_all.json` 的 `pricing` 字典与 `113` 期同抓次 `pricing` 对比（`model` 级 `prompt` / `completion` / `input_cache_read` 及 `top_provider` 等字段）。

| `id` | 变动字段 | `113` → `114` | 幅度 |
| --- | --- | --- | --- |
| `cognitivecomputations/dolphin-mistral-24b-venice-edition` | 输入 / 输出 | `$0.20` → `$0.10`；`$0.90` → `$0.45` | **`−50.0%` / `−50.0%`** |
| `deepseek/deepseek-v4.1-flash-1214`（及别名 `~deepseek/deepseek-flash-latest`） | 输入 / 输出 / 缓存 | `$0.02` → `$0.015`；`$0.10` → `$0.06`；`$0.018` → `$0.0003` | **`−25.0%` / `−40.0%` / `−98.3%`** |
| `deepseek/deepseek-v4.1-flash-1214:batch` | 输入 / 缓存 / 输出 | `$0.024` → `$0.038`；`$0.001` → `$0.002`；`$0.143` → `$0.135` | `+58.3%` / `+100.0%` / `−5.6%` |
| `google/gemma-4-31b-it` | 输入 / 输出 / 缓存 | `$0.085` → `$0.045`；`$0.142` → `$0.075`；`$0.042` → `$0.022` | `−47.1%` / `−47.2%` / `−47.6%` |
| `qwen/qwen3-235b-a22b-2507` | 输入 / 输出 / 缓存 | `$0.14` → `$0.09`；`$0.8` → `$0.55`；`$0.05` → `None` | `−35.7%` / `−31.2%` / **删字段** |
| `qwen/qwen3-coder-30b-a3b-instruct` | 输入 / 输出 | `$0.15` → `$0.07`；`$0.6` → `$0.28` | **`−53.3%` / `−53.3%`** |
| `thinkingmachines/inkling-2-small` | 输入 / 输出 / 缓存 | `$0.15` → `$0.19`；`$0.5` → `$1.5`；`$0.03` → `None` | `+26.7%` / **`+200.0%`** / **删字段** |
| `meta/muse-wonder` | `web_search` | `None` → `$0.0025` | **仅增字段（`$2500/M`）** |

- **`numeric rows: 8`、`field-only rows: 1`**（`meta/muse-wonder` 新增 `web_search` 字段）；别名行 `~deepseek/deepseek-flash-latest` 与主行 `deepseek-v4.1-flash-1214` 三项同步（归一化到主线后**不重复计数**，接避坑 `464`）。
- **非价格字段 `9` 处（跨 `6` 条）**：`deepseek-v4.1-flash-1214` 及别名 `top_provider.max_completion_tokens 943718 → 393216`；`meta/muse-wonder` `is_moderated False → True`；`qwen3-235b` `max_completion_tokens 235929 → 16384`；`qwen3-coder-30b` `is_moderated True → False`；`stepfun/step-5` `context_length 1000000 → 1048576`、`max_completion_tokens 64000 → 943718`；`inkling-2-small` `context_length 1048576 → 262144`、`max_completion_tokens 943718 → 40960`。
- **全量字段**：`alias` `29`（同 `113`）、`is_open_weight` `200`（同）、`expiration_date` `26 → 21`、`is_moderated` `143 → 142`。
- **本期是「降价回吐」为主**：`113` 期 `dolphin-mistral-24b` 输入输出各 `+100.0%`、本期各 `−50.0%` 恰回原价；`gemma-4-31b-it` 上期 `+22.4%`~`+23.5%`、本期 `−47%` 破前低；`1214` 主行三项齐降（缓存 `−98.3%` 接近归零）而 `:batch` 输入反向 `+58.3%`；`qwen3-235b` 与 `qwen3-coder-30b` 同步大降、前者删缓存字段；唯一大涨是 `inkling-2-small` 输出 `+200.0%` 且大幅下调上限（`1,048,576 → 262,144` / `943,718 → 40,960`）。

### 3. 🟢 `inclusionAI/Ling-3.3-flash` 第 `4` 期：详情 `2,934 → 4,141`（`+1,207`）/ `470 → 550` 赞（`+80`）；新增 `DT-OCR-1.0` 等仓

- `inclusionAI/Ling-3.3-flash` 详情 `downloads 4,141`（`+1,207`）/ `likes 550`（`+80`，`113` 期 `2,934` / `470`）；`created 2026-12-24T06:30:25Z`、`lastModified 12/25 16:51:22Z` 未变、`mit`、`71` 文件。**下载与点赞本期首次双双明显上涨**（前 `3` 期下载冻结、仅点赞涨）。
- `?author=inclusionAI` 列表 `20` 条，首位 `inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1`（`6,503` / `43` 赞）；新见 `inclusionAI/DT-OCR-1.0`（`0` / `18`、`created 12/28 06:04Z`）、`Duo-1.2-distill`（`0` / `5`）、`Duo-1.2-distill-quant`（`1` / `1`）、`Uni-Merge` 系列 `9` 条。
- `OpenRouter` 的 `inclusionai` 前缀仍 `4` 条，**本期无 `ling-3.3` 条目**；`ling-3.1-flash` 三项 `$0.40` / `$1.20` / `$0.08` 站稳未再调，`ling-3.2-flash` `expiration_date 2027-01-04` 保留。

### 4. 🟢 `HF` `27` 单位 `−17,013`、`likes +338`（`12` 涨 `15` 平）；`Qwen4` `GGUF` `151,580,506`（`+4,591,912`、`81.675×`）

**一手**：`hf-mirror.com/api/models/` `27` 个跟踪单位详情 ＋ `Qwen4` GGUF `limit=200` ＋ 各 `?author=` 列表。

- **`27` 单位 `4,559,403 → 4,542,390`（`−17,013`、`15` 涨 `11` 跌 `1` 平）**：下载涨首位 `MiniCPM5-GGUF +19,121`、`Qwen4 +15,144`、`MiniCPM5 +13,313`、`Qwen4-FP8 +8,003`、`Unlimited-SVG +1,916`、`Ergo +1,778`；跌首位 `Ternary −52,617`、`Inkling-2-Mini −19,743`、`Kimi-K3.1-Pro −2,322`、`Xing4.1-Preview −1,140`、`ERNIE-Preview −668`。`likes` `36,938 → 37,276`（`+338`、`12` 涨 `15` 平 `0` 跌）：`Qwen4 +161`、`Kimi-K3.1-Pro +55`、`Inkling-2-Mini +55`、`Qwen4-FP8 +22`、`Ternary +18`、`Unlimited-SVG +13`、`Ergo +5`、`MiniCPM5 +4`、`Lumine2 +2`、`Ming` / `Hy4` / `Hy4-FP8` 各 `+1`。
- **`Qwen4` 的 `GGUF`（`limit=200` 打满）`146,988,594 → 151,580,506`（`+4,591,912`）**、likes `28,393 → 29,112`（`+719`）；集合进 `23` / 出 `23` / 留 `177`，留榜增量 `common_delta 4,446,217`（进出榜净差与总量差吻合）；进榜首位 `bartowski/ukisai_Swift-Qwen4-35B-A3B-GGUF` `+151,880`、出榜首位 `mradermacher/…Heavy-Deckard…` `−76,056`。`unsloth/Qwen4-35B-A3B-GGUF` `47,589,146`（`+1,102,929`）/ `5,114` 赞、倍数 `81.675×`（`47,589,146 ÷ 582,664`；官方主仓 `582,664`）。
- **`HF` 侧其余首手读数**：`DeepSeek-V4.1-Flash-1214` `235,891 → 246,100`（`+10,209`）/ `5,366 → 5,489` 赞（`+123`）；`Muse-Glimmer-1.5-30B` `83,905 → 90,848`（`+6,943`）/ `2,232 → 2,325`（`+93`），`?author=meta-models` 列表 `90,848`/`2,325` 追平；`INTELLECT-4` `4,590 → 5,002` / `348 → 401`；`Cascade-3` `22,136 → 23,742` / `1,245 → 1,310`；`NemoChonk` `Nano` `52,407 → 55,069` / `3,001 → 3,111`、`Flash` `12,088 → 12,994` / `1,081 → 1,131`；`embeddinggemma-biomed` `2,565 → 2,700` / `487 → 500`；`Hydra 1 Flash` `4,049 → 4,703` / `389 → 401`。

### 5. 🟢 `OpenAI Skydive` 第 `11` 天；`Anthropic` 假期第 `7` 天；火山 `Seedance 2.6 flash` 第 `7` 天；`Hy4.1 flash` 第 `7` 天

- **`Skydive`**：产品页 `431,235 → 431,146`（`−89`）、帮助页 `115,805 → 115,806`（`+1`）、促销页 `75,581 → 75,636`（`+55`、可见文本 diff 仅 `Updated: 8 days ago → 15 hours ago`）、`openai_pricing` `864,700 → 864,789`（`+89`）、`openai_index_astra` `584,074 → 583,859`（`−215`）；条款至 `2027-01-02 10:00 PT`（北京 `1/3 02:00`、距今 `5` 天）未改，`January 2, 2027` `2` / `10 a.m. PT` `2` / `automatically` `4` / `60 minutes` `2` 全同。
- **`Anthropic` 假期用量翻倍**：定价页 `1,490,893` 同字节（`md5 0418fde9 → 929acfdb`）、`opus56` `554,476` 同字节（`md5` 变 `e42fc7eb`）、新闻页 `349,910 → 349,867`（`−43`、日期 `December 28, 2026 → December 29, 2026`）、工程页 `349,163 → 349,120`；截止 `2027-01-03 16:00 PT`（北京 `1/4 08:00`、距今 `6` 天），第 `7` 天条款未改。
- **火山 `Seedance 2.6 flash`**：`volcengine.html` / `volcengine_free.html` 均 `1,955,947 → 1,955,762`（`−185`、`md5 81e71e60 → efb9a190`），页面时间戳 `2026.12.29 11:13:42`（`XX 元/次` 占位符变化）；`8折` `12` 处、`2027 年 1 月 14 日` `2` 处、`0.24` `8` 处未变；个人档 `1/14` 距今 `16` 天。`sf_models` `545,638 → 546,404`（`+766`）公告补「`0 点`」：`2027 年 1 月 1 日 0 点失效`。
- **`Hy4.1 flash`**：`tencent/Hy4.1-flash` `6,320 → 7,959`（`+1,639`）/ `489 → 549`（`+60`）、`-INT4` `3,908 → 4,322`（`+414`）/ `52 → 63`（`+11`），两仓 `10,228 → 12,281` / `541 → 612`；`?author=tencent` 列表 `7,959/548`、`4,322/63`（点赞滞后 `1` / `0`）；`lastModified 12/24 08:06Z` 未变；`WorkBuddy` 限免至 `2027-01-31`（「距今 `33` 天」）仍为媒体口径（`IT之家` `12/24` 两稿），未取到 `WorkBuddy` 官方页。

---

"""

CH2 = """## 二、免费内容生成工具（本期增量）

### 1. 🟢 `AIHOT` `54` 项 / `¥703` / `32` 项 API 三项全平；`Offer` 集合零进出；核实日 `12/29` `40` 张

**一手**：`aihot.news/free-tokens`（`197,456 → 198,525`、`+1,069`、`md5 6ff0e1d4 → 0927d0b9`、`dateModified 2026-12-29T04:41:00.054Z`）＋ 首页（`233,838 → 272,254`、`+38,416`）。

- **页头**：「截至12月29日，共 **54** 项免费大模型额度（可折算 **¥703**），其中 **32** 项能通过 API 调用。」—— 项数 `54`、折算 `¥703`、API 项 `32` 与 `113` 期**三项全平**；`Offer` 集合 `in 0 / out 0`，无新增、无下架。
- **逐卡核实日**：`12/29` `40` 张、`12/28` `8` 张、`12/27` `2` 张，另 `12/24` / `12/25` / `12/11` / `12/5` 各 `1`（合计 `54`）；页内 `12月29日核实` `40` 次、`12月28日核实` `8` 次、`12月27日核实` `2` 次。**较 `113` 期（`12/28` `47` 张）整批 `40` 张转 `12/29`，未随批 `14` 张**（`12/28` `8`、`12/27` `2`、`12/24` / `12/25` / `12/11` / `12/5` 各 `1`，如 `LiveKit 12/27`、`Drex 12/24`、`阿里云百炼 12/11`、`智谱 GLM Coding 12/5`、`OpenCode Hy4.1 12/25`、`SoMark OXR 12/27`）。
- **仍挂牌的 `12/31` 到期卡**：`微信小程序送 10 亿 Token 与 10 万张生图`、`七牛云 Conatus 每天免费用 1 亿 Token`、`ScaleDown 12 月限免五款专用模型` 等仍在页（距 `12/31` 距今 `2` 天）。
- **首页增量（只作线索）**：新增 `分享` tab、热点「Anthropic 回应 Claude Desktop 隐藏检测模块并已移除」「Codex 预览版支持 iPhone 和 iPad 应用开发」「Satya Nadella 谈 AI 黄金时代」，页内「今天 12月29日 周二」；只引标题、不据此改一手数字。

### 2. 🟡 `freellm.net` `527/265/31/454 → 492/251/31/426`：四格三降一平

**一手**：`freellm.net` `147,365 → 145,585`（`−1,780`、`md5 ddb58509 → 3cabf309`）；四格 `Models Tracked 527 → 492`（`−35`）/ `Free & Online 265 → 251`（`−14`）/ `Providers 31 → 31`（平）/ `No Credit Card 454 → 426`（`−28`）；`Compare 527+ → Compare 492+`、`Last updated Dec 28, 2026 → Dec 29, 2026`；可见文本还含 provider 列表变动（去掉 `Ollama Cloud`、顺序变）与 Plus 文案改版。**四格与页头同源下降、不是同字节换头**（接避坑 `484`）；聚合器只作方向证据，不改写一手免费池计数。

### 3. 🟡 `Runway` 第一份 `pricing` 完整 `1,510,266`、`pricing2` `600,456` 半截作废；`runway_news` 恢复 `1,027,927`；`Runware` `881,048`

- `runway_pricing.html` `1,510,266` 字节同、可见文本同、`md5 661c1741 → b52469c3`；`promoBanners` `1`、`Kling 4.0` `5` / `Kling 4.5` `5` / `Kling` `21` / `Seedance` `22` / `25% off` `6` / `2 months` `2` / `Black Friday` `0` / `expiresAt` `2` / `Sign by 12/31` `2` 全同。**`runway_pricing2.html` `1,510,266 → 600,456`（`−909,810`、尾部截在 SVG path 中、无 `</html>`）为半截响应、整次作废**（避坑 `468`），本行只用第一份。
- `runway_news.html` / `runway_news2.html` 由 `0` 恢复 `1,027,927`（同字节同 `md5 d5baf962`、标题 `News | Runway AI`，正文多为导航与日期、未采到文章列表，仅见 `News` / `December 5` / `Kling 16` / `Seedance 16` / `HappyWan 3`）；`runway_news3.html` 仍 `0`。
- `runware_pricing.html` `880,106 → 881,048`（`+942`、`md5` 变），可见 diff `All 462 → 466` / `Image 213 → 214` / `Audio 25 → 28` / `Text 73 → 74` / `3D 11 → 10`；`runware_pricing2.html` `880,105 → 881,048`（`+943`）；`endsAt` `7` 处同。

### 4. 🟡 `OpenCode` `135,702 → 136,479`（`+777`）：`10` 个 `-free` id 不变、新增付费 `SubQ Savant 1.5 / 1.4`

**一手**：`opencode_zen.html` `135,702 → 136,479`（`+777`、`md5 f071490f → f2815e69`）；免费段 `10` 个唯一 `-free` id（含 `hy4-flash-free`）与 `113` 期完全相同；原始 HTML `-free` `11`、`limited time` `15`、`Free models` `4`、`claude-opus-5-6` / `claude-sonnet-5-6` 各 `1` 全同。**新增付费条目 `SubQ Savant 1.5`（`subq-savant-1.5`，`$0.10` / `$0.50` / `$0.01`）与 `SubQ Savant 1.4`（`subq-savant` `2` 处）**，另含数据留存说明（训练不用、保留 `30` 天）——**新增的是付费模型，不是免费池增量**。

### 5. 🟢 `fal`：`2` 段第 `22` 次复核仍在、页 `533,543 → 530,934`（`−2,609`）；`250` 段领取日 `12/21` 已过第 `8` 天（文案未撤）

**一手**：`fal_happywan.html` `533,543 → 530,934`（`−2,609`、`md5 afffe471 → 630cbfc1`、可见文本相同）；`免费 2 段 480p` 仍在页（第 `22` 次复核）；`December 21` `4` / `January 31` `4` / `250` `12` / `480p` `7` / `Muse Video 2` `8` 全同；`Everyone on a fal plan by December 21` 文案未撤。

### 6. ⚪ `Qoder`：到期第 `16` 天，`.com` `302,085` / `.cn` `292,881`（各同字节、`md5` 变）

**一手**：`docs.qoder.com/zh/events/minimax-m4-discount` `302,085` 字节（`md5 606ca687 → 9b74caaa`）、`docs.qoder.cn/events/minimax-m4-discount` `292,881` 字节（同字节同 `md5 b62b1218`）、`qoder_m4b.html` `302,085`（`md5 606ca687 → f759ba9a`），可见文本相同（均含 `2026 年 12 月 12 日 24:00` `4` 处）；`qoder_events.html` 仍 `404`（`117,404` 字节响应体）。活动 `12/12 24:00` 收口（`12/13 00:00`），**到期 `16` 天 `18` 小时 `7` 分**（`4.1` 第 `1` 行与本节同值）。

---

"""

CH3 = """## 三、常驻免费额度与 API（本期增量）

### 1. 🟢 `Dory2.0-4B` 第 `8` 期：新增第 `4` 仓 `…-NVFP4-GGUF`，三仓合计 `132,676 → 161,114` / `906 → 1,087`

**`NVIDIA` `Nemotron-Labs-Dory2.0-4B`（本期重取三仓 + 新读第 `4` 仓）**：`…-GGUF` `122,439 → 148,800`（`+26,361`）/ `483 → 565`（`+82`）；`…-NVFP4` `3,214 → 3,765`（`+551`）/ `90 → 132`（`+42`）；`…-BF16` `7,023 → 8,549`（`+1,526`）/ `333 → 390`（`+57`）；**三仓合计 `132,676 → 161,114`（`+28,438`）/ `906 → 1,087`（`+181`）**。**新增第 `4` 仓 `…-NVFP4-GGUF`**（`created 12/28 18:57Z`、`lastModified 12/28 19:18Z`、`0` dl / `3` 赞、`13` 文件、`license: other`），四仓合计 `161,114` / `1,090`。`?author=nvidia` 列表点赞 `541`/`118`/`373`/`3`（对详情滞后 `24`/`14`/`17`/`0`）；三仓 `lastModified` 均变为 `12/28 19:37–19:39Z`。**权重开放 ≠ 免费 API**；`OpenRouter` 全量 `491` 条仍无对应 `id`。

### 2. 🟢 `GLM-5.4` 第 `6` 天（三仓下载齐涨 `+6,174`）；`Hy4.1 flash` 第 `7` 天；`Muse Glimmer` 主仓 `90,848`；`EmbeddingGemma` 三仓下载全涨

- **`zai-org/GLM-5.4` 第 `6` 天**：主仓 `14,124 → 16,497`（`+2,373`）/ `1,129 → 1,255`（`+126`）、`BF16` `18,256 → 20,224`（`+1,968`）/ `131 → 187`（`+56`）、`FP8` `6,383 → 8,216`（`+1,833`）/ `25 → 28`（`+3`），三仓 `38,763 → 44,937` / `1,285 → 1,470`（`+6,174` / `+185`）；`?author=zai` `30` 条、主仓列表 `16,497` / `1,191`（点赞滞后 `64`）、`BF16` `150`、`FP8` `27`；`?search=GLM-5.4` `30` 条（社区 `27` 条，首位 `AtomicChat/GLM-5.4-Uncensored-GSQ-RCO-GGUF` `71,260` / `295`）；`OpenRouter` `$1.4` / `$4.4`、`1M` 未动。
- **`tencent/Hy4.1-flash` 第 `7` 天**：`6,320 → 7,959` / `489 → 549`、`-INT4` `3,908 → 4,322` / `52 → 63`，两仓 `10,228 → 12,281` / `541 → 612`；`lastModified 12/24 08:06Z` 未变；`WorkBuddy` 限免官方页仍缺（见第 `5` 节）。
- **`meta-models/Muse-Glimmer-1.5-30B`**：`83,905 → 90,848`（`+6,943`）/ `2,232 → 2,325`（`+93`，详情口径）；`?author=meta-models` 列表 `90,848` / `2,325` 追平；同族 `GGUF` `2,177,290` / `629`、`NVFP4` `40,339` / `535`、`Muse-Glimmer-30B` `144,753` / `2,226`；`OpenRouter` `muse-glimmer-1.5` 本期未动。
- **`google/embeddinggemma-biomed`**：主仓 `2,565 → 2,700`（`+135`）/ `487 → 500`（`+13`）；`litert-community/…-740m-litert-lm` `71 → 74` / `4`；`ggml-org/…-GGUF` `4,118 → 4,340`（`+222`）/ `3 → 4`；三仓下载全涨。
- **`Mistral NemoChonk`**：`Nano` `52,407 → 55,069`（`+2,662`）/ `3,001 → 3,111`（列表 `3,084`）；`Flash` `12,088 → 12,994`（`+906`）/ `1,081 → 1,131`（列表 `1,115`）。

### 3. 🟠 `MiniMax H3-Image` 第二版第 `42` 天：`www.minimaxi.com/pricing` `289,188` 同字节、`md5` 变

**一手**：`minimax_www_pricing.html` `289,188` 字节（同字节、`md5` 变）；`1660` `2` 处、`2026-11-18` `0` 命中、`4K` `14` 处、`5 折` `4` 处 / `5折` `12` 处 —— **新文案仍无任何日期**；`minimax_api_news` / `minimax_pricing` `159,110` 同字节 `md5` 变、`minimax_news` `90,819`；`MiniMaxAI/MiniMax-H3-Image` 列表 `1,080,915 → 1,088,057`（`+7,142`、likes `1,719`）。`?author=MiniMaxAI` 仍 `24` 仓、`MiniMax-M4` 官方仓仍无。

### 4. 🟢 `Antigravity` `/pricing` `311,663`（`+15,358`、新增 Antigravity Mobile 段）；`ag_home` 恢复；`Astra` 第 `19` 天；`Devin` `746,611`

- **`antigravity.google/pricing`**：`296,305 → 311,663`（`+15,358`、`md5 ae014e97 → 1ad53cfd`、完整）；可见 diff `Buy Team Standard` → `Get Team Standard`、`Buy Team Premium` → `Get Team Premium`、新增 `Get Antigravity Mobile … Android / iOS and iPadOS App Store` 段；关键词 `$0/month` `1` / `Models included` `6` / `Gemini Helium` `7` / `Gemini Hydrogen` `7` / `$19.99` `1` / `freeAndPlus` `1` / `Baseline agent quota refreshed weekly` `1` / `Antigravity Mobile` `6` / `Android` `14` / `iOS` `4` / `Google Play` `3` / `App Store` `2`；**周配额仍只写 `Baseline agent quota refreshed weekly`、无数字（第 `37` 期）**；`ag_home` `0 → 247,048` 恢复。
- **`GPT-6.3 Astra` 第 `19` 天**：`openai_index_astra.html` `584,074 → 583,859`（`−215`）；发布页 `Free` / `free` `0`、`Skydive` `0`、`Plus` `4`、`Pro` `33`；`openai_pricing` `864,789`（`Free` `2` / `Skydive` `2` / `free` `9`）。
- **`Devin`**：`devin_models.html` `746,611` 同字节、`md5 0f0ae6d8 → 0d655f20`（**按 `md5` 写「文件换过」、不按文本提取误判写「相同」**，避坑 `484`）；`devin_pricing` / `devin_changelog` 仍 `404`（`504,315` / `581,948`、`md5` 变）；`pricing 404` 第 `20` 期。`windsurf_pricing` / `windsurf_pricing2` `0 → 429,736`（同字节不同 `md5 4f543803` / `7d7cf98e`，标题 `Plans and Pricing | Devin`、内容与 Devin 定价相同：`$80 per month` Teams / `Access to Devin Bots` / `2 concurrent sessions in Free mode per user` / `Use your ChatGPT plan` / Enterprise）。
- **`AutoClaw`**：`M11W8` 第 `16` 天 `404`、`M11W9` 第 `14` 天 `404`；索引页 `72,494` 字节**十七期同值、`md5 311eb250 → 1bec256a`**。

### 5. 🟡 其它一手页读数（同抓次字节）

- `moonshot.html` `368,128` 同字节、`md5 a0d6e882 → a15d8763`（顶部横幅仍写 `Kimi K3.2 Flash 已正式发布`）；`kimi_home` `79,787 → 79,909`（`+122`、`md5 864f9a44`）、`kimi_blog` `292,818 → 293,207`（`+389`、`md5 78a69804`）；`OpenRouter` `moonshotai/kimi-k3.2-flash` 仍在；`HF` 仍无 `K3.2` 权重仓。
- `hf_blog` `310,994 → 311,057`（`+63`）；`hf_papers` `282,338 → 226,010`（`−56,328`）；`gh_trending` `534,109 → 546,087`（`+11,978`）；`swebench` 文本提取异常（`2,113,846 → 2,894`，**不作条款证据**）；`verge_ai` `645,684 → 637,245`（`−8,439`）、`techcrunch_ai` `292,911 → 293,566`（`+655`）、`qbitai` `67,879 → 68,220`（`+341`）；`decoder` `200,485 → 198,817`、`infoq` `258,304 → 253,722`、`ithome` `144,017 → 143,391`；`miit_news` `63,705 → 63,869`、`cac_news` `71,841 → 71,879`、`openreview` `968,738 → 969,949`；`stability_news` `289,100 → 348,686`（`+59,586`）、`bestblogs` `315,948 → 348,868`、`radarai_home` `228,112 → 249,534`、`aitop100` `1,067,770 → 1,068,761`、`aitop100_home` `1,068,273 → 1,074,217`；`copilot_plans` `1,034,915 → 1,034,944`；`hunyuan.html` `6,318` 同字节同 `md5 3d929cba`（仍骨架屏）；`bailian_models` `150,147` / `deepseek_pricing` `29,632` / `zhipu_bigmodel` `6,231` / `glm54.html` & `zhipu_models.html` `239,095` 均同字节 `md5` 变（文本同，只写「文件换过」）；`aa_home` `0 → 924,928`、`cognition_blog` `0 → 401,606`（含「Cognition is acquiring Zellic and V12 2026.12.16」「Cognition at $78B…」）、`deepmind_blog` `0 → 29,496`（**gzip 载荷，`gzip.decompress` 后 `190,067` 字节 `<title>News — Google DeepMind</title>`，不按普通文本计入 diff**）；`caict` `2,499 → 2,445`（`412`）、`ms_ai_blog` `5,208`（`403`）、`producthunt_ai` `5,283`（`403`）、`geekpark` `110`（`403`）；`grok_pricing` / `lmarena` / `papers_hf` / `aihot_vx` / `gblog_ai` 等仍 `0`。

---

"""
