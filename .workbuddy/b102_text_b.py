# -*- coding: utf-8 -*-
"""102 期正文文本（下）：五 / 六 / 七 / 八 / 九 / 脚注模板 / 新增 4.1、4.2 行。"""

CH5 = """## 五、本期纠错清单（对 101 期）

1. **`101` 期窗口内漏登 `perplexity-ai/hydra-1-flash`。** `created 2026-12-15T21:06:56Z`（北京 `12/16 05:06`）落在 `101` 期窗口（`12/15 12:45 → 12/16 12:50` 北京）内，`lastModified` 到 `12/16 16:36Z` 才停；`101` 期三章与 `4.2` 均未出现。**处置：`102` 补入 `4.2` 一行并在第一章第 `3` 条展开；按「漏登」记，不算本期新发布。**
2. **`fal` 的 `250` 段：`101` 期把「文案日」写成了「已过」。** `101` 期逐字写「`250` 段 `720p` 按 `by December 14` 文案已过、页仍未写过去时」；本期同一句改为 `by December 21`（可见文本 `December 14` `2 → 0`、`December 21` `0 → 2`）。**处置：`102` 起写「领取日（文案可改）+ 页未关」，不再当成确定截止；`4.1` 该行由 `🟠` 改回 `🟢`。**
3. **`101` 期 `Runway` 企业版行内两个天数自相矛盾。** 同一行写 `距今 15 天` 又写 `距截止 21 天` —— `12/16 → 12/31` 只有 `15` 天，`21` 天无出处（此前每期机械 −1）。**处置：`102` 起只写一个数：`距今 14` / `距截止 14` 天。**
4. **总账正文两处旧数没跟头部一起改。** `101` 期把 `条目数` 写成 `209`，但《常驻权益总账》正文仍写「这 `202` 条里……其余 `142` 条」与「## 一、全量表（`202` 条 · 按原文顺序）」。**处置：`ledger102.py` 一并改为 `211` 条（`4.2` 列 `69` 条、其余 `142` 条）。**
5. **`101` 期 `Astra` 行 `Plus 4 处` 未标口径。** 该数是原始 HTML 计数（含脚本），可见文本只有 `2` 处（`101` / `102` 两期同数）。**处置：`102` 起双写「原始 HTML `4` / 可见文本 `2`」，其余整页词频同步按双口径记录。**

---

"""

CH6 = """## 六、避坑提示（本期补入 4 条：439–442）

- **`439` `:free` 退出 + 付费 `id` 新进 ≠ 下架。** `meta/muse-ember-1.1:free` 从 `:free` 池消失的同一次抓取里，付费 `meta/muse-ember-1.1`（`$0.07`/`$0.35`）进了目录；它的 `created` 是 `12/8 22:53` 北京。**先看「同名付费 `id` 有没有进」再决定写「下架」还是「换档」；`created` 只说明模型何时建仓，不说明哪天上架、哪天下架。**
- **`440` 平台价可以低过官方价，且 `overrides` 会整段消失。** `deepseek/deepseek-v4.1-flash-1214` 本期 `$0.15`/`$0.60 → $0.034`/`$0.46`、`6` 段峰谷表全部撤掉；官方 `deepseek_pricing.html` 仍 `29,608` 字节、`0.034` `0` 命中。**写「DeepSeek 降价」前先看厂商页；`prompt`/`completion` 只是该平台该抓次的价，`overrides` 有无也只对那一抓成立。**
- **`441` 文案里的日期会被改：`by December 14` → `by December 21`。** `fal` 同一句从 `Everyone on a fal plan by December 14 gets up to 250 more…` 改成 `…by December 21…`（`December 14` `2 → 0`、`December 21` `0 → 2`）。**「按文案已过」只说明当时那句写了什么；倒计时要用「页未关 + 当前文案日期」两个字段，且不要把文案日写成「截止」。**
- **`442` 聚合页的折算总额可以 ≠ 逐卡加总。** `AIHOT` `¥808 → ¥810`（`+2`），而 `4` 张同名卡各 `+1`（合计 `+4`），撤掉的两张与新增的一张都标「免费」。**只引页面自报的数，不替它配平、不倒推单卡折算价。**

---

"""

