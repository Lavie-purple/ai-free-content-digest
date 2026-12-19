# -*- coding: utf-8 -*-
"""104 期正文文本（下）：五 / 六 / 七 / 八 / 九 / 脚注模板 / 新增 4.2 行。"""

CH5 = """## 五、本期纠错清单（对 103 期）

1. **`103` 期 `AIHOT` 的核实日分布只列了 `47` 张、漏了 `7` 张。** `103` 期写「`29` 张 `12/18`、`14` 张 `12/17`、`4` 张 `12/16`」，三项合计 `47`，但 `103` 期页内 `54` 条里还有 `12/11` `2` 张、`12/9` `2` 张、`12/12` `1` 张、`12/5` `1` 张、`12/3` `1` 张。**处置：`104` 期把九个日期全列出、合计 `56` ＝ 项数；以后分布必须自带合计校验。**
2. **`103` 期把「字节同值、`md5` 变」写成「内容一致、四格全平」。** 本期 `freellm.net` 刷新为 `525/304/31/446`（三格变）、页字节 `175,654 → 152,278`，证明 `103` 抓的是未刷新批次。**处置：`md5` 变时只能写「当次计数同值、页面已变」，不写「内容一致」；「整列未动」只作当次读数、不写成趋势。**
3. **`103` 期把 `OpenRouter` 的 `max_price=0` / `:free` / `prompt=0` 三格当成同一个「免费池」讲。** 本期拆开：`max_price=0 17` ＝ `:free 14` ＋ `lyria-3-clip-preview` / `lyria-3-pro-preview` / `lyria-4` 三条按次；`prompt=0 18` 再并 `openrouter/free`。**处置：三格定义逐条列出、行名并列 `17/14/18`；写「免费池 +1」只指 `:free` 池。**
4. **`103` 期把 `downloads 0` 写成「权重尚未起量」。** `Mistral 5` 两仓本期 `0 → 6,081` / `0 → 1,840`、`likes 627 → 1,561` / `235 → 588`；`EmbeddingGemma` 的 `litert` 与 `GGUF` 两仓也从 `0` 到 `8` / `1,167`（主仓 `109 → 407`）。**处置：`downloads 0` 只写「当次读数 `0`」，不推断「没人要」；`downloads` 是近 `30` 天滚动、首日读数会滞后。**
5. **`103` 期把 `qwen3.8-27b` 的 `+1185.7%` 放进「最大单次涨幅」表，未标「随时反向」。** 本期同 `id` 输入 `$0.45 → $0.06`（`−86.7%`）、输出 `$3 → $1.96`（`−34.7%`），`top_provider` 上下文 `1,000,000 → 262,144`。**处置：平台价单期变动只作抓次快照、不作趋势；上期的「涨价」本期基本回吐，`qwen3.8-27b:tee` 又反向 `+25%` —— 同一模型两切片可反向。**

---

"""

