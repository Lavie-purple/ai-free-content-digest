# -*- coding: utf-8 -*-
"""102 期正文文本（上）：刊头 / 摘要 / 一 / 二 / 三。"""

HEADER = """# AI 免费内容与权益速递 · 第 102 期

**2026-12-17（周四）· 本期是「OpenRouter 免费池缩 1 + 1214 平台价再降 77%」** —— 窗口 `12/16 12:50 → 12/17 17:45`，整 **`24` 小时 `55` 分**。`OpenRouter` 全量 **`473 → 472`**（进 `1` / 出 `2`），免费三格齐降 `1`（`max_price=0 17 → 16`、`:free 14 → 13`、`prompt=0 18 → 17`），`:batch 89`、`:tee 13` 平 —— **新增的是付费 `meta/muse-ember-1.1`（`$0.07`/`$0.35`），同名 `:free` 同窗退出；上期刚进的 `qwen/qwen3.8-flash-next` 一天即撤**。同一抓次 **`deepseek/deepseek-v4.1-flash-1214` 平台价 `$0.15`/`$0.60` → `$0.034`/`$0.46`（`−77.3%` / `−23.3%`）、`6` 段峰谷 `overrides` 清零**；同夜 `20` 条价目变动，`0813` / `pro-latest` 翻倍到 `$1.32`/`$3.96`、`glm-5.1` `+49%`。`AIHOT` **`54` 项（`−1`）/ `¥810`（`+2`）** —— 撤 `TRAE` 两张、`4` 张同名卡折算 `+1`、新增「七牛云 `Conatus` 每天免费用 `1` 亿 Token（到 `12/31`）」。`HF` `27` 单位 **`+224,340`**（`23` 涨 `4` 跌），`Qwen4` 的 `GGUF` **`95,950,168` 破 `9,000` 万**、`unsloth` **`33,426,285` 破 `3,200` 万**；`Perplexity` 开放 `Hydra 1 Flash` 权重（`321B` MoE、`MIT`，`101` 窗口内漏登、本期补登）；`Gemini Live 1`（GA）与 `Duplex 1` 免费层可用；`fal` 的 `250` 段领取日从 `12/14` 顺延到 `12/21`。

**主题：AI 免费内容发布 · 免费内容（生成/分发）· 免费额度**

> 扫描截止 **2026-12-17 17:45（GMT+8）**，**窗口 = `101` 截止 `12/16 12:50` → 本期截止**，整 **`24` 小时 `55` 分**（跨一个北京日期、跨一个美西日期）。
> ⚠️ **时区**：起于北京 `12/16 12:50` ＝ 美西 `12/15 20:50 PT`；止于北京 `12/17 17:45` ＝ 美西 `12/17 01:45 PT`（冬令时 `PST`，`UTC−8`）。**本期六条时点判断**：`OpenRouter` 全量快照（`12/17` 抓取）与 `20` 条调价 → 窗口内；`AIHOT` 页 `dateModified 2026-12-17T04:41Z`（北京 `12/17 12:41`）→ 窗口内；`Perplexity` X 帖 `2026-12-16T17:11Z`（北京 `12/17 01:11`）、仓 `created 12/15 21:06Z`（北京 `12/16 05:06`）→ 窗口内；`Gemini Live` changelog `12-16` → 窗口内（经聚合层转引）；`fal` 的 `December 21` 与 `七牛云` 页（活动 `10/24`–`12/31`）为页面现文案；`Qoder` 到期第 `4` 天 `18` 小时 `7` 分（保留上期小时位）。
> ⚠️ **本期实抓规模**：清单 **`205` 个去重端点（`207` 次请求）** —— 首轮 `200` **`153`（`73.9%`）** / `000` `27` / `429` `11` / `404` `11` / `403` `3` / `412` `1` / `301` `1`；**重试后 `200` `172`（`83.9%`）、`000` `17`、`404` `11`、`403` `3`、`412` `1`、`301` `1`**；**新增 `6` 个端点，`5` 个 `200`**（`autoclaw_m11w9` 为 `404`）。`HF` 端点本轮 `0` 个 `429`。
> 与 001–101 期的关系：**只做增量与纠错，不重复已固化内容**。**本期纠错 5 条（第五章）**、**补入避坑 4 条：439–442**。**日期一律按原文写 `12/16` / `12/17`，不按刊期写。**
> ⚠️ **第 `102` 期**：十节结构不动；**`4.1` 新增 `1` 行**（七牛云 `Conatus`）→ `71 → 72` 行；**`4.2` 补入 `2` 行**（`Perplexity Hydra 1 Flash`、`Gemini Live 1` / `Live Duplex 1`）→ `67 → 69` 行；总账 `209 → 211` 条、`deadlines.csv` `280 → 283` 条。**`fal` 行由 `🟠` 改回 `🟢`（领取日顺延至 `12/21`）。**

---

"""