CH7 = """## 七、按任务选型速查（延续 101 期 · 本期改 `19` 行）

| 你想要 | 选这个 | 本期变化 | 边界 |
| --- | --- | --- | --- |
| **零成本调 API、要免费池** | `OpenRouter` `:free` 池 | **`13` 条（`14 → 13`）：唯一出项 `meta/muse-ember-1.1:free`、无免费新进；三格同降（`16/13/17`）** | **首次净流出；付费 `id` 进、`:free` 出（换档非下架）；`max_price=0` 含按次的 `lyria-4`** |
| **按平台低价调 DeepSeek 新 Flash** | `OpenRouter` `deepseek/deepseek-v4.1-flash-1214` | **`$0.034`/`$0.46`（`−77.3%`/`−23.3%`）、缓存读 `$0.009`、`overrides` 清零** | **平台侧价，官方仍 `$0.15`/`$0.6`；无峰谷段** |
| **按官方价核 DeepSeek** | `docs.deepseek.com` 价目页 | **`29,608` 字节未变、`0.034` `0` 命中** | **闲时 `$0.15`/`$0.6`、峰时 `$0.3`/`$1.2` 未动** |
| **跑 DeepSeek 批处理** | `deepseek/deepseek-v4.1-flash-1214:batch` | **输出 `$0.20 → $0.15`（`−25%`）、缓存读归 `0`** | **输入仍 `$0.05`；`batch` 不是五折** |
| **要便宜的 GLM** | `z-ai/glm-5.1` | **`$1.4`/`$4.4`（`+49.0%`）、缓存 `$0.26`** | **一夜回涨；与 `100` 期前同价** |
| **零成本调国产大模型** | `z-ai/glm-5.3:free` | **存活第 `4` 期；`$0/$0`、`1M`** | **随时可摘** |
| **开源研究型 agent 模型** | `perplexity-ai/hydra-1-flash` | **补登：`321B` MoE、`MIT`、`FP8-GPTQ`、`328 GB`；`2` 下载 / `32` 赞** | **自报 `WANDR` 分数未复现；Vals 排名是榜单口径；`101` 漏登** |
| **本地跑多智能体 research** | `github.com/perplexityai/hydra` | **`hydra-harness`；`--peers 4`** | **未实跑；需自备权重/推理引擎** |
| **实时语音 / 全双工（免费层）** | `Gemini Live 1` / `Live Duplex 1` | **`12-16`：`live-1` GA、`duplex-1` `v1beta`，免费 + 付费层** | **并发按档限；`duplex` 不适用常驻；未直抓官方页** |
| **国内每日大额免费 Token** | 七牛云 `Conatus`（`qiniu/conatus-free`） | **新登记：已实名每日 `1` 亿；单笔 >`100` 元到账充值 → `10` 亿；到 `12/31`** | **要实名；不结转；用尽即拒；活动结束即停** |
| **写代码、要平台内免费模型** | `OpenCode` `-free` 池 | **`11` 个 `id` 不变；新增 `13` 个转录/语音全是付费** | **免费段 `limited time` 无结束日** |
| **一键跑 `Qwen4`（`4-bit`）** | `unsloth/Qwen4-35B-A3B-GGUF` | **`33,426,285`（`+1,567,891`）破 `3,200` 万；`GGUF` 合计 `95,950,168` 破 `9,000` 万** | **`limit=200` 加满，是下界；`93.9×` 官方仓** |
| **搬官方权重、要可审计** | `Qwen/Qwen4-35B-A3B` | **`355,962`（`+24,092`）；`-FP8` `309,673`（`+78,123`）** | **`downloads` 近 `30` 天口径** |
| **最强国产旗舰、但只能调 API** | **MiniMax `M4`** | **第 `13` 天官方仓仍无；官网定价页 `MiniMax M4` 横幅已撤** | **第三方 `5` 仓是社区；`pricing` 第 29 天无日期** |
| **要一个 $0 的浏览器 agent 额度** | `Google Antigravity` 个人免费档 | **`/pricing` 连续第 `3` 期 `200`、仍 `$0/month` + `1` 个 `Gemini 4 Hydrogen`；`ag_home` `229,536`** | **配额仍无数字（第 `24` 期）；`Deep dives` 是公告位** |
| **国内免费额度、要一页看全** | `AIHOT` Token 羊毛 | **`54` 项（`−1`）/ `¥810`（`+2`）/ 页 `185,455`；新增七牛云 `Conatus` 卡** | **折算自报、不配平；卡册 `54`** |
| **免费 API 名录、要对比** | `freellm.net` | **`524` / `301` / `31` / `445`（三格 `+3`）** | **第三方名录；与页字节不同源** |
| **视频生成、看 fal** | `fal` × `HappyWan` | **`250` 段领取日顺延到 `12/21`；`2` 段第 `10` 次复核仍在** | **`5` 折非免费；`480p`；文案日可改** |
| **视频/图像分发层促销** | `Runway` / `Runware` | **`Kling` 过期第 `16` 天仍挂；`Runware` `endsAt` 仍 `6` 个** | **分发层页；过期横幅留在数组是常态** |

---

"""