CH6 = """## 六、避坑提示（本期补入 4 条：447–450）

- **`447` 「免费池涨」先拆 `:free`、`max_price=0`、`prompt=0` 三个集合，再看 `created` 是否在窗口内。** `OpenRouter` 本期 `max_price=0 17`、`:free 14`、`prompt=0 18`，差在 `lyria` 按次三条与 `openrouter/free` 一条；`intellect-4:free` 与付费档同 `created 1797646072` 才算窗口内，`nex-ic` 的 `created 1797504610`（北京 `12/17 18:50`）早于窗口 `11` 小时 → 只写「本期首见 / 补登」。**先核集合定义与时间戳，再决定写「免费池 +1」还是「目录首见」。**
- **`448` `pricing` 字典变了不等于调价。** 本期 `37` 行 `pricing` 变化里，只有 `24` 行改了 `prompt` / `completion` 数字；`8` 个 `gemini-4-*`、`4` 个别名只删 `input_cache_write`，`muse-spark-1.3` 只删 `web_search`。**写「N 条调价」前先限定 `prompt`/`completion` 数字；字段删除与优惠取消是两件事。**
- **`449` 页面改名不等于目录 id 改名；`Models included` 只数免费档那一段。** `Antigravity` `/pricing` 免费档 `Models included` 从 `1` 个变 `2` 个（`Gemini Helium` + `Gemini Hydrogen`），整页 `Gemini 4 Hydrogen` `0` 命中；但 `OpenRouter` 仍保留 `google/gemini-4-hydrogen` 与 `:batch`。**整页 `Models included` 出现 `6` 处（多档位），免费档模型数只取 `freeAndPlus` 那一段的两行；页面命名与平台 id 分开写。**
- **`450` `downloads 0` 与单日跳变都只作读数，不作「未起量」的结论。** `NemoChonk` 两仓从 `0` 到 `6,081` / `1,840`、`EmbeddingGemma` 的 `GGUF` 仓 `0 → 1,167`、`unsloth` 单日 `+1,327,078`；`downloads` 是近 `30` 天滚动、`likes` 更接近实时，两者还要分开记（本期 `likes` 为 `11` 涨 `8` 平 `8` 跌）。**写「首日 `0`」时附「`30` 天滚动口径」，并同时给 `likes`。**

---

"""