SUMMARY = """## 摘要（3 秒版）

- **本期头条（`OpenRouter` 全量 `473 → 472`：进 `1` / 出 `2` / 留 `470`；免费池三格各 `−1`）**：`max_price=0` **`17 → 16`**、`:free` **`14 → 13`**、`prompt=0` **`18 → 17`**、`:batch 89`、`:tee 13`。进 `meta/muse-ember-1.1`（`$0.07`/`$0.35`、缓存读 `$0.002`、`1,048,576` 上下文 / `943,718` 最大输出、`text+image+file+audio+video → text`、`created` 到 `12/8 22:53` 北京、`is_open_weight: false`）；出 `meta/muse-ember-1.1:free`（免费池唯一出项）与 `qwen/qwen3.8-flash-next`（`101` 期刚进、`created 12/16 04:32`，一天即撤）。**「付费 `id` 进、同门 `:free` 出」= 免费档换付费档、净流出 `1`**（避坑 `439`）。
- **本期第二条（同抓次 `20` 条价目变动：`deepseek-v4.1-flash-1214` 平台价砍到 `$0.034`/`$0.46`，`6` 段 `overrides` 清零）**：`$0.15 → $0.034`（`−77.3%`）、`$0.60 → $0.46`（`−23.3%`）、缓存读 `$0.003 → $0.009`（`+200%`）；`~deepseek/deepseek-flash-latest` 同价同删表。`0813` 与 `~deepseek/deepseek-pro-latest` 从 `$0.66`/`$1.98` 翻倍到 `$1.32`/`$3.96`（`+100%`）；`v4-pro` 输入 `$0.5105 → $0.8882`（`+74.0%`）；`glm-5.1` `$0.9394`/`$2.9524 → $1.4`/`$4.4`（`+49.0%`）；`nemotron-3-ultra-550b` `−40.0%` / `−45.5%`；`beam-1.0-501b` `−58.3%` / `−60.0%`；`qwen3.5-35b-a3b` `−56.7%` / `−25.0%`；`1214:batch` 输出 `$0.20 → $0.15`、缓存读归 `0`。**官方 `deepseek` 价目表 `29,608` 字节不变、`0.034` `0` 命中 —— 这是平台侧价，不是厂商降价**（避坑 `440`）。
- **本期第三条（`AIHOT` `54` 项（`−1`）/ `¥810`（`+2`）：项减额升，新增「七牛云 `Conatus` 每天免费用 `1` 亿 Token」）**：页 `187,627 → 185,455`（`−2,172`）、`dateModified 2026-12-17T04:41Z`、`今天截止` **`0` 张**、`41` 张标 `12月17日核实`、卡册 `54` 张。逐条：撤 `6`（其中 `4` 张同名重算：`Nace Drex` 新人/每月 `¥33 → ¥34`、`Zed` `¥33 → ¥34`、`Rime` `¥335 → ¥336`；**真撤 `2` 张 `TRAE` 卡**：`国内版 Kuka-T`（今日 `12:00` 过期）、`国内版 MiniMax M4`（昨夜 `23:59` 过期））；新增 `5`（`4` 张重算卡 + `七牛云 Conatus`，`12月17日核实`、`到 12月31日`）。`4` 张卡各 `+1` 而总额只 `+2` → **只引页面自报**（避坑 `442`）。
- **本期第四条（`HF` 回补第 `5` 期：`27` 单位 `+224,340`，`23` 涨 `4` 跌；`Qwen4` 的 `GGUF` 破 `9,000` 万）**：`3,503,622 → 3,727,962`、`likes` `33,327 → 33,943`（`+616`；`15` 涨 `12` 平 `0` 跌）。增量前三：`Qwen4-35B-A3B-FP8` `+78,123`（`231,550 → 309,673`）、`Ternary-Bonsai` `+61,733`（`1,677,323 → 1,739,056`）、`Qwen4` `+24,092`（`331,870 → 355,962`）；随后 `MiniCPM5-GGUF` `+19,410`、`Inkling-2-Mini` `+16,960`。四个下跌：`LongCat-2.5` `−162`、`ERNIE-Base` `−152`、`LongCat-2.0` `−79`、`ERNIE-Base-BF16` `−68`。`DeepSeek-1214` 单列仓 `22,018 → 44,508`（`+22,490`）、`likes 3,395`（`+478`）；`GGUF` 合计 **`95,950,168`**（`+6,150,003`）、`unsloth` **`33,426,285`**（`+1,567,891`）= 官方仓 `355,962` 的 `93.9×`。
- **本期第五条（`Perplexity` 开放 `Hydra 1 Flash` 权重；`Gemini Live 1` / `Duplex 1` 免费层可用）**：`perplexity-ai/hydra-1-flash`，`321B` MoE（`288` 专家取 `8`）、由 `zai-org/GLM-5.3-Flash` 经纯 RL 后训练（`rank-32 LoRA`、`CISPO`、约 `212B` tokens / `12,000` 沙盒 / `1,000` 张 `GB300`）、`MIT`、`FP8-GPTQ`；`created 12/15 21:06Z`（北京 `12/16 05:06`）**落在 `101` 窗口内、`101` 期漏登 → 本期补登 `4.2`**。`Gemini API` `12-16` changelog：`gemini-live-1` GA（免费 + 付费层）、`gemini-live-duplex-1` `v1beta`（免费 + 付费层、并发按档限）；经 `AIHOT` 条目转引官方原文，本机未直抓。
- **本期第六条（`fal` 的 `250` 段领取日 `12/14 → 12/21`；`Qoder`、`OpenCode`、`Antigravity`、`Astra`）**：`fal` 页 `530,065`（`+8,655`），可见文本 `December 14` `2 → 0`、`December 21` `0 → 2`、`250` `3` / `January 31` `2` / `720p` `4` 不变 → **顺延一周、不是关活动**（避坑 `441`）。`Qoder` 两版 `866,662` / `619,504`（`+3,365` / `+753`，**不再同值**），`.com` 版新增「极致（`Ultimate`）」档位限时免费与折扣。`OpenCode` `129,063`（`+12,030`），`11` 个 `-free` 不变，新增 `Transcription 7` + `Speech 6` = `13` 个**付费**模型（官方逐字「不在 `/models`、免费档与 `Go` 都不含」）。`Antigravity` `/pricing` 连续第 `3` 期 `200`（`205,495` 字节同值、md5 变）、`ag_home` `229,536`（`+108`）；`Astra` 第 `6` 天 `Free` `0`、`Devin` 同字节、`pricing` `404` 第 `7` 期。

---

"""