CH8 = """## 八、本期信源体系更新

**① 本期新增 `6` 个端点（`5` 个 `200`）：** `autoclaw_m11w9.html`（`404`）、`hf_ergo_nvfp4.json`、`hf_livoice.json`、`hf_nvfp4_qwen4.json`、`hf_xingvl2.json`、`minimax_www_pricing.html`（`200` / `287,045`）。新增主要补两张 `NVFP4`、`LIVoice`、`Xing-VL` 的单仓详情与 `www.minimaxi.com/pricing` 新版路径。

**② 手补 `14` 个端点（不在 `list.txt`，用于本期读数）：** `qiniu_conatus.html`（`78,695`）、`hydra_readme.md`（`3,490`）、`hf_hydra1flash.json`（`68,558`）、`hf_author_perplexity.json`（`16,066`）、`aihot_item_live.html`（`51,687`）/`aihot_item_live.md`（`5,370`）、`aihot_item_gemini_vercel.md`（`8,928`）、`aihot_item_hydra.md`（`1,443`）、`aihot_item_hyimage3.5.md`（`18,602`）、`aihot_item_musevideo.md`（`13,243`）、`aihot_item_notebooklm.md`（`9`，`Not found`）、`anthropic_fable.html`（`480,539`）、`anthropic_pricing2.html`（`1,482,430`）、`hunyuan_image35.html`（`6,318` 壳）。

**③ 重试后仍 `000` 的 `17` 个（去重）：** `deepmind_blog`、`gblog_ai`、`grok_pricing`、`hn_front`、`lmarena`、`meta_ai_blog`、`meta_blog`、`mistral_news`、`mistral_news2`、`openai_chatgpt_pricing`、`papers_hf`、`perplexity_blog`、`runway_news`、`runway_news2`、`runway_news3`、`windsurf_pricing`、`xai_news`。

**④ 长期缺口：** `lmarena`（第 `33` 期）、`grok.com/pricing`（第 `21` 期）；**`artificialanalysis.ai` 本期恢复 `200`（`874,694` 字节，含 `Intelligence Index` `71` 处），第 `32` 期缺口封口**；`papers_hf` 本机仍 `000`（镜像 `hf_papers.html` `200` / `495,310`）；`hn_front` `000`（`HN Algolia API` `200`）；`caict` `412`、`openai_chatgpt_pricing` `301`。

**⑤ `404` `11` 个 / `403` `3` 个 / `412` `1` 个 / `301` `1` 个：** `404` = `autoclaw_m11w5`–`m11w9` 五个、`devin_pricing`、`devin_changelog`、`gh_touchanything`、`ithome_ai`、`leiphone`、`qoder_events`；`403` = `geekpark`、`ms_ai_blog`、`producthunt_ai`；`412` = `caict`；`301` = `openai_chatgpt_pricing`。

---

"""