CH7 = """## 七、按任务选型速查（延续 103 期 · 本期改 `20` 行）

| 你想要 | 选这个 | 本期变化 | 边界 |
| --- | --- | --- | --- |
| **零成本调 API、要免费池** | `OpenRouter` `:free` 池 | **`14` 条（`13 → 14`）：三格同涨（`17/14/18`）、新增 `prime-intellect/intellect-4:free`** | **`max_price=0` 含 `lyria` 按次三条；`prompt=0` 还含 `openrouter/free`；三格不是同一集合** |
| **新开源、要 `:free` 同日可调** | `prime-intellect/intellect-4` / `:free` | **付费 `$0.10`/`$0.40`、`:free` `$0`/`$0`、`1M`、同 `created 12/19 10:07` 北京** | **`MIT`；`HF` `downloads 2` / `likes 25` 是首日读数；`DeepSWE` 58.0 为自报** |
| **30B 开源多模态、单卡本地跑** | `meta-models/Muse-Glimmer-1.5-30B` | **`Apache-2.0` · `30B` dense · `BF16 29.8B` · `likes 494` / `downloads 3`；`OpenRouter` `$0.30`/`$1.20`** | **`HF created 12/10` 早于窗口；`meta/muse-glimmer-30b` 是另一个 id** |
| **半导体 IC 设计 agent** | `nex-agi/Nex-IC` | **`MIT` · 约 `749B` · 基座 `DeepSeek-V4.1-Flash-1017` · `$0.60`/`$2.40`、`262K`** | **`HF created 12/14`、`OR created 12/17 18:50` 均早于窗口 → 本期首见补登** |
| **NVIDIA 新 MoE 开源** | `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` | **`openmdw-1.1` · `BF16 31.6B` · `created 12/18 13:31` 北京 · `likes 135` / `downloads 0`** | **`license: other` 须读原文；本抓次 `OpenRouter` 无 id** |
| **按平台低价调 DeepSeek 新 Flash** | `OpenRouter` `deepseek/deepseek-v4.1-flash-1214` | **输出 `$0.46 → $0.75`（`+63%`）、输入 `$0.034` 未动、缓存 `$0.009 → $0.0165`；`overrides` 仍未回填** | **`1214:tee` `$0.55`/`$1.40`；`1214:batch` `$0.048`/`$0.19`；平台价随抓次变** |
| **按官方价核 DeepSeek** | `docs.deepseek.com` 价目页 | **`29,608` 字节逐字同值（连续两期）** | **闲时 `$0.15`/`$0.6`、峰时 `$0.3`/`$1.2` 未动** |
| **调 DeepSeek 0801 / pro** | `deepseek/deepseek-v4-pro-0813` | **`$0.66`/`$1.98` 未动（`104` 同抓次无变化）** | **`~pro-latest` 同价；`v4-pro` 本期 `$0.881228`/`$1.5082`** |
| **要便宜的 GLM** | `z-ai/glm-5.1` / `glm-5` | **`glm-5.1` `$0.94`/`$2.95`（`−33%`）、`glm-5` `$0.6`/`$1.92`（`−40%`）** | **`glm-5.3-flash` `$0.042`/`$0.184` 未动；`glm-5.1` 缓存读 `$0.17014`** |
| **零成本调国产大模型** | `z-ai/glm-5.3:free` | **存活第 `6` 期；`$0`/`$0`、`1M`** | **随时可摘；`:free` 池本期仅新增 `intellect-4:free`** |
| **开源研究型 agent 模型** | `perplexity-ai/hydra-1-flash` | **`508` 下载（`+338`）/ `161` 赞（`+92`）；连续两期起量** | **自报分数未复现；`Vals` 排名是榜单口径** |
| **医疗影像/文本离线检索** | `google/embeddinggemma-biomed` | **第 `2` 天 `407`（`+298`）/ `146` 赞（`+115`）；`GGUF` 仓 `0 → 1,167`** | **`HAI-DEF Terms`（`license: other`）；分数官方自报** |
| **国内每日大额免费 Token** | 七牛云 `Conatus`（`qiniu/conatus-free`） | **`AIHOT` 仍列；已实名每日 `1` 亿；活动到 `12/31`（距今 `12` 天）** | **要实名；不结转；本期未重取官方页** |
| **写代码、要平台内免费模型** | `OpenCode` `-free` 池 | **`11` 个 `id` 与 `12` 行文案不变；页 `130,781`（`+1,718`）** | **免费段 `limited time` 无结束日；新付费行不进池** |
| **一键跑 `Qwen4`（`4-bit`）** | `unsloth/Qwen4-35B-A3B-GGUF` | **`36,286,946`（`+1,327,078`）；`GGUF` 合计 `107,442,421`（`+5,075,719`）；`89.9×`** | **`limit=200` 是下界；官方主仓 `403,520`** |
| **搬官方权重、要可审计** | `Qwen/Qwen4-35B-A3B` | **`403,520`（`+24,955`）；`-FP8` `431,939`（`+44,396`）** | **`downloads` 近 `30` 天口径** |
| **最强国产旗舰、但只能调 API** | **MiniMax `M4`** | **第 `15` 天官方仓仍无；定价页 `286,301`（`−814`）** | **第三方 `5` 仓是社区；无开源时间表** |
| **要一个 $0 的浏览器 agent 额度** | `Google Antigravity` 个人免费档 | **`/pricing` 第 `5` 期 `200`（`209,194`）；免费档 `$0/month` ＋ `2` 个模型（`Gemini Helium` + `Gemini Hydrogen`）** | **配额仍无数字（第 `26` 期）；`ag_home` 本期 `000`** |
| **国内免费额度、要一页看全** | `AIHOT` Token 羊毛 | **`56` 项（`+2`）/ `¥809`（`0`）/ 页 `190,314`；核实日 `42` 张 `12/19`** | **折算自报、不配平；卡册 `56`** |
| **视频/图像分发层促销** | `Runway` / `Runware` | **`Kling` 过期第 `18` 天仍挂；`Runware` `endsAt` `6 → 7`（新增 `typesafe-jev-1-16` 50% OFF 到 `2027-01-01`）** | **分发层页；过期横幅留在数组是常态** |

---

"""