CH1 = """## 一、AI 免费内容发布（分发入口线）

### 1. 🔴 `OpenRouter` 全量 `472`（进 `1` / 出 `2`）：免费池三格各 `−1`，`Muse Ember 1.1` 付费进、同名 `:free` 出

**一手**：`openrouter.ai/api/v1/models` 全量 `472` 条（`id` 已落盘）＋ `?max_price=0`（`16` 条）/ `:free`（`13` 条）/ `:batch`（`89` 条）/ `:tee`（`13` 条）；`prompt=0` 从全量 `pricing` 实算 `17` 条。

| 口径 | `101` | `102` | 变化 |
| --- | --- | --- | --- |
| 全量 | `473` | **`472`** | **进 `1` / 出 `2` / 留 `470`** |
| `max_price=0` | `17` | **`16`** | **`−1`** |
| `:free` | `14` | **`13`** | **`−1`** |
| `prompt=0`（实算） | `18` | **`17`** | **`−1`** |
| `:batch` | `89` | `89` | `0` |
| `:tee` | `13` | `13` | `0` |

**第一件：免费池第一次「净流出」。** 三条零价口径本期同步 `−1`，且**唯一出项是同一条 `meta/muse-ember-1.1:free`**；`101` 期以前这里是「只进」或「平」，本期是第一次三格同时减少。

**第二件：进的是付费档、出的是同门免费档。** 新增 `meta/muse-ember-1.1`（`Meta: Muse Ember 1.1`）：

| 字段 | 读数 |
| --- | --- |
| 价格（每百万 token） | `prompt $0.07` / `completion $0.35` / 缓存读 `$0.002` |
| 上下文 / 最大输出 | `1,048,576` / `943,718`（`top_provider`） |
| 模态 | `text+image+file+audio+video → text` |
| `created` | `1796741635`（北京 `12/8 22:53`） |
| 其他 | `is_moderated: true`（`top_provider`）、`is_open_weight: false` |

同一次抓取里 `meta/muse-ember-1.1:free` 已不在目录 —— **同一模型「付费 `id` 上、`:free` `id` 下」**，不是模型下架、也不是额度收回（避坑 `439`）；`created` 是 `12/8`，说明这条 `:free` 至少挂过八天（避坑 `441` 同族：**`created` 不是上架日，进退要看抓次 diff**）。

**第三件：`qwen/qwen3.8-flash-next` 只活了一天。** `101` 期新增的付费条目（`created 12/16 04:32`、`$0.15`/`$0.50`、`262,144`、`text+image+video → text`）本期已不在全量；它从未进过免费池，与免费三格的 `−1` 无关 —— **`全量 −1` 与 `免费 −1` 是两条线**。

**边界**：① `OpenRouter` 目录是平台侧口径，不是厂商定价；② `max_price=0`、`:free`、`prompt=0`、`:batch`、`:tee` 是五种切片，`:free 13` 里没有 `lyria-4` 那三条（它们按次收费、只在 `max_price=0`）；③ `scaledown/toolcall-fast:free` 存活第 `3` 期、`z-ai/glm-5.3:free` 仍在；④ 单次快照，随时可再变。

---

### 2. 🔴 同抓次 `20` 条价目变动：`1214` 降到 `$0.034`/`$0.46` 并撤掉 `6` 段 `overrides`

**一手**：同一次 `openrouter.ai/api/v1/models` 全量 `472` 条与 `101` 期全量逐字段比对（`20` 条 `pricing` 变动；另有 `273` 条 `benchmarks` 刷新、`10` 条 `supported_parameters`、`9` 条 `top_provider`、`5` 条 `description` 变化）。

**第一件：`1214` 的平台价从官方价再砍一半多，并把峰谷表整段撤掉。**

| `id` | 输入 / 百万 | 输出 / 百万 | 缓存读 | 变化 |
| --- | --- | --- | --- | --- |
| `deepseek/deepseek-v4.1-flash-1214` | `$0.15 → $0.034` | `$0.60 → $0.46` | `$0.003 → $0.009` | `−77.3%` / `−23.3%` / `+200%`；`overrides` **`6 → 0`** |
| `~deepseek/deepseek-flash-latest` | 同价 | 同价 | 同价 | 别名同步 |

`101` 期该条刚从 `$0.08`/`$0.10` 改回官方价 `$0.15`/`$0.60` 并补 `6` 段峰谷表；本期**基础价直接压到 `$0.034`/`$0.46`、`overrides` 字段不再存在**。官方页 `deepseek_pricing.html` 仍 `29,608` 字节、`0.034` `0` 命中 —— **不是厂商调价，是平台侧价格**（避坑 `440`）。

**第二件：`DeepSeek` 家族其余方向相反。** `deepseek/deepseek-v4-pro-0813` 与 `~deepseek/deepseek-pro-latest`：`$0.66`/`$1.98` → `$1.32`/`$3.96`（`+100%`），缓存读 `$0.022 → $0.044`；`deepseek/deepseek-v4-pro` 输入 `$0.51052 → $0.888188`（`+74.0%`）、输出 `$1.5804 → $1.5082`（`−4.6%`）；`1214:batch` 输出 `$0.20 → $0.15`（`−25%`）、缓存读 `$0.002 → 0`（输入仍 `$0.05`）。

**第三件：其余主要变动（同一抓次，每百万 token）。**

| `id` | 输入 | 输出 | 变化 |
| --- | --- | --- | --- |
| `z-ai/glm-5.1` | `$0.9394 → $1.4` | `$2.9524 → $4.4` | `+49.0%` / `+49.0%`（缓存 `$0.26`） |
| `qwen/qwen3.5-35b-a3b` | `$0.15 → $0.065` | `$1.0 → $0.75` | `−56.7%` / `−25.0%` |
| `reflection/beam-1.0-501b-a23b` | `$0.3 → $0.125` | `$1.0 → $0.4` | `−58.3%` / `−60.0%` |
| `nvidia/nemotron-3-ultra-550b-a55b` | `$0.5 → $0.3` | `$2.2 → $1.2` | `−40.0%` / `−45.5%` |
| `qwen/qwen3-vl-235b-a22b-instruct` | `$0.2 → $0.21` | `$0.88 → $1.9` | `+5.0%` / `+115.9%` |
| `qwen/qwen3.5-397b-a17b` | `$0.6 → $0.45` | `$3.6 → $3.0` | `−25.0%` / `−16.7%`（缓存读 `+83.3%`） |
| `google/gemma-4-26b-a4b-it` | `$0.0765 → $0.09` | `$0.2295 → $0.27` | `+17.6%` / `+17.6%` |
| `moonshotai/kimi-k3.1-pro` | `$0.21 → $0.207` | `$8.1` 不变 | `−1.4%`（缓存 `$0.18 → $0.178`） |
| `juice/juice-1` | `$0.004 → $0.0032` | `$0.022 → $0.0176` | `−20.0%` / `−20.0%` |
| `qwen/qwen4-35b-a3b` | `$0.024 → $0.02` | `$0.144 → $0.15` | `−16.7%` / `+4.2%`；缓存读字段被删 |
| `qwen/qwen3-next-80b-a3b-instruct` | `$0.09 → $0.10` | 不变 | 新增缓存读 `$0.07` |
| `meta/muse-spark-1.3` | token 价不变 | — | 新增 `web_search $0.0025` |

**读法**：`20` 条里 `18` 条改了输入价（**`7` 涨 `11` 跌**），另 `2` 条只动输出价或字段（`1214:batch`、`muse-spark-1.3`）。上涨集中在 `DeepSeek-0813`、`GLM-5.1`、`qwen3-vl`；下跌集中在 `1214`、`qwen3.5-35b`、`beam`、`nemotron-3-ultra`。

**边界**：① 平台价与官方价是两条线；② 同一 `deepseek` 前缀下 `1214` 降、`0813` 翻倍；③ `overrides` 消失只说明平台这一抓次没有峰谷段，不代表官方价目表变了；④ `benchmarks` 大面积刷新（`273` 条）**不引用其分数**；⑤ 20 条是同一抓次快照。

---

### 3. 🟡 `Perplexity` 开放 `Hydra 1 Flash` 权重 —— `101` 窗口内漏登、本期补登

**一手**：`hf-mirror.com/api/models/perplexity-ai/hydra-1-flash`（`200`）＋ `README.md`（`3,490` 字节）＋ `?author=perplexity-ai`（`200`）＋ `AIHOT` 条目（`2026-12-16T17:11:18Z`，转 `x.com/perplexity_ai` 帖与论文 PDF 链接）。

| `HF` 字段 | 读数 |
| --- | --- |
| 仓库 | `perplexity-ai/hydra-1-flash` |
| `createdAt` / `lastModified` | `2026-12-15T21:06:56Z`（北京 `12/16 05:06`） / `2026-12-16T16:36:43Z` |
| `license` / `gated` | `mit` / `false` |
| 参数（`safetensors.total`） | `321,323,031,390`（`F8_E4M3` `314.4B` + `BF16` `6.9B` + `F32` `0.3M`） |
| 体积 / 文件 | `usedStorage 328,357,965,387 B`（约 `328 GB`）· `74` 个文件 |
| `base_model` | `zai-org/GLM-5.3-Flash`（另带 `base_model:quantized:...` 标签） |
| `downloads` / `likes` | `2` / `32`（`?author=` 列表里显示 `likes 10`） |

**第一件：`321B` 的 MoE，由 `GLM-5.3-Flash` 后训练而来，不是从零训。** README 逐字：`a 321B-parameter MoE model (8 of 288 experts active per token) post-trained from GLM-5.3-Flash with large-scale asynchronous reinforcement learning for single-agent and multi-agent web research`；方法 `Pure RL post-training (rank-32 LoRA, CISPO ...)`；规模 `About 212B trained tokens across 12,000 sandboxes on 1,000 NVIDIA GB300 GPUs (about 5 days)`；权重是 `Merged FP8-GPTQ quantized weights`。

**第二件：多智能体靠「共享留言板」协作。** README 逐字：`Peers share the same policy weights, execute web searches and code in a JavaScript sandbox, and coordinate asynchronously over a shared message board.`；自带 Rust CLI `hydra-harness`（`cargo install --locked --git https://github.com/perplexityai/hydra.git hydra-harness`），示例 `hydra chat --model perplexity/hydra-1-flash --peers 4 --allow-shell`；可配 `vLLM` / `SGLang` 本地起 FP8-GPTQ。

**第三件：两类评测要分开读 —— 自报 `WANDR` 与第三方 `Vals AI`。** 自报：单智能体（`K=1`）在同等 effort 下比 `GLM-5.3-Flash` 高 `>35` 个百分点、高于 `Claude Sonnet 5.5`、与 `Claude Opus 5.5` 持平而单任务成本更低；`K=1 → K=4` 均值 `65.5% → 80.6%`、建模延迟 `97 → 69.3` 分钟，零样本推广到 `K=8` / `K=16`。第三方（`Vals AI`，标注 `as of December 16, 2026`）：`Legal Research Bench v2` 上为 **`#1 open-weight` 模型**，`55.77% @ $0.09`（`GLM-5.3-Flash` `47.60% @ $0.23`）；`Finance Agent v2.1` `63.52% @ $0.06`（`60.59% @ $0.07`）。**分数与价点按两家各自原文引用，不换算、不排名外推。**

**边界**：① `created` 落在 `101` 期窗口（`12/15 12:45 → 12/16 12:50`）内、`101` 期未记 → 本期补登，见第五章纠错第 `1` 条；② `downloads 2` 只有一天，`likes 32` 也是首日；③ 权重是合并后的 `FP8-GPTQ`、不是原始精度；④ 自报分数未复现，`Vals AI` 分数是榜单方口径；⑤ 论文 PDF 与 harness 未实跑；⑥ 许可 `mit`。

---

### 4. 🟡 本期发布、但**本期不免费**的三件（只登记、不进免费索引）

- **`OpenAI` `Skydive`（`$100`/月）**：`openai.com/news` 列表 `Meet Skydive · Product · Dec 14, 2026`（`publicationDate 2026-12-14T18:00Z` ＝ 北京 `12/15 02:00`），`openai.com/pricing` 页出现 `Skydive` `1` 处；**官方公告页未直抓**（只到列表 + 定价页标注）。`AIHOT` 首页描述：电脑操作 Agent、`30 FPS` 推流桌面、最快档比旧版快 `26` 倍、`100` 美元/月订阅，并称发布不到 24 小时被逆向、出现开源平替 `Freefall` 与 `Opensky`（**聚合层口径、未核实**）。**无免费档 → 不进 `4.1`/`4.2`。**
- **腾讯混元 `Hy Image3.5` 正式版**：`hunyuan.tencent.com` 页本机只取到 `6,318` 字节壳 → 经 `AIHOT` 条目（`2026-12-16T02:03:35Z`，原文 `hunyuan.tencent.com/research/100154`）读到：相较 9 月 `preview` 版提升可控性、一致性、画质，新增**视觉指代**（框选、涂抹、箭头、草图局部改）、**透明图**（图层拆分与编辑）、**组图**（一次生成一组同风格）与 `Agentic 生成`（拆深度图、法线图、掩膜等素材）；腾讯云 API 生成 `2K` 图**中国 `0.2` 元/张、国际 `0.032` 美元/张**；官方自承在指令遵循与画面美感上与 `GPT-Image 2.6-sunburst-max` 仍有差距。**付费 API，不是免费额度。**
- **`Meta` `Muse Video 2` / `Muse Image 2`**：官方博文 `about.fb.com`（经 `AIHOT` 条目 `2026-12-16T10:00Z`）：`Muse Video 2` 可生成最长 `30` 秒、音画同步的单片段，支持多场景拼接、片段延伸、关键帧编辑；`Muse Image 2` 主打更真实的生成与编辑，在 `Muse` 与 `Meta AI` 内提供。**未核到免费额度口径** —— 只作线索。

---

"""