CH9 = """## 九、来源与核查说明

**本期一手来源（按引用顺序）**：`openrouter.ai/api/v1/models`（全量 `472` 与 `max_price=0` / `:free` / `:batch` / `:tee` 四个子集，`id` 已落盘）、`hf-mirror.com/api/models/perplexity-ai/hydra-1-flash` 与 `README.md`（`3,490` 字节）、`hf-mirror.com/api/models/XingChen-AGI/Xing-VL2.0-Decision-20261215`、`tencent/LIVoice-Simul-4B`、`nvidia/Qwen4-35B-A3B-NVFP4`、`nvidia/Amazon-FMR-Ergo-NVFP4`、`deepseek-ai/DeepSeek-V4.1-Flash-1214`、`thinkingmachines/Inkling-2-Mini-Base`、`aihot.news/free-tokens`（`185,455`）、`aihot.news` 首页（`234,044`）、`freellm.net`（`175,654`）、`runway.com/pricing` 两次（均 `1,339,039`）、`runware.ai/pricing` 两次（`845,719` / `845,757`）、`fal.ai/happy-wan`（`530,065`）、`opencode.ai/docs/zen`（`129,063`）、`qoder.com` / `qoder.cn`（`866,662` / `619,504`）、`antigravity.google/pricing`（`205,495`）与 `antigravity.google/`（`229,536`）、`openai.com/index/introducing-gpt-6-3-astra/`（`609,066`）、`openai.com/pricing`（`891,654`）、`openai.com/news`（`386,414`）、`docs.devin.ai/desktop/models`（`742,674`）、`autoclaw.zhipuai.cn/blog/news`（`72,494`）、`www.minimaxi.com/pricing`（`287,045`）、`www.qiniu.com/ai/free-models/conatus-2026`（`78,695`）、`docs.deepseek.com` 价目页（`29,608`）、`hf-mirror.com` 的 `27` 个单位详情 + 单列仓 + `?search=Qwen4-35B-A3B-GGUF&limit=200`、`?author=` 十三个组织列表、`artificialanalysis.ai`（`874,694`）。

**二手/聚合来源（已标注）**：`AIHOT`（羊毛页、首页、条目 `live` / `gemini_vercel` / `hydra` / `hyimage3.5` / `musevideo`，只作线索与转引）；`Vercel AI Gateway` changelog（`gemini-live-1` 计费细节）；`freellm.net`（第三方名录）；`x.com/perplexity_ai` 帖与论文 PDF（经 `AIHOT` 条目链接）；`hunyuan.tencent.com` 研究页（经 `AIHOT` 条目转引）；`about.fb.com`（经 `AIHOT` 条目转引）。

**核查纪律**：① 每个数字都来自当次抓取的原文，**不做跨期相加、不做跨名单相减**；② `HF` 读数来自镜像（`huggingface.co` 本机 `000`）；③ `downloads` 为近 `30` 天口径、**可负增长、可整表冻结、可集中回补**；④ 聚合器**只作方向证据，不作官方口径**；⑤ **页字节一律 `wc -c`、同抓次配对**；⑥ **「公告日」「仓的 `createdAt`」「上架日」三件事分开写**；⑦ **没取到的页写「未复核」，不写「没变化」**；⑧ **半截响应整次作废**；⑨ **`overrides` 有则按段读；本轮 1214 的 `overrides` 已不在**；⑩ **平台价与官方价分列，不互相替代**。

**已知限制**：① `Gemini Live 1` / `Duplex 1` 官方 changelog 与 `rate-limits` 本机超时、未直抓，只经 `AIHOT` 与 Vercel 转引；② `Perplexity Hydra 1 Flash` 自报分数未复现，`Vals AI` 分数按榜单原文引用；③ `OpenAI Skydive` 官方公告页未抓、`$100`/月来自 `AIHOT` 描述；④ `Hy Image3.5` 官方研究页本机只取到 `6,318` 字节壳；⑤ 七牛云 `Conatus` 底层模型未公布、未实测；⑥ 20 条调价原因官方未给；⑦ `AutoClaw` 只能核到「公开博客没有」；⑧ `MiniMax M4` 官方权重无时间表；⑨ `Antigravity` 配额仍无数字（第 `24` 期）；⑩ 带小时的倒计时**保留上期小时位、只进天数**，不足一天的部分未逐行重算。

---

"""