CH8 = """## 八、本期信源体系更新

**① 本期主抓（窗口 `12/18 05:50 → 12/19 18:30`）：** `openrouter.ai/api/v1/models` 全量 `479` ＋ 四切片；`hf-mirror.com` 的 `Muse-Glimmer-1.5-30B`、`INTELLECT-4`、`Nex-IC`、`Nemotron-Labs-Cascade-3-30B-A3B`、`NemoChonk` 两仓、`embeddinggemma-biomed` 三仓、`DeepSeek-1214`、`hydra-1-flash`、`27` 单位详情（串行）＋ 单列仓 ＋ `?search=Qwen4-35B-A3B-GGUF&limit=200`；`aihot.news/free-tokens`（`190,314`）＋ 首页（`234,002`）；`freellm.net`（`152,278`）；`runway.com/pricing`（`1,344,521`）；`runware.ai/pricing`（`880,640`）；`fal.ai/happy-wan`（`530,679`）；`opencode.ai/docs/zen`（`130,781`）；`docs.qoder.com/zh/events/minimax-m4-discount` / `docs.qoder.cn/events/minimax-m4-discount`（`867,243` / `290,549`）；`antigravity.google/pricing`（`209,194`）；`openai.com/index/introducing-gpt-6-3-astra/`（`577,088`）＋ `openai.com/pricing`（`857,940`）；`docs.devin.ai/desktop/models`（`742,821`）；`autoclaw.zhipuai.cn/blog/news`（`72,494`）；`www.minimaxi.com/pricing`（`286,301`）；`deepseek.com` 价目与新闻页（`29,608` / `113,924`）。

**② 本期新增 `11` 个端点（`207 → 218`）：** `or_mistral5`（`?q=mistral-5`）、`hf_author_mistralai`、`hf_author_google`、`hf_author_perplexity`、`hf_author_tmlab`、`NemoChonk` 两仓、`embeddinggemma-biomed` 三仓、`hydra-1-flash` —— 清单由 `103` 期 `207` 个端点扩到 `218` 个。

**③ 本期 `000` / 缺口：** `aa_home` 连续第 `2` 期 `000`；`ag_home` 本期 `000`（上期 `229,565`）；`lmarena`、`grok_pricing`、`meta_blog`、`meta_ai_blog`、`xai_news`、`hn_front`、`papers_hf`、`perplexity_blog`、`runway_news`、`runway_news3`、`windsurf_pricing`、`mistral_news`（×2）仍 `000`。**长期缺口**：`lmarena`（第 `35` 期）、`grok.com/pricing`（第 `23` 期）、`aa`（第 `2` 期）。

**④ `404` / `403` / `412` / `301`：** `404` ＝ `autoclaw_m11w5`–`m11w9`、`devin_pricing`、`devin_changelog`、`gh_touchanything`、`ithome_ai`、`leiphone`、`qoder_events`；`403` ＝ `geekpark`、`ms_ai_blog`、`producthunt_ai`；`412` ＝ `caict`；`301` ＝ `openai_chatgpt_pricing`。

**⑤ 新信源抽样（用户 `T0–T4` 清单）：** 本期未扩大抽样，沿用 `098` 的 `27` 个抽样结论（`11` 个 `200`、`16` 个 `000`/`403`/`404`）；`aihot.news` 主站可读。

---

"""