CH2 = """## 二、免费内容生成工具（本期增量）

### 1. 🟡 `AIHOT` `54` 项（`−1`）/ `¥810`（`+2`）：项减额升，新增「七牛云 `Conatus` 每天 `1` 亿 Token」

**一手**：`aihot.news/free-tokens`（`200` / **`185,455` 字节**，`101` 期 `187,627`，`−2,172`）＋ 页面 `application/ld+json` 的 `ItemList`（`54` 条逐条比对）＋ `dateModified 2026-12-17T04:41:00Z`（北京 `12/17 12:41`，窗口内）。

| 指标 | `101` | `102` | 变化 |
| --- | --- | --- | --- |
| 项数 | `55` | **`54`** | **`−1`** |
| 折算总额 | `¥808` | **`¥810`** | **`+2`** |
| 页字节 `wc -c` | `187,627` | `185,455` | `−2,172` |
| 卡册（个人收藏计数） | `55` | `54` | `−1` |
| 标「今天截止」 | `1` | **`0`** | `−1` |
| 「今天还能领」 | `2` | `2` | `0` |

**第一件：撤 `6` / 新增 `5`，其中 `4` 对是「同一张卡改了折算」。**

| 类型 | 条目 | 读数 |
| --- | --- | --- |
| 同名重算 | `Nace AI · Drex 新人 5 美元…` / `Nace AI · Drex 每月 5 美元…` / `Zed 14 天试用…` | `≈¥33 → ≈¥34`（三张各 `+1`） |
| 同名重算 | `Rime 每月 50 美元语音…` | `≈¥335 → ≈¥336`（`+1`） |
| 真撤 | `字节 TRAE · TRAE 国内版新用户限时免费用 MiniMax M4（免费）` | `validThrough 2026-12-16T15:59Z` ＝ 北京 `12/16 23:59`（昨夜过期） |
| 真撤 | `TRAE 国内版限时免费用 Kuka-T（免费）` | `validThrough 2026-12-17T04:00Z` ＝ 北京 `12/17 12:00`（今日中午过期） |
| 新增 | `七牛云 Conatus 每天免费用 1 亿 Token（免费）` | `validThrough 2026-12-31T15:59Z`、`seller 七牛云`、`qiniu.com/ai/free-models/conatus-2026` |

**第二件：`¥810` 与逐卡加总对不上，只引页面自报。** `4` 张重算卡各 `+1`（合计 `+4`），页面自报总额只 `+2`；被撤的两张与新增的一张都标「免费」。**不推「总额 = 逐卡相加」、不替它配平**（避坑 `442`）。

**第三件：今天 `0` 张「今天截止」，核实日标签 `41` + `6`。** `41` 张标 `12月17日核实`、`6` 张仍标 `12月16日核实`（上期是 `43` + `5`）；`微信小程序` 卡仍在（`到 12月31日 · 12月16日核实`）；`七牛云 Conatus` 卡写 `部分模型 · 要实名 · 无需充值 · 每日零点重置 · 用尽停用 · 到 12月31日 · 12月17日核实`。

**边界**：① `¥` 是聚合页自报折算、不是可提现余额；② 「卡册」是登录用户的个人收藏数；③ 同名重算说明按 `Offer.name` 全串比对；④ `AIHOT` 只作线索与卡片文案，原始活动口径见第三章第 `1` 条与各家官方页。

---

### 2. 🟢 `freellm.net` **`524` / `301` / `31` / `445`**：三格各 `+3`，`Providers` 平，页字节 `−304`

**一手**：`freellm.net`（`200` / **`175,654` 字节**，`101` 期 `175,958`，`−304`）。

| 指标（`hero-stat` 标签） | `101` | `102` | 变化 |
| --- | --- | --- | --- |
| `Models Tracked` | `521` | **`524`** | `+3` |
| `Free & Online` | `298` | **`301`** | `+3` |
| `Providers` | `31` | **`31`** | `0` |
| `No Credit Card` | `442` | **`445`** | `+3` |

**第一件：上一期四格全平（`521/298/31/442`），本期三格同涨 `+3`。** 名录确实补进三条（`Models Tracked`、`Free & Online`、`No Credit Card` 同步 +3、`Providers` 不动）。

**第二件：页字节反而 `−304`。** 计数与字节不同源，仍不能互推；**三格 `+3` 只证明名录更新，不证明各家免费额度有变**。

**边界**：① 第三方名录，不是官方口径；② 计数是页面自报；③ 只读页面，不逐家核对。

---

### 3. 🟡 `Runway` / `Runware`：`Kling` 过期第 `16` 天仍挂；`Runware` 同窗两抓只差 `38` 字节

**一手**：`runway.com/pricing` 两次均为 `200` / **`1,339,039` 字节**（`101` 期 `1,338,959`，`+80`；两次同值、结尾均 `</html>`）；`runware.ai/pricing` 两次：**`845,719`** / **`845,757`** 字节（同窗差 `38`，`101` 期差 `1,259`）。

**第一件：`Runway` 三个横幅逐字不变。**

| 横幅 | 文案（逐字） | `expiresAt` | 状态 |
| --- | --- | --- | --- |
| 企业版 | `Enterprises get up to 2 months of usage free. Sign by 12/31.` | `2027-01-01T05:00:00Z`（北京 `1/1 13:00`） | 生效中 |
| How I AI | `Listeners of How I AI get 25% off their first time subscription with code HOWIAI` | 无 `expiresAt` | 生效中 |
| `Kling 4.0` | `Kling 4.0 is 25% off on every plan through November 30.` | `2026-12-01T05:00:00Z`（北京 `12/1 13:00`） | **已过第 `16` 天仍挂** |

**可见文本计数**：`Kling` `18` 处、`November` `8` 处、`25% off` `6` 处（原始 HTML）；企业版 `up to 2 months` / `Sign by 12/31` 各 `2` 处（可见文本；原始 HTML 双份 `4`/`4`）—— 与 `101` 全同。

**第二件：`Runware` `endsAt` 仍是 `6` 个、日期集合不变。** `2026-12-21T21:00:00Z`、`12-23T16:00:00Z`、`12-10T17:00:00Z`（`pruna-p-video-2-pro-lipsync`，已过）、`12-17T16:00:00Z`、`12-31T23:00:00Z`、`12-30T17:00:00Z`；`pruna` 词频 `29 → 35`（前次 → 第一抓）、`26 → 35`（第二抓），`klingai` `32` 不变。**两次抓取差 `38` 字节（上期 `1,259`）—— 漂移变小但仍在，字节不是版本号。**

**边界**：① 两家都是分发层页面；② 过期横幅留在数组里是常态；③ `endsAt` 两次相同只证明数组没变，不能证明页面全同；④ `Runway` 两次都完整，无半截响应。

---

### 4. 🟡 `OpenCode`：`11` 个 `-free` 不变；新增 `7` 个转录 + `6` 个语音 = `13` 个**付费**模型

**一手**：`opencode.ai/docs/zen`（`200` / **`129,063` 字节**，`101` 期 `117,033`，`+12,030`）。

**第一件：免费段 `11` 个唯一 `id` 逐条不变。** `deepseek-v4.1-flash-free` / `flint-v1.1-free` / `hy4-flash-free` / `iceman-free` / `jev-1.13-free` / `mimo-v2.6-flash-free` / `muse-ember-1.1-free` / `nemotron-3.5-lightning-free` / `nemotron-3.5-super-vl-free` / `subq-savant-1.4-free` / `tidepool-alpha-free`。`Free models` 段文案改写为 `DeepSeek V4.1 Flash 1214 Free is free on OpenCode for a limited time.`（并提 `zero-retention`）—— **`id` 没变，换的是平台侧的模型版本说明**。

**第二件：付费段新增三个 `1214` 档。** `deepseek-v4.1-flash-1214-fast`（`DeepSeek V4.1 Flash 1214 Fast`）、`deepseek-v4.1-flash-1214-ultra-fast`（`… Ultra Fast`）、`deepseek-v4.1-flash-1214`（`DeepSeek V4.1 Flash 1214`）；页面 `DeepSeek V4.1 Flash 1214` 出现 `11` 处。

**第三件：新增整个 `Transcription` 与 `Speech` 两段，共 `13` 个付费模型。**
- `Transcription`（`7`）：`gpt-transcribe` `$0.0045/min`、`grok-voice-transcribe-2.0` `$0.0016667/min`、`gemini-transcribe-1` `$1.25` / `$7.50` 每百万 token、`voxtral-mini-transcribe-3` `$0.0035/min`、`voxtral-small-transcribe-3` `$0.004/min`、`whisper-large-v3` `$0.00045/min`、`whisper-large-v3-turbo` `$0.0002/min`；
- `Speech`（`6`）：`grok-voice-tts-1.0` `$15` / 百万字符、`sonic-3` `$65`、`kokoro-82m` `$0.99`、`voxtral-tts-3` `$13`、`gemini-3.8-flash-tts` `$0.50` / `$9.00` 每百万 token、`gemini-3.8-flash-lite-tts` `$0.50` / `$6.00`（后两个注 `Prices double on January 1, 2027`）。

官方逐字：`They aren't chat models, so they never appear in /models, and the free tier and Go don't include them.` —— **转录/语音不在免费档、也不在 `Go` 内**。页内 `Transcription` `0 → 9`、`Speech` `0 → 9`、`limited time` 仍 `14`、`60% off` 仍 `2`。

**边界**：① 免费段仍 `limited time`、无结束日；② 新增的 13 个是付费项，不因「新上线」进免费池；③ 未实测任何路由；④ 页字节增长主要来自这两段。

---

### 5. 🟢 `fal`：`250` 段领取日从 `12/14` 改成 `12/21`；`2` 段第 `10` 次复核仍在

**一手**：`fal.ai/happy-wan`（`200` / **`530,065` 字节**，`101` 期 `521,410`，`+8,655`）。

| 事实 | `102` 读数 | 与 `101` 比 |
| --- | --- | --- |
| 页字节 | `530,065` | `+8,655` |
| 可见文本 `December 14` | **`0` 处** | `2` 处 → `0` |
| 可见文本 `December 21` | **`2` 处** | `0` → `2` |
| `2 free` / `250` / `January 31` | `1` / `3` / `2` 处 | 全同 |
| `Launch week` / `launch week` / `720p` | `1` / `1` / `4` 处 | 全同 |
| 免费 `2` 段 | **仍在页**（第 `10` 次复核） | 第 `9` 次 |
| `250` 段 `720p` 领取日 | **`by December 21`**（未给时刻） | 上期 `by December 14` |

**第一件：同一句文案把日期改了一周。** 本期逐字 `Everyone on a fal plan by December 21 gets up to 250 more at 720p, to use by January 31.`；另有 `On any fal plan by December 21 When Not included Launch week, from December 7 Use them by January 31 Where fal Agent`。**上期写的「已过 `12/14`」并没有变成关活动 —— 官方把领取日顺延到了 `12/21`**（避坑 `441`）。

**第二件：`2` 段与这一句无关，仍在。** `2` 段属 `launch week`（`Launch week, from December 7`，止日官方一直没给），本期第 `10` 次复核。

**边界**：① `5` 折是限时价、不是免费；② 仅 `480p`；③ 额度不结转；④ 仅在 `fal Agent` 内可用；⑤ 文案日期可改，**不把它当固定截止**。

---

### 6. ⚪ `Qoder`：到期第 `4` 天，`.com` 版新增「极致（`Ultimate`）」档位限时免费与折扣

**一手**：`qoder.com`（`200` / **`866,662` 字节**，`101` 期 `863,297`，`+3,365`）与 `qoder.cn`（`200` / **`619,504` 字节**，`101` 期 `618,751`，`+753`）。

**第一件：两版不再同值。** `098`–`101` 连续三期逐字节相同（`863,297` / `618,751`），本期 `.com` `+3,365`、`.cn` `+753`。`.com` 版可见文本 `极致` `0 → 2`、`Ultimate` `0 → 2`、`限时免费` `17 → 19`、`折扣` `2 → 4`；`.cn` 版 `极致` `0`、`Ultimate` `0`、`限时免费` `15`、`折扣` `2` 全部未动。

**第二件：`12 月 12 日` 与 `已结束` 不变、未摘页。** `.com` 版 `已结束` `8` 处、`.cn` 版 `4` 处，`12 月 12 日` 各 `2` 处（合计 `4`）—— 与 `101` 全同。**新增的「极致」档是另一档的限时免费与折扣，不代表已结束的 `MiniMax M4` 每日限免复活**。

**边界**：① 页不改 ≠ 活动还在；② 已过 `4` 天 `18` 小时 `7` 分（小时位沿用上期、只进天数）；③ 仍按季度复核；④ 新档位口径未逐条读。

---

"""