FOOT = """### ④ 本期第四章脚注

**① 三态分布（按 `CSV` 逐行实算；`CSV` 本期已重跑，`@@TOTAL@@` 条与表体一致）**：

- **【A】已过期但状态仍非收口态：`@@A@@` 条（`101` 期 `45`，`@@D_A@@`）** —— 桶内最老的仍是 `腾讯老混元` 停服（`09-30`，**已过 `78` 天**，`Q04` 连续第 `72` 期未决）；`豆包工作 30 天订阅`（`10-17`，已过 `61` 天）、`腾讯智能体平台元器`（`10-29`，已过 `49` 天）；最年轻的是 `杭州全城 Coding`（`12-09`，已过 `8` 天）。**`fal HappyWan` 按官方新文案改写为 `12/21`，从 `A` 桶移入 `B` 桶**。
- **【B】14 天内到期：`@@B@@` 条（`101` 期 `0`，`@@D_B@@`）** —— 五条 `12/31` 旧档（`Gemini 3.8 Flash`、`Moonshot K2`、`腾讯云 TokenHub`、`微信小程序`、`Hy4 flash` 工作台限免）从 `E` 桶进入窗口（`12/31` 距 `12/17` 正好 `14` 天）；**另加新登记的 `七牛云 Conatus`（`12/31`）与 `fal` 顺延（`12/21`）**。
- **【C】已结束：`@@C@@` 条（`101` 期 `9`，`@@D_C@@`）** —— `Qoder MiniMax M4`、`电信星辰 MaaS` 仍在；无进出。
- **【D】日期无法解析：`@@D@@` 条（`101` 期 `220`，`@@D_D@@`）** —— **`4.2` 补入 `2` 行无截止日权益（`Perplexity Hydra 1 Flash`、`Google Gemini Live 1` / `Gemini Live Duplex 1`），各 `+1`**；无旧名归并。
- **【E】窗口外（>14 天）：`@@E@@` 条（`101` 期 `6`，`@@D_E@@`）** —— 只剩 `Runway` 企业版（`1/1`）；原五条 `12/31` 全部进入 `B`。
  **对账：`A@@A@@ + B@@B@@ + C@@C@@ + D@@D@@ + E@@E@@ = @@TOTAL@@`。** ✅ **`CSV` 按 `102` 表体重建，`@@TOTAL@@` 条与表体一致**；**`@@TOTAL@@ = 4.1 的 72 + 4.2 的 69 + 总账并入的 @@LEDGERONLY@@`**；**`280 → 283` 是 `4.1` 补 `1` 行（`七牛云 Conatus`）+ `4.2` 补 `2` 行（`Hydra`、`Gemini Live`），无删行**。

**② 色标与状态双口径（按 `CSV` 实算，共 `@@TOTAL@@`）**：

- **色标（状态列行首）**：🟢`@@GREEN@@`（`101` 期 `204`，`+4`）/ 🟡`@@YELLOW@@` / ⚠`@@WARN@@` / 🟠`@@ORANGE@@` / ⚪`@@WHITE@@` / 🔴`@@RED@@` / 空`@@EMPTY@@` ＝ **`@@TOTAL@@`**
- **`classify()`（状态列语义）**：`live @@LIVE@@`（`101` 期 `203`，`+4`）/ `pending @@PENDING@@` / `unclear @@UNCLEAR@@` / `switch @@SWITCH@@` / `over @@OVER@@` / `crit @@CRIT@@` ＝ **`@@TOTAL@@`**

**本期净变化：`live +4`、`🟢 +4`（三条新登记 `七牛云 Conatus` / `Hydra` / `Gemini Live`，加 `fal` 由 `🟠` 转回 `🟢`）、`🟠 −1` / `switch −1`；其余状态与色标全部不动。`0` 归档 / `1` 改期（`fal` 领取日 `12/14 → 12/21`，官方改文案）/ `3` 补入（`4.1` `1` 行 + `4.2` `2` 行）/ `0` 移出。**

**⚠️ `🟢` 与 `live` 差 `@@GDIFF@@`，第 `16` 期仍在 —— 结构性差额，不是错误。** 差额出在 `OpenCode DeepSeek V4.1 Flash` 那一行（状态列同时含「口径」与「存疑」，`classify()` 先命中 `unclear`，色标却是 `🟢`）。**处置：差额每期实跑、不当常数、不追改历史。**

**③ 逐行 diff（按行名对齐）**：

- **`4.1` 共 `72` 行（`71 → 72`，补入 `1` 行）**：**实质改写 `@@S41_SUB@@` 行**；**仅换数字 `@@S41_NUM@@` 行**（天数 `±1`、期数推进等）；**一字未动 `@@S41_SAME@@` 行**（按 `71` 行对齐）；**补入 `1` 行**（七牛云 `Conatus`，表尾）。**口径：带小时的短语保留上期小时位，只进天数**（第九章已知限制第 `10` 条）。
- **`4.2` 共 `69` 行（`67 → 69`，补入 `2` 行）**：**实质改写 `@@S42_SUB@@` 行**、**补入 `2` 行**（`Perplexity Hydra 1 Flash`、`Google Gemini Live 1` / `Gemini Live Duplex 1`）；**仅换数字 `@@S42_NUM@@` 行**；**一字未动 `@@S42_SAME@@` 行**（按 `67` 行对齐，含新行计 `69`）。
- **`0` 归档 / `1` 改期 / `3` 补入 / `0` 移出**：**`4.1` 补 `1` 行（`72`）、`4.2` 补 `2` 条 → 总账 `209 → 211`、`CSV` `280 → 283`**。改期只有 `fal`（官方把 `December 14` 改写成 `December 21`，`A → B`）。`OpenRouter` 免费档行随目录读数改名（`473/17/14 → 472/16/13`），总账同步改名、不计新增。

**④ `103` 期强制动作（`12` 条）**

1. **`OpenRouter` `472` 第 `2` 期**：免费三格（`16`/`13`/`17`）是否续降或回涨；`meta/muse-ember-1.1` 是否进 `:free`、`qwen/qwen3.8-flash-next` 是否回归；`scaledown/toolcall-fast:free` 存活第 `4` 期；`google/lyria-4` 是否仍在 `max_price=0`（按次收费）。
2. **`1214` 平台价 `$0.034`/`$0.46` 之后**：`overrides` 是否回填；`~deepseek/deepseek-flash-latest` 是否跟价；官方英文价目表是否仍 `29,608` 字节、`0.034` 是否仍 `0` 命中；`0813`/`pro-latest` 翻倍是否回弹。
3. **`glm-5.1` `+49.0%` 与 `nemotron-3-ultra` `−40.0%`**：是否回弹；`1214:batch` 输出 `$0.20 → $0.15` 是否保持；`beam-1.0-501b` `−58.3%` 是否延续；同抓次变动数是否仍 `20` 条。
4. **`AIHOT` `54` / `¥810` 第 `2` 期**：`七牛云 Conatus` 卡是否在、`12月17日核实` 是否变 `12月18日`；`2` 张 `TRAE` 真撤卡是否被新卡补上；`¥810` 是否随同名重算再动；`今天截止` 是否回到 `≥1`。
5. **`fal` `12/21` 第 `2` 天**：`250` 段领取口是否真的开到 `12/21`；`2` 段是否摘（第 `11` 次复核）；页字节 `530,065` 是否再变；是否写过去时。
6. **`Runway` / `Runware`**：`Kling` 过期第 `17` 天是否摘；`Runway` 页字节 `1,339,039` 是否稳定；`Runware` 同窗两抓差 `38` 字节是否续漂；`pruna` `35` 是否再涨；`klingai 20% OFF`（`12/21`）是否续。
7. **`HF` 回补第 `6` 期**：`27` 单位是否续涨（`+224,340` 后）；`LongCat-2.5` 是否续跌、`LongCat-2.0` 是否再挫；`ERNIE-Base` 两仓是否连续第 `5` 期跌；`DeepSeek-1214` 是否续涨；`hydra` / `LIVoice` / `Xing-VL` / 两张 `NVFP4` 是否起量。
8. **`Qwen4` 的 `GGUF` 是否破 `1` 亿**（`95,950,168`）；`unsloth` 是否破 `3,500` 万（`33,426,285`）；倍数 `93.9×` 是否续收窄；`200` 条名次是否再换 `23` 进 `23` 出。
9. **`MiniMax M4` 第 `14` 天**：官方仓是否出现；第三方 `5` 仓是否被删；`www.minimaxi.com/pricing` 撤横幅后 `287,045` 字节是否再变；`H3-Image` 第二版第 `30` 天是否改文案。
10. **`AutoClaw` `M11W8` 第 `4` 天 / `M11W9` 第 `2` 天**：是否补挂；索引 `72,494` 字节六期同值是否被打破；`M11W5` `404` 第 `27` 期；国内站与小红书两线是否同变。
11. **`Perplexity Hydra 1 Flash` / `Gemini Live 1` / `Duplex 1`**：`Hydra` `downloads 2` 是否起量、`likes 32` 是否涨、README 是否补评测复现；`Gemini Live` 直抓 `ai.google.dev` 是否恢复 `200`、`rate-limits` 是否给出数字、`v1beta` 是否转 `v1`。
12. **`Astra` 第 `7` 天 `Free` 是否出现**；`Devin` 是否改过去时；`Antigravity` `/pricing` 是否连续第 `4` 期 `200`、`ag_home` 是否连 `200`；**长期缺口**：`lmarena`（下期第 `34` 期）/ `grok`（第 `22` 期）/ `aa`（已恢复，核对 `200` 是否稳定）各重试 `1` 次。

"""