CH9 = """## 九、来源与核查说明

**本期一手来源（按引用顺序）**：`openrouter.ai/api/v1/models`（全量 `479` 与 `max_price=0` / `:free` / `:batch` / `:tee` 四个子集，`id` 已落盘）；`antigravity.google/pricing`（`209,194`）；`hf-mirror.com/api/models/` 的 `meta-models/Muse-Glimmer-1.5-30B`、`PrimeIntellect/INTELLECT-4`、`nex-agi/Nex-IC`、`nvidia/Nemotron-Labs-Cascade-3-30B-A3B`、`mistralai/NemoChonk-Nano-95B-A7B-Preview`、`…-Flash-422B-A24B-Preview`、`google/embeddinggemma-biomed`、`litert-community/embeddinggemma-biomed-740m-litert-lm`、`ggml-org/embeddinggemma-biomed-GGUF`、`deepseek-ai/DeepSeek-V4.1-Flash-1214`、`perplexity-ai/hydra-1-flash`，以及 `?author=` 列表与 `27` 单位详情；`aihot.news/free-tokens`（`190,314`）；`freellm.net`（`152,278`）；`runway.com/pricing`（`1,344,521`）；`runware.ai/pricing`（`880,640`）；`fal.ai/happy-wan`（`530,679`）；`opencode.ai/docs/zen`（`130,781`）；`docs.qoder.com/zh/events/minimax-m4-discount` / `docs.qoder.cn/events/minimax-m4-discount`（`867,243` / `290,549`）；`openai.com/index/introducing-gpt-6-3-astra/`（`577,088`）＋ `openai.com/pricing`（`857,940`）；`docs.devin.ai/desktop/models`（`742,821`）；`autoclaw.zhipuai.cn/blog/news`（`72,494`）；`www.minimaxi.com/pricing`（`286,301`）；`deepseek.com` 价目页与新闻页（`29,608` / `113,924`）。

**二手/聚合来源（已标注）**：`AIHOT`（羊毛页、首页，只作线索与转引）；`freellm.net`（第三方名录）；外部检索（WebSearch）的 Google 博客 `Introducing Gemini Helium` 与 Prime Intellect 博客 `intellect-4`：**未落盘、未直抓，只作外部检索口径，本期不据此改写一手数字**。

**核查纪律**：① 每个数字都来自当次抓取的原文，**不做跨期相加、不做跨名单相减**；② `HF` 读数来自镜像（`huggingface.co` 本机 `000`）；③ `downloads` 为近 `30` 天口径、**可负增长、可整批刷新、首日 `0` 不代表没人要**；④ 聚合器**只作方向证据，不作官方口径**；⑤ **页字节一律 `wc -c`、同抓次配对**；⑥ **「公告日」「仓的 `createdAt`」「上架日」三件事分开写**；⑦ **没取到的页写「未复核」，不写「没变化」**；⑧ **半截响应整次作废**；⑨ **`pricing` 字典变动先拆「数字变动 / 仅删字段」**；⑩ **平台价与官方价分列**；⑪ **开源权重与免费 API 分四层核**。

**已知限制**：① `Muse Glimmer 1.5` / `INTELLECT-4` / `Nex-IC` 的官方分数未复现，外部检索博客分数未落盘；② `openmdw-1.1` 与 `Apache-2.0` 的许可证原文未逐条读；③ `Gemini Helium` 的 `AA v5.1 55`、默认思考 token `−40%` 为外部检索口径、未在本地文件复核；④ `Ag_home` 与 `aa_home` 本期 `000`，未复核；⑤ `七牛云 Conatus` 官方页本期未重取；⑥ `37` 行 `pricing` 变动原因官方未说明；⑦ `AutoClaw` 只能核到「公开博客没有」；⑧ `MiniMax M4` 官方权重无时间表；⑨ `Antigravity` 配额仍无数字（第 `26` 期）；⑩ 带小时的倒计时**保留上期小时位、只进天数**，不足一天的部分未逐行重算；⑪ `Qoder .cn` 页字节腰斩但可见文本未变，页面结构原因未查。

---

"""