CH3 = """## 三、常驻免费额度与 API（本期增量）

### 1. 🟢 七牛云 `Conatus`（`qiniu/conatus-free`）：每日 `1` 亿 Token（已实名；单笔 >`100` 元充值后 `10` 亿），活动到 `12/31 23:59`

**一手**：`www.qiniu.com/ai/free-models/conatus-2026`（`200` / **`78,695` 字节**）＋ `AIHOT` `12/17` 新卡（`七牛云 Conatus 每天免费用 1 亿 Token`，`12月17日核实`）。

| 项目 | 原文口径 |
| --- | --- |
| 模型 / 接入 | `qiniu/conatus-free`；`BaseURL https://api.qnaigc.com/v1`；兼容 `/v1/chat/completions` |
| 上下文 / 输出 | `1M` 上下文 · `128K` 最大输出 |
| 标签 | `工具调用` / `深度思考` / `结构化输出` |
| 活动时间 | `2026 年 10 月 24 日 00:00 至 2026 年 12 月 31 日 23:59`（「1024 程序员节 · 限时活动」） |
| 额度三档 | 未登录 / 未认证 **`0`**；已实名 **每日 `1` 亿 Token**；已实名 + 任意一笔 **> `100` 元且已到账**的充值 → **每日 `10` 亿 Token** |
| 计量与重置 | 输入 + 输出 Token 都计、**缓存输入也计入**；每日 `00:00` 重置、**不结转**；同一账号下所有 `API Key` 共享 |

**第一件：这是「每日额度」不是「总量」，且未认证完全不可用。** 页面逐字 `未登录 / 未认证 需先登录并完成实名认证 0 Token`；已认证 `每日 1 亿 Token`；`任意一笔大于 100 元且已到账的充值（多笔不累计）` 后 `每日 10 亿 Token`；`购买资源包或订阅不计入充值门槛`。

**第二件：用尽即拒、不兜底。** 逐字 `免费额度用尽后停止调用，不支持付费续用`、`不扣减账户余额、资源包、订阅额度或积分，也不自动切换模型`、`活动结束后停止调用` —— **活动 `12/31 23:59` 之后即使有余额也不能用**。

**第三件：定位与未核实项。** 官方自述 `聚合多个顶级模型的通用能力，统一 API 即刻接入`；**底层接了哪些模型、各自倍率、是否含缓存折扣，页面未列**；`AIHOT` 卡标 `部分模型 · 要实名 · 无需充值 · 每日零点重置 · 用尽停用 · 到 12月31日 · 12月17日核实`。

**处置**：写入 `4.1` 新行（截止 `12/31`，距今 `14` 天，落 `B` 桶）。**边界**：① 每日清零、不可攒；② 两档额度只差「一笔 >100 元已到账充值」；③ 底层模型未公布；④ 活动结束后不可用；⑤ 未实测调用。

---

### 2. 🔴 `HF` 回补第 `5` 期：`27` 单位 `+224,340`、`23` 涨 `4` 跌；`DeepSeek-1214` 到 `44,508`

**一手**：`hf-mirror.com` 的 `27` 个单位详情（串行、`0` 个 `429`）＋ `DeepSeek-V4.1-Flash-1214` / `Xing-VL2.0-Decision` / `LIVoice-Simul-4B` / `Inkling-2-Mini-Base` / `hydra-1-flash` / 两张 `NVFP4` 单仓 ＋ `?search=Qwen4-35B-A3B-GGUF&limit=200`（打满）＋ `?author=` 十三个组织列表。

| 指标 | `101`（`27` 单位） | `102`（同一 `27` 单位） | 变化 |
| --- | --- | --- | --- |
| `downloads` | `3,503,622` | **`3,727,962`** | **`+224,340`** |
| `likes` | `33,327` | **`33,943`** | **`+616`** |
| 下载涨 / 跌 | `25` / `2` | **`23` / `4`** | 跌面 `+2` |
| 点赞涨 / 平 / 跌 | `16` / `11` / `0` | **`15` / `12` / `0`** | 无下跌 |

**本期增量前八**：`Qwen/Qwen4-35B-A3B-FP8` `+78,123`（`231,550 → 309,673`）、`prism-ml/Ternary-Bonsai-2.5-27B-GGUF` `+61,733`（`1,677,323 → 1,739,056`）、`Qwen/Qwen4-35B-A3B` `+24,092`（`331,870 → 355,962`）、`openbmb/MiniCPM5-15B-A2.5B-GGUF` `+19,410`（`260,029 → 279,439`）、`thinkingmachines/Inkling-2-Mini` `+16,960`（`499,565 → 516,525`）、`openbmb/MiniCPM5-15B-A2.5B` `+7,640`（`61,401 → 69,041`）、`Amazon-FMR/Ergo` `+5,038`（`58,692 → 63,730`）、`baidu/Unlimited-SVG` `+2,934`（`44,080 → 47,014`）。**四个下跌**：`meituan-longcat/LongCat-2.5` `4,806 → 4,644`（`−162`）、`baidu/ERNIE-5.5-Flash-Base` `6,234 → 6,082`（`−152`）、`meituan-longcat/LongCat-2.0` `1,993 → 1,914`（`−79`）、`baidu/ERNIE-5.5-Flash-Base-BF16` `3,482 → 3,414`（`−68`）。

**第一件：涨面收窄、跌面从 `2` 个扩到 `4` 个。** 上期 `25` 涨 `2` 跌，本期 `23` 涨 `4` 跌；`LongCat-2.0` 上期刚回正（`+20`），本期又转跌（`−79`）；`ERNIE-Base` 两仓同向下跌（主仓 `−152`、`BF16` `−68`）—— **`083` 起的规矩仍是不解释、只记方向**。

**第二件：单列仓与补登仓。**
- `deepseek-ai/DeepSeek-V4.1-Flash-1214`：`downloads 22,018 → 44,508`（`+22,490`）、`likes 2,917 → 3,395`（`+478`）、`usedStorage 510,322,201,285 B`、`lastModified 12/14 15:00Z`、`created 12/12 15:40Z`（**仍不计入 `27` 单位合计**）；
- `XingChen-AGI/Xing-VL2.0-Decision-20261215`：`0 → 18` 下载、`likes 0 → 0`；
- `tencent/LIVoice-Simul-4B`：`0 → 47`、`likes 5 → 12`、`lastModified 12/17 09:22Z`、`gated: auto`（README 仍 `401`）；
- `nvidia/Qwen4-35B-A3B-NVFP4`：`7 → 505`、`likes 58 → 147`；`nvidia/Amazon-FMR-Ergo-NVFP4`：`4 → 72`、`likes 5 → 5`；
- `thinkingmachines/Inkling-2-Mini-Base`：`5,783 → 7,124`（`+1,341`）、`likes 458 → 510`（`+52`）；
- 新仓 `perplexity-ai/hydra-1-flash`：`downloads 2` / `likes 32`（见第一章第 `3` 条）。

**边界**：① `downloads` 是近 `30` 天滚动口径；② `likes` 更接近实时；③ `usedStorage` 变动是元数据、不读成「权重变大」；④ 单列仓不并入 `27` 单位；⑤ 四个下跌只记方向、不配原因。

---

### 3. 🔴 `Qwen4` 的 `GGUF`：合计 **`95,950,168`**（`+6,150,003`）破 `9,000` 万；`unsloth` **`33,426,285`** 破 `3,200` 万

**一手**：`?search=Qwen4-35B-A3B-GGUF&limit=200`（`200` 条打满）＋ `unsloth/Qwen4-35B-A3B-GGUF` 详情。

| 口径 | `101` | `102` | 变化 |
| --- | --- | --- | --- |
| `200` 条合计 `downloads` | `89,800,165` | **`95,950,168`** | **`+6,150,003`** |
| 合计 `likes` | `21,688` | `22,887` | `+1,199` |
| `unsloth/Qwen4-35B-A3B-GGUF` | `31,858,394` / `4,052` | **`33,426,285`** / **`4,169`** | `+1,567,891` / `+117` |
| `AtomicChat/…-Uncensored-GGUF` | `12,116,254` / `3,866` | `13,017,502` / `4,095` | `+901,248` / `+229` |
| `OpenUncensored/…-Uncensored-GGUF` | `7,339,557` / `672` | `7,538,632` / `682` | `+199,075` / `+10` |

**第一件：`9,000` 万破了、`3,200` 万也破了。** 合计 `95,950,168`（差 `4,049,832` 到一亿）；`unsloth` 单仓 `33,426,285`。`200` 条里新进 `23` / 移出 `23`；新进前五：`SC117/Qwen4-35B-A3B-abliterated-UD-GGUF` `7,272,867`、`ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF` `5,044,120`、`synthetic0x/Qwen4-35B-A3B-Heretic-GGUF` `4,724,956`。

**第二件：官方仓同向、但量级不同。** 官方 `Qwen/Qwen4-35B-A3B` `355,962`（`+24,092`）/ `10,258` 赞（`+289`）；`-FP8` `309,673`（`+78,123`）/ `1,128`（`+29`）。倍数（同一算法：`unsloth` ÷ 官方主仓）：`33,426,285 ÷ 355,962 = 93.9×`（上期 `96.0×`，`101` 期 `96.0×`）。

**边界**：① `limit=200` 打满，**合计是 `≥ 200` 条的下界**（避坑 `059` 上界对称）；② 头条仓增量与合计增量同向；③ `downloads` 近 `30` 天；④ 倍数只比单仓，不推因果。

---

### 4. 🟢 `Gemini Live 1`（GA）与 `Gemini Live Duplex 1` 在免费层可用 —— `4.2` 新增行

**一手**：本机 `ai.google.dev` / `aistudio.google.com` 超时未取到 → 经 `AIHOT` 条目 `aihot_item_live.md`（`2026-12-16`，转官方 changelog `#12-16-2026`）与 `aihot_item_gemini_vercel.md`（Vercel changelog `12-16`）**转引原文**。

**第一件：两个实时音视频模型都写「免费 + 付费」。** `gemini-live-1` **GA**（`both the Free and Paid tiers`），`gemini-4-live` `remains active` 且**无停用日**；`gemini-live-duplex-1` 在 `v1beta`（`available on both the Free and Paid tiers with tiered concurrent-session caps`）—— **并发会话按档位限量、`not for always-on applications`**。

**第二件：两个模型、两种接入。** `gemini-live-1`：`Live Interactions API`（WebRTC + WebSocket）与 `BidiGenerateContent`（WebSocket）都支持；`70+` 语言、`2,000+` 预置音色。`gemini-live-duplex-1`：只走 `Live Interactions API`（`WebRTC and WebSocket only`）；听、看 `1 FPS` 摄像头 / 屏幕、异步思考、全双工一条时间线；多步工具完成度更强、后台推理口播更顺、长多轮音色更稳。新增端点：`/v1beta/interactions/{id}:webrtc`、`wss://generativelanguage.googleapis.com/v1beta/interactions/live`，配 `auth_tokens`（交互级短期令牌）与 `@google/genai` 的 `InteractionWebRTCTransport`。

**第三件：`Vercel AI Gateway` 同日上架二者。** 模型 `google/gemini-live-1`（轮次式、可选开启思考）与 `google/gemini-live-duplex-1`（全双工：同时看、听、说）；两者支持隐式上下文缓存、`Google Search grounding`、`SynthID` 音频水印、JPEG 帧约每秒一帧视频输入；`Duplex 1` 只收音频与视频（不收文本），按会话时长每秒计费、含视频的秒数费率更高，后台思考另按 token 计，并提示「它持续监听，开麦前要告知用户」。

**处置**：写入 `4.2` 新行（无截止日，落 `D` 桶）。**边界**：① 官方页未直抓、`AIHOT` 与 Vercel 均为转引；② 「免费层可用」≠ 无限量，费率与速率限制在官方 `rate-limits` 页未取到；③ `duplex-1` 仍是 `v1beta`；④ 转录 / 语音段在 `OpenCode` 属付费项，与本条无关。

---

### 5. 🟡 `MiniMax M4` 第 `13` 天：官方仓仍无；定价页 `MiniMax M4` 横幅已撤（`−45,982` 字节）

**一手**：`?author=MiniMaxAI&sort=createdAt&direction=-1&limit=20`（`200`，最新仍是 `MiniMax-H3-Image-PE` `created 11/8`）＋ `?search=MiniMax-M4&limit=20`（`200`，`5` 条全是第三方）＋ `www.minimaxi.com/pricing`（`200` / **`287,045` 字节**，`101` 期 `333,027`，`−45,982`）。

| 第三方仓 | `101` | `102` |
| --- | --- | --- |
| `RoosterGroup/MiniMax-M4-Distill-MiniCPM-V-4.7-1B-test` | `266` | `270` |
| `RoosterGroup/…-test-GGUF` | `3,709` | `3,884` |
| `PreTrainBench/minimax-m4-seed1` | `81` | `87` |
| `PreTrainBench/minimax-m4-seed2` | `246` | `250` |
| `PreTrainBench/minimax-m4-seed3` | `95` | `99` |

**第一件：第 `13` 天，官方仓仍 `0`。** `MiniMaxAI` 组织最新仍是 `MiniMaxAI/MiniMax-H3-Image-PE`（`11/8`、`downloads 6,029`），`M4` 官方权重没有出现；第三方 `5` 仓仍带 `-test` / `seed` 后缀、本期全小涨。

**第二件：官网定价页 `−45,982` 字节，撤的是「`MiniMax M4` 发布」横幅与音乐模型段。** `www.minimaxi.com/pricing`：`MiniMax M4` `2 → 0` 处、`发布` `4 → 2` 处、`已下线` `12 → 6` 处（音乐模型段文案改写）；**`4K` 促销口径未变**：`1660` `2` 处、`2026-11-18` `0` 命中、`4K` `14` 处、`5 折` `4` 处 / `5折` `12` 处。**横幅撤 ≠ M4 下架**（`4.2` 的 `H3-Image` 行仍按在架记录）。

**边界**：① 第三方 `5` 仓不是官方权重；② 官方只给过「发布」、没有开源时间表；③ 字节跨期不做相等判断、跨页不可比；④ 第二版至 `12/17` 为第 `29` 天。

---

### 6. 🟢 `Antigravity` `/pricing` 连续第 `3` 期 `200`（字节同值、md5 变）；`Astra` 第 `6` 天 `Free` 仍 `0`；`Devin` 同字节

**一手**：`antigravity.google/pricing`（`200` / **`205,495` 字节**，与 `101` 同值、md5 `6a566e14… → d412f6ca…`、正文逐词相同）＋ `antigravity.google/`（`200` / **`229,536` 字节**，`+108`）＋ `openai.com/index/introducing-gpt-6-3-astra/`（`200` / **`609,066` 字节**，`+11,294`）＋ `openai.com/pricing`（`891,654`，`+15,647`）＋ `docs.devin.ai/desktop/models`（`742,674` 字节同值、md5 变）。

**第一件：免费档仍是 `$0/month` + `1` 个模型。** `/pricing` `data-tier="freeAndPlus"`、`$0/month`、`Models included` 只 `1` 个 `Gemini 4 Hydrogen`、`Baseline agent quota refreshed weekly`；`Will be removed` 仍 `0` 处；页头 `Gemini 4 Neon and Orchestrator now in Google Antigravity`（`Read post` `1` 处）、`Neon` `9` / `Carbon` `8` / `Orchestrator` `7` / `Claude` `12` 处均同值。**配额仍无数字（第 `24` 期）。**

**第二件：首页 `+108` 字节，多出的是 `Deep dives`。** `ag_home` `229,428 → 229,536`，`Deep dives` `2 → 4` 处；`Read post` `1`、`Neon` `2` 不变。**首页字节不替代定价页读数。**

**第三件：`Astra` 第 `6` 天、`Devin` 同字节。** `Astra` `609,066` 字节（`+11,294`）：`Free` / `free` 仍 `0` 命中、`Plus` `4` 处（原始 HTML）/ `2` 处（可见文本）、`Pro` `10`、`$8` `3`、`$40` `1`；`openai.com/pricing` `891,654`（`+15,647`）出现 `Skydive` `1` 处。`Devin` 页 `742,674` 同值（md5 变）：`through December 8` `2` 处、`no end date` `6` 处；`docs.devin.ai/pricing` 仍 `404`（第 `7` 期）。

**边界**：① 免费档「1 个模型」只按 `Models included` 计数；② 横幅与 `Deep dives` 是公告位；③ `Devin` 试用档文案仍是将来时；④ `pricing` `404` 已第 `7` 期，不当作「定价页改版」。

---

### 7. 🟡 `AutoClaw`：`M11W8` 第 `3` 天、`M11W9` 首日均 `404`；索引 `72,494` 字节六期同值

**一手**：`autoclaw.zhipuai.cn/blog/news`（`200` / **`72,494` 字节**，与 `097`–`101` **六期同值**）＋ `M11W5`–`M11W9` 全 `404`（各 `19,028` 字节同一 `404` 页）。

**第一件：`M11W8`（`12/14`–`12/20`）前三天没有发布，`M11W9`（`12/21` 起）首日也 `404`。** 索引页列表仍只到 `M11W4`；`M11W5` `404` 已第 `26` 期。**写法仍是「公开发布缺席」，不写「停办」。**

**边界**：① 只能核到「公开博客没有」；② 周序号按 `M11Wn` 递增推；③ `M11W9` 首日 `404` 只记事实、不预判整周；④ 国内站与小红书两线不同源。

---

"""