NEW41 = (
    "|🟢 **七牛云 `Conatus`（`qiniu/conatus-free`）每日免费额度（**聚合多模型通用能力 · `1M` 上下文 / `128K` 最大输出 · 已实名每日 `1` 亿 Token，任意一笔 >`100` 元已到账充值后每日 `10` 亿 · 「1024 程序员节 · 限时活动」**）**"
    "| **`12/31` 23:59（官方页逐字 `2026 年 10 月 24 日 00:00 至 2026 年 12 月 31 日 23:59` · 距今 `14` 天）** "
    "| 🟢 **生效中（新登记 · `AIHOT` `12/17` 新卡 `七牛云 Conatus 每天免费用 1 亿 Token`，`12月17日核实`、`到 12月31日`）。 `BaseURL https://api.qnaigc.com/v1`、`model: qiniu/conatus-free`、标签 `工具调用` / `深度思考` / `结构化输出`；未认证 `0`、已实名每日 `1` 亿、充值后 `10` 亿（多笔不累计）；每日 `00:00` 重置**不结转**、按输入+输出 Token 计量（**缓存输入也计入**）、用尽即拒（不扣余额、不自动切换）**；**活动结束后即使有余额也不能调用**。 [附录 101](details.html) |"
)

NEW42 = (
    "|🟢 **`Perplexity` `Hydra 1 Flash` 开放权重（**`321B` MoE（`288` 专家取 `8`）· 由 `zai-org/GLM-5.3-Flash` 经异步 RL 后训练 · `MIT` · `FP8-GPTQ` · `328 GB`**）**"
    "| **无截止日（开放权重；官方未给回收日）** "
    "| 🟢 **`created 2026-12-15T21:06:56Z`（北京 `12/16 05:06`，`101` 窗口内漏登、本期补登）、`lastModified 12/16 16:36Z`、`downloads 2` / `likes 32`（列表页显示 `10`）、`usedStorage 328,357,965,387 B`、`74` 个文件、`gated false`**。 "
    "README：纯 RL 后训练（`rank-32 LoRA`、`CISPO`）、约 `212B` tokens / `12,000` 沙盒 / `1,000` 张 `GB300` / 约 `5` 天；自报 `WANDR` `K=1` 比 `GLM-5.3-Flash` 高 `35pp+`、`K=1→4` 均值 `65.5% → 80.6%`、延迟 `97 → 69.3` 分；`Vals AI` 独立评测 `Legal Research Bench v2` `55.77% @ $0.09`（`#1 open-weight`）、`Finance Agent v2.1` `63.52% @ $0.06`。 "
    "**权重与边界见第一章第 `3` 条**。 [附录 101](details.html) |\n"
    "|🟢 **`Google` `Gemini Live 1`（GA）与 `Gemini Live Duplex 1` 免费层可用（**实时音视频对话 · `gemini-live-1` 免费版 + 付费版均可；`gemini-live-duplex-1` `v1beta` 双档可用、并发送按档位限**）**"
    "| **未公布（模型 GA / 开放无截止日；费率与速率限制在官方 `rate-limits` 页）** "
    "| 🟢 **`2026-12-16` 官方 changelog（经 `AIHOT` 条目转引原文 `ai.google.dev/gemini-api/docs/changelog#12-16-2026`；本机未直抓）。 `gemini-live-1` 支持 Live Interactions API（WebRTC / WebSocket）与 `BidiGenerateContent`（WebSocket）、`70+` 语言、`2,000+` 预置音色；`gemini-4-live` 仍可用、无停用日；`gemini-live-duplex-1` 只走 Live Interactions API、=看 `1 FPS` 摄像头/屏幕、异步思考、全双工、不适用常驻在线应用；新增 `/v1beta/interactions/{id}:webrtc`、`wss://generativelanguage.googleapis.com/v1beta/interactions/live` 与临时 `auth_tokens`。 `Vercel AI Gateway` 同日上架两者**。 [附录 101](details.html) |"
)