FOOT = """### ④ 本期第四章脚注

**① 三态分布（按 `CSV` 逐行实算；`CSV` 本期已重跑，`@@TOTAL@@` 条与表体一致）**：

- **【A】已过期但状态仍非收口态：`@@A@@` 条（`103` 期 `44`，`@@D_A@@`）** —— 桶内最老的仍是 `腾讯老混元` 停服（`09-30`，**已过 `80` 天**，`Q04` 连续第 `74` 期未决）；`豆包工作 30 天订阅`（`10-17`，已过 `63` 天）、`腾讯智能体平台元器`（`10-29`，已过 `51` 天）；最年轻的是 `杭州全城 Coding`（`12-09`，已过 `10` 天）。**无新增无移出。**
- **【B】14 天内到期：`@@B@@` 条（`103` 期 `8`，`@@D_B@@`）** —— 五条 `12/31` 旧档（`Gemini 3.8 Flash`、`Moonshot K2`、`腾讯云 TokenHub`、`微信小程序`、`Hy4 flash` 工作台限免）＋ `七牛云 Conatus`（`12/31`）＋ `fal` 顺延（`12/21`，距今 `2` 天）＋ `Runway` 企业版（`1/1`，距今 `13` 天）仍在窗口（`12/31` 距 `12/19` 为 `12` 天）。无其它进出。
- **【C】已结束：`@@C@@` 条（`103` 期 `9`，`@@D_C@@`）** —— `Qoder MiniMax M4`、`电信星辰 MaaS` 仍在；无进出。
- **【D】日期无法解析：`@@D@@` 条（`103` 期 `224`，`@@D_D@@`）** —— **`4.2` 补入 `4` 行无截止日权益（`Muse Glimmer 1.5`、`INTELLECT-4`、`Nex-IC`、`Nemotron-Labs-Cascade-3` 开放权重），各 `+1`**；无旧名归并。
- **【E】窗口外（>14 天）：`@@E@@` 条（`103` 期 `0`，`@@D_E@@`）** —— **空桶**。
  **对账：`A@@A@@ + B@@B@@ + C@@C@@ + D@@D@@ + E@@E@@ = @@TOTAL@@`。** ✅ **`CSV` 按 `104` 表体重建，`@@TOTAL@@` 条与表体一致**；**`@@TOTAL@@ = 4.1 的 72 + 4.2 的 75 + 总账并入的 @@LEDGERONLY@@`**；**`285 → 289` 是 `4.2` 补 `4` 行，无删行**。

**② 色标与状态双口径（按 `CSV` 实算，共 `@@TOTAL@@`）**：

- **色标（状态列行首）**：🟢`@@GREEN@@`（`103` 期 `210`，`@@GDIFF_P1@@`）/ 🟡`@@YELLOW@@` / ⚠`@@WARN@@` / 🟠`@@ORANGE@@` / ⚪`@@WHITE@@` / 🔴`@@RED@@` / 空`@@EMPTY@@` ＝ **`@@TOTAL@@`**
- **`classify()`（状态列语义）**：`live @@LIVE@@`（`103` 期 `209`，`@@LDIF_P1@@`）/ `pending @@PENDING@@` / `unclear @@UNCLEAR@@` / `switch @@SWITCH@@` / `over @@OVER@@` / `crit @@CRIT@@` ＝ **`@@TOTAL@@`**

**本期净变化：`live +4`、`🟢 +4`（四条新登记开放权重）；其余状态与色标全部不动。`0` 归档 / `0` 改期 / `4` 补入（`4.2` 四行）/ `0` 移出。**

**⚠️ `🟢` 与 `live` 差 `@@GDIFF@@`，第 `18` 期仍在 —— 结构性差额，不是错误。** 差额出在 `OpenCode DeepSeek V4.1 Flash` 那一行（状态列同时含「口径」与「存疑」，`classify()` 先命中 `unclear`，色标却是 `🟢`）。**处置：差额每期实跑、不当常数、不追改历史。**

**③ 逐行 diff（按行名对齐）**：

- **`4.1` 共 `72` 行（`72 → 72`，不增不减）**：**实质改写 `@@S41_SUB@@` 行**；**仅换数字 `@@S41_NUM@@` 行**（天数 `±1`、期数推进等）；**一字未动 `@@S41_SAME@@` 行**（按 `72` 行对齐）。**口径：带小时的短语保留上期小时位，只进天数**（第九章已知限制第 `10` 条）。
- **`4.2` 共 `75` 行（`71 → 75`，补入 `4` 行）**：**实质改写 `@@S42_SUB@@` 行**、**补入 `4` 行**（`Muse Glimmer 1.5 30B`、`INTELLECT-4`、`Nex-IC`、`Nemotron-Labs-Cascade-3-30B-A3B` 开放权重）；**仅换数字 `@@S42_NUM@@` 行**；**一字未动 `@@S42_SAME@@` 行**（按 `71` 行对齐，含新行计 `75`）。
- **`0` 归档 / `0` 改期 / `4` 补入 / `0` 移出**：**`4.2` 补 `4` 条 → 总账 `213 → 217`、`CSV` `285 → 289`**。`OpenRouter` 免费档行随目录读数改名（`473/16/13 → 479/17/14/18`，全量 `+6`），总账同步改名、不计新增。

**④ `105` 期强制动作（`12` 条）**

1. **`OpenRouter` `479` 第 `2` 期**：全量是否续升；免费三格（`17`/`14`/`18`）是否变动；`intellect-4:free` 是否仍在 `:free`、`gemini-helium` / `muse-glimmer-1.5` 是否出现 `:free` 切片；`:batch 91` / `:tee 16` 是否回吐。
2. **`Gemini Helium` / `Antigravity`**：`/pricing` 是否连续第 `6` 期 `200`、免费档 `Models included` 是否仍 `2` 个（`Helium` + `Hydrogen`）；`ag_home` 重试；`antigravity.google` 与其它页面是否跟进「去 `4`」命名；`OpenRouter` `gemini-helium` 价 / 上下文是否变。
3. **同抓次 `37` 行 `pricing`**：`qwen3.8-27b` 是否从 `$0.06` 反弹、`:tee` 是否续涨；`1214` 输出 `$0.75` 是否站稳、`1214:tee` 是否扩量、`overrides` 是否回填；`gemini-4-*` 的 `input_cache_write` 删除是否永久；下一期变动行数。
4. **新开源第 `2` 天**：`Muse-Glimmer-1.5-30B` `downloads 3` / `likes 494` 是否起量；`INTELLECT-4` `2` / `25`、`Nex-IC` `53` / `9`、`Cascade-3` `0` / `135` 是否变；`NVIDIA` 新仓是否进 `OpenRouter`；`tencent/Qwen4-35B-A3B-DSpine2-b8` 是否续更。
5. **`HF` 回补第 `8` 期**：`27` 单位 `+166,136` 后是否续涨；`Hy4-flash` 三仓（`−1,042` / `−673` / `−413`）是否连续第 `2` 期跌；`LongCat-2.5` / `LongCat-2.0` / `ERNIE-Base` 是否续跌；`likes` `8` 跌是否扩大。
6. **`Qwen4` 的 `GGUF`**：`107,442,421` 是否续涨；`unsloth 36,286,946` 是否破 `3,700` 万；倍数 `89.9×` 是否再收窄；`200` 条集合是否继续大换血（`27` 进 `27` 出）。
7. **`AIHOT` `56` / `¥809` 第 `2` 期**：`56` 项是否保持；`讯飞 AStudio` / `超算互联网` 两卡是否在；`¥809` 是否随新增重算；核实日 `12/19` `42` 张是否转向 `12/20`；`超算互联网` `validThrough 12/31 23:59`（北京）。
8. **`freellm.net` `525/304/31/446`**：页字节 `152,278` 是否续缩；四格是否续涨；`Providers 31` 是否变。
9. **`Runway` / `Runware`**：`Kling` 过期第 `19` 天是否摘；`Runway` `1,344,521` 是否稳定；`Runware` `endsAt 7` 是否保持、新增 `typesafe-jev-1-16`（到 `2027-01-01`）是否在、`pruna` / `klingai` 词频是否继续降。
10. **`fal` `12/21` 第 `3` 天**：`250` 段领取口是否仍 `by December 21`（距今 `1` 天）；`2` 段是否摘（第 `13` 次复核）；页 `530,679` 是否变。
11. **`OpenCode` / `Qoder`**：`11` 个 `-free` id 是否仍不变；`Qoder` `.cn` `290,549` 是否再变、可见文本是否仍不变；到期第 `7` 天是否摘页。
12. **`Astra` 第 `9` 天 `Free` 是否出现**（`577,088`）；`Devin` `742,821`、`pricing 404` 第 `10` 期；`MiniMax M4` 第 `16` 天官方仓；`AutoClaw` `M11W8` 第 `6` 天 / `M11W9` 第 `4` 天是否仍 `404`；**长期缺口**：`lmarena`（第 `36` 期）/ `grok`（第 `24` 期）/ `aa`（第 `3` 期）/ `ag_home`（重试 `1` 次）。

---

"""

NEW42 = (
    "|🟢 **`Meta` `Muse Glimmer 1.5 30B` 开放权重（**`30B` dense · `BF16 29.8B` · `Apache-2.0` · 文本 + 图像 + 视频 → 文本 · `1M` 上下文（`OpenRouter`）**）**"
    "| **无截止日（开放权重；`Apache-2.0`）** "
    "| 🟢 **`meta-models/Muse-Glimmer-1.5-30B`（`created 12/10 21:32Z`、`lastModified 12/18 21:19Z`（北京 `12/19 05:19`）、`downloads 3` / `likes 494`、`24` 文件、`gated false`、`BF16 29,776,626,688`）；`OpenRouter` `meta/muse-glimmer-1.5`（`created 12/18 21:52Z`（北京 `12/19 05:52`）、`$0.30`/`$1.20`、缓存读 `$0.04`、`1M`、`is_open_weight: true`）；同门 `meta/muse-glimmer-30b` 本期价 `$0.13`/`$0.9 → $0.30`/`$1.20`（`max_completion_tokens 117,964 → 16,384`）**。 [附录 104](details.html) |\n"
    "|🟢 **`Prime Intellect` `INTELLECT-4` 开放权重（**`284B` MoE / `13B` 激活 · `MIT` · `1M` 上下文 · 递归语言模型（`RLM`）· 由 `DeepSeek-V4-Flash-Base` 后训练**）**"
    "| **无截止日（开放权重；`MIT`）** "
    "| 🟢 **`PrimeIntellect/INTELLECT-4`（`created 12/18 04:49Z`（北京 `12/18 12:49`）、`lastModified 12/19 03:58Z`、`downloads 2` / `likes 25`、`safetensors.total 284,334,567,511`、`55` 文件、`vllm`）。 `OpenRouter` `prime-intellect/intellect-4` 与 `:free` 同 `created 1797646072`（北京 `12/19 10:07`）：付费 `$0.10`/`$0.40`（缓存读 `$0.01`）、`:free` `$0`/`$0`、`1M`、`is_open_weight: true` —— 新开源与 `:free` 同日进目录**。 [附录 104](details.html) |\n"
    "|🟢 **`Nex-AGI` `Nex-IC` 开放权重（**半导体 IC 设计多模态 Agent · `MIT` · 约 `749B`（`F8_E4M3` 约 `747B`）· `262,144` 上下文 · 基座 `DeepSeek-V4.1-Flash-1017`**）**"
    "| **无截止日（开放权重；`MIT`）** "
    "| 🟢 **`nex-agi/Nex-IC`（`created 12/14 15:12Z`、`lastModified 12/17 01:19Z`、`downloads 53` / `likes 9`、`68` 文件、`safetensors.total 748,979,953,264`）；`OpenRouter` `nex-agi/nex-ic`（`created 12/17 10:50Z`（北京 `12/17 18:50`，早于本期窗口约 `11` 小时、**本期目录首见 / 补登**）、`$0.60`/`$2.40`、缓存读 `$0.012`、`is_open_weight: true`）**。 [附录 104](details.html) |\n"
    "|🟢 **`NVIDIA` `Nemotron-Labs-Cascade-3-30B-A3B` 开放权重（**`31.6B` `BF16` · MoE · `reasoning` / `agentic-coding` / `tool-use` · `license: other` → `openmdw-1.1`**）**"
    "| **无截止日（开放权重；`openmdw-1.1`，须读原文）** "
    "| 🟢 **`nvidia/Nemotron-Labs-Cascade-3-30B-A3B`（`created 12/18 05:31Z`（北京 `12/18 13:31`）、`lastModified 12/19 00:12Z`、`downloads 0` / `likes 135`、`31` 文件、`safetensors.total 31,577,937,344`、基座 `NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16`）；本抓次 `OpenRouter` 全量无对应 id**。 [附录 104](details.html) |"
)
