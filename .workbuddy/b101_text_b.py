# -*- coding: utf-8 -*-
"""101 期正文文本（下）：五 / 六 / 七 / 八 / 九 / 脚注模板 / 新增 4.2 行。"""

CH5 = """## 五、本期纠错清单（对 100 期）

1. **`100` 期 `4.2` 的 `Ergo` 行沿用了 `099` 的读数，没换成本期实抓。** `100` 期正文写「三仓 `51,784` / `6,894` / `3,785`（合计 `62,463`，`+4,206`）、`likes` `3,350`」；`100` 期实抓的三个仓是 `54,345` / `7,376` / `4,511`（合计 `66,232`），`likes` `3,371` —— 表体那一行整段是上一期数字。**处置：`101` 按 `100` 实抓 `54,345` / `7,376` / `4,511` → `101` 实抓 `58,692` / `7,674` / `5,896`（合计 `72,262`，`+6,030`）；`likes` `3,472`（`+101`）；错值不再当作基线。**
2. **`Runway` 企业版计数 `4`/`4` 是「原始 HTML 双份」，可见文本只有 `2`/`2`。** `100` 期把 `up to 2 months` 与 `Sign by 12/31` 各写成 `4` 处，理由是完整抓取；实际是横幅对象里 `desktop` 与 `mobile` 各存一份，去掉 `<script>` 后的可见文本只有 `2` 处（`101` 两次抓取均为 `2` 处）。**处置：`101` 起凡横幅词频统一按可见文本报；`4.1` 该行改回 `2`/`2` 并写明口径。**
3. **`100` 期 `4.2` 的 `OpenRouter` 行名还写着 `466/13/11`，正文已是 `469/15/13`。** 行名是 `099` 的旧值没随表体更新。**处置：`101` 行名改为 `473/17/14`（全量/`max_price=0`/`:free`），并在 `4.2` 行内写全五格。**
4. **`100` 期把 `OpenRouter` 的 `$0.08`/`$0.10` 写进了 `4.2` `DeepSeek-1214` 行，像是稳定平台价。** 该价在 `101` 抓次前已被改回官方价 `$0.15`/`$0.60`，并补 `6` 段 `overrides`；`100` 期原文「（`$0.08`/`$0.10`、`max_completion 943,718`、`text+image→text`）」里价格部分应读作「上架首日报价」。**处置：`4.2` 该行改写为 `$0.15`/`$0.60` + `6` 段 `overrides`；平台 momentary 价一律标明是「抓次报价」。**
5. **`100` 期窗口内漏登 `3` 个仓。** `tencent/LIVoice-Simul-4B`（`created 12/14 19:42` 北京）与 `nvidia/Qwen4-35B-A3B-NVFP4`（`created 12/15 04:00` 北京）都落在 `100` 期窗口（`12/14 18:07 → 12/15 12:45`）内，`nvidia/Amazon-FMR-Ergo-NVFP4`（`created 12/12 03:48` 北京）更早；`100` 的三章与 `4.2` 均未出现。**处置：`101` 补入 `4.2` 两行（`LIVoice` 与 `Xing-VL2.0-Decision`）并把两张 `NVFP4` 挂到 `Ergo` / `Qwen4` 两行；`LIVoice` 只记元数据（README `401`）。**

---

"""

CH6 = """## 六、避坑提示（本期补入 4 条：435–438）

- **`435` `overrides` 优先于基础价：有峰谷表时，`prompt`/`completion` 只是闲时基准。** `OpenRouter` 的 `deepseek-v4.1-flash-1214` 基础价 `$0.15`/`$0.60`，但 `overrides` 六段里工作日 UTC `01:00–04:00` 与 `06:00–10:00` 翻倍为 `$0.30`/`$1.20`。**只抄 `prompt`/`completion` 会把峰时价说成全时段价；写「起」不写「统一」。**
- **`436` 项数降 ≠ 金额降：被撤的卡可能没有折算标价。** `AIHOT` `58 → 55`（`−3`）而 `¥808 → ¥808`（`0`）；三张被撤的卡在 `ItemList` 里 `price: 0`、页面也没给 `≈¥` 标价，所以项数掉、总额不动。反向同样成立（`100` 期：项数平、金额 `+54` 是补标价）。**「项」与「额」两列分开实算，不可互推。**
- **`437` `max_price=0` ≠ 免费：还要看 `request` 字段。** `google/lyria-4` `prompt` 与 `completion` 都是 `0`，所以进了 `max_price=0` 与 `prompt=0`，但 `pricing.request: "0.1"` —— 每次调用收 `$0.10`。**`:free` 后缀池才是本报的零价池；`max_price=0` 只说明 token 价为零，录进「免费」前必须过 `request` 与 `input_cache_read` 两个字段。**
- **`438` 量化派生仓 ≠ 新模型发布；`gated: auto` 的 README 读不到。** `nvidia/Qwen4-35B-A3B-NVFP4` 与 `nvidia/Amazon-FMR-Ergo-NVFP4` 都带 `base_model:...`、`quantized`、`FP4`、`library_name: Model Optimizer`，是量化派生；`tencent/LIVoice-Simul-4B` 的 `gated: auto` 使 README 返回 `401`，只能记仓元数据。**没有 `base_model` 的新仓才按新模型登记；`401` 不推断为空文档。**

---

"""

CH7 = """## 七、按任务选型速查（延续 100 期 · 本期改 `19` 行）

| 你想要 | 选这个 | 本期变化 | 边界 |
| --- | --- | --- | --- |
| **零成本调 API、要免费池** | `OpenRouter` `:free` 池 | **`14` 条（`13 → 14`）：只进 `scaledown/toolcall-fast:free`（`$0/$0`、`100K`）；三格同涨（`17/14/18`）** | **只进不出第 2 次；`:free` 有速率限制；`max_price=0` 不等于免费（`lyria-4` 按次）** |
| **按官方价调 DeepSeek 新 Flash** | `OpenRouter` `deepseek/deepseek-v4.1-flash-1214` | **`$0.15`/`$0.60`（`+87.5%`/`+500%`）+ 峰时 `$0.30`/`$1.20`；缓存读 `$0.003`** | **平台价是抓次快照，不是厂商定价；峰时 UTC `01–04`/`06–10`** |
| **跑 DeepSeek 冒烟便宜** | `openrouter.ai` `deepseek-v4.1-flash-1214:batch` | **新进：`$0.05`/`$0.20`、缓存读 `$0.002`** | **`batch` 不是五折；同上 `1M` / `text+image→text`** |
| **写代码、要按量便宜的 DeepSeek** | `deepseek/deepseek-v4.1-flash-1017` | **`$0.045`/`$0.25`；输入 `+25%`、输出 `−50%`** | **旧快照仍被路由，但不是新模型；和 `1214` 别混** |
| **贵一点、要便宜的 GLM** | `z-ai/glm-5.3-flash` | **`$0.074`/`$0.24`（`+76.2%`/`+30.4%`），回到 `100` 期前；缓存读 `$0.02`（`−51.2%`）** | **一夜往返；缓存读与输入价 `0.074` 倒挂修正（读比输入便宜）** |
| **零成本调国产大模型** | `z-ai/glm-5.3:free`（`OpenRouter`） | **存活第 `3` 期；`$0/$0`、`1M`、`text→text`** | **随时可摘；基座未降** |
| **便宜调多模态新 Flash** | `qwen/qwen3.8-flash-next` | **新进：`$0.15`/`$0.50`、`262K`、`text+image+video→text`** | **付费；视频输入不等于能生成视频** |
| **要音频生成、按次** | `google/lyria-4` | **新进：`request $0.10`/次、`1M`、`text+audio→text+audio`** | **不是免费；`max_price=0` 会混进它** |
| **要图像多选分类、可商用的开源权重** | `XingChen-AGI/Xing-VL2.0-Decision-20261215` | **新仓：`26.1B`、`Apache-2.0`、`52.2 GB`；README 自报 `83.84`（`12,210` 题 / `11` 基准）** | **只做选择题，不生成文本/坐标；自报未复现** |
| **本地量化 Qwen4 / Ergo** | `nvidia/Qwen4-35B-A3B-NVFP4` / `nvidia/Amazon-FMR-Ergo-NVFP4` | **`39.9B` / `46.9 GB`（`7` 下载 / `58` 赞）与 `632.0B` / `659.8 GB`（`4` 下载 / `5` 赞）** | **NVFP4 量化派生，不是新模型；`Ergo-NVFP4` 许可 `other`** |
| **流式语音同传权重** | `tencent/LIVoice-Simul-4B` | **补登：`6.3B`、`15.1 GB`、`audio-to-audio`、`gated: auto`、`0` 下载 / `5` 赞** | **README `401` 读不到；不能写 WER / 延迟** |
| **写代码、要平台内免费模型** | `OpenCode` `-free` 池 | **`11` 个 `id` 不变；页 `117,033`（`+1,121`）全来自付费 `-fast`/`-ultra-fast`** | **免费段 `limited time` 无结束日；付费新档是另一回事** |
| **一键跑 `Qwen4`（`4-bit`）** | `unsloth/Qwen4-35B-A3B-GGUF` | **`31,858,394`（`+1,415,577`）/ `4,052` 赞；`GGUF` 合计 `89,800,165`（`+5,883,827`）未破 `9,000` 万** | **`limit=200` 打满；`96.0×` 官方仓** |
| **搬官方权重、要可审计** | `Qwen/Qwen4-35B-A3B` | **`331,870`（`+18,799`）/ `9,969` 赞；`-FP8` `231,550`（`+23,943`）** | **`downloads` 近 `30` 天口径** |
| **最强国产旗舰、但只能调 API** | **MiniMax `M4`** | **第 `12` 天官方仓仍无；第三方 `5` 仓仍是 `-test`/`seed`** | **官方文档写开源旗舰，`HF` 无官方仓；`pricing` 第 28 天无日期** |
| **要一个 $0 的浏览器 agent 额度** | `Google Antigravity` 个人免费档 | **`/pricing` `205,495` 连 `200`、首页 `229,428` 恢复 `200`；免费档仍 `1` 个模型 `Gemini 4 Hydrogen`** | **付费档新增 `Neon`/`Orchestrator`/`Claude 5.5`；免费档没有；配额仍无数字（第 `23` 期）** |
| **国内免费额度、要一页看全** | `AIHOT` Token 羊毛 | **`55` 项（`−3`）/ `¥808`（`0`）/ 页 `187,627`；`12/15` 三张卡撤下，今天只剩 `1` 张** | **首次「项减额平」；`¥` 是折算；卡册 `55`** |
| **免费 API 名录、要对比** | `freellm.net` | **`521` / `298` / `31` / `442`（四格全平，第 `2` 期）** | **第三方名录；与页字节不同源** |
| **视频生成、看 fal** | `fal` × `HappyWan` | **`12/14` 已过 `2` 天、页 `521,410` 未改；`2` 段第 `9` 次复核仍在** | **`250` 段按文案已过；`5` 折不是免费** |

---

"""

CH8 = """## 八、本期信源体系更新

**① 本期新增 `17` 个端点，`15` 个取到 `200`：** `hf_deepseek1214.json`、`or_ds1214.json`、`or_qwen38.json`、`or_kimik3.json`、`gh_trending2.html`、`hf_qwen4_author.json`、`minimax_api_news.html`、`zhipu_news.html`、`volc_news.html`、`ali_qwen_news.html`、`kimi_home.html`、`openai_news2.html`、`cursor_changelog3.html`、`rss_gh_trending.json`、`hn_algolia2.json`；`mistral_news2.html` 与 `runway_news3.html` 为 `000`。新增端点主要补 `OpenRouter` 的 `1214` / `qwen3.8` / `kimi-k3` 单条查询，以及 `MiniMax` / `智谱` / `火山` / `阿里` / `Kimi` 的官方消息页。

**② 对照用户 `T0–T4` 清单再抽 `15` 个新源，`10` 个取到 `200`：** `aws.amazon.com/blogs/machine-learning/`（`1,628,676`）、`machinelearning.apple.com/research`（`2,656,572`）、`seed.bytedance.com`（`330,373`）、`stepfun.com`（`3,290`）、`klingai.com`（`122,218`）、`baai.ac.cn`（`1,565`）、`cninfo.com.cn`（`109,543`）、`juejin.cn/ai`（`79,161`）、`bilibili.com`（`157,988`）、`aminer.cn`（`17,711`）。**`5` 个未取到**：`paperswithcode.com` `000`、`api.semanticscholar.org` `429`、`cohere.com/blog` `000`、`minicpm.cn` `000`、`zhihu.com/topic/.../hot` `403`。**新增源里 `stepfun.com` / `baai.ac.cn` 是极小页，本期只登记、不取数；`aminer.cn` 属评测线索层，按「评测站只作线索、不引分数排名」处理。**

**③ 重试恢复 `2` 个：** `antigravity.google/pricing` 首次 `000` → 重试 `200`（`205,495`）；`qbitai.html` 首次 `000` → 重试 `200`（`68,242`）。**重试后仍 `000` 的 `19` 个（去重）**：`aa_home`、`cognition_blog`、`deepmind_blog`、`grok_pricing`、`hn_front`、`lmarena`、`meta_ai_blog`、`meta_blog`、`mistral_news`、`mistral_news2`、`openai_chatgpt_pricing`、`papers_hf`、`perplexity_blog`、`runway_news`、`runway_news2`、`runway_news3`、`windsurf_pricing`、`windsurf_pricing2`、`xai_news`。

**④ 长期缺口（本期仍 `000`）**：`lmarena`（第 `32` 期）、`artificialanalysis.ai`（第 `31` 期）、`grok.com/pricing`（第 `20` 期）、`huggingface.co/papers`（本机 `000`，镜像 `hf_papers` 本期 `200` / `178,076`）。`caict` `412`、`openai_chatgpt_pricing` `000`。**`HN` 首页仍 `000`、`HN Algolia API` `200`（`48,608`）；`GitHub Trending` 第二镜像 `gh_trending2.html` `200`（`550,139`）。**

**⑤ `404` `10` 个 / `403` `3` 个：** `404` = `leiphone`、`gh_touchanything`、`autoclaw_m11w5`–`m11w8` 四个、`ithome_ai`、`devin_pricing`、`devin_changelog`、`qoder_events`；`403` = `geekpark`、`ms_ai_blog`、`producthunt_ai`。

---

"""

CH9 = """## 九、来源与核查说明

**本期一手来源（按引用顺序）**：`openrouter.ai/api/v1/models`（全量 `473` 与 `max_price=0` / `:free` / `:batch` / `:tee` 四个子集，`id` 已落盘；`?prompt_price=0` 沿用上期结论不单列）、`hf-mirror.com/api/models/XingChen-AGI/Xing-VL2.0-Decision-20261215` 与 `README.md`（`8,441` 字节）、`hf-mirror.com/api/models/deepseek-ai/DeepSeek-V4.1-Flash-1214`、`nvidia/Qwen4-35B-A3B-NVFP4`、`nvidia/Amazon-FMR-Ergo-NVFP4`、`tencent/LIVoice-Simul-4B`、`aihot.news/free-tokens`（`187,627`）、`aihot.news` 首页（`233,084`）、`freellm.net`（`175,958`）、`runway.com/pricing` 两次（均 `1,338,959`）、`runware.ai/pricing` 两次（`837,678` / `838,937`）、`fal.ai/happy-wan`（`521,410`）、`opencode.ai/docs/zen`（`117,033`）、`qoder.com` / `qoder.cn` 两版活动页（`863,297` / `618,751`）、`antigravity.google/pricing`（`205,495`）与 `antigravity.google/`（`229,428`）、`openai.com/index/introducing-gpt-6-3-astra/`（`597,772`）、`openai.com/pricing`（`876,007`）、`docs.devin.ai/desktop/models`（`742,674`）、`autoclaw.zhipuai.cn/blog/news`（`72,494`）、`www.minimaxi.com/pricing`（`333,027`）、`hf-mirror.com` 的 `27` 个单位详情 + `DeepSeek-1214` 单仓 + `?search=Qwen4-35B-A3B-GGUF&limit=200`、`?author=MiniMaxAI`、`?search=MiniMax-M4`、`?author=XingChen-AGI`。

**二手/聚合来源（已标注）**：`AIHOT`（Token 羊毛页与首页，只作线索与卡片文案）；`freellm.net`（第三方名录）；`Xing-VL2.0-Decision` 的 `83.84` 为仓库 README 自报。

**核查纪律**：① 每个数字都来自当次抓取的原文，**不做跨期相加、不做跨名单相减**；② `HF` 读数来自镜像（`huggingface.co` 本机 `000`）；③ `downloads` 为近 `30` 天口径、**可负增长、可整表冻结、可集中回补**；④ 聚合器**只作方向证据，不作官方口径**；⑤ **页字节一律 `wc -c`、同抓次配对**，跨抓次差值无意义；⑥ **「公告日」「仓的 `createdAt`」「可用名单」三件事分开写**；⑦ **没取到的页写「未复核」，不写「没变化」**；⑧ **半截响应整次作废**；⑨ **`overrides` 有则按段读，不把基础价当统一价**。

**已知限制**：① `OpenRouter` 调价原因官方未给；② `google/lyria-4` 按次计费，但本报未实测一次请求的计费单位；③ `LIVoice-Simul-4B` 的 README `401`，能力与指标未读；④ `Xing-VL2.0-Decision` 的 `83.84` 是自报、未独立复现；⑤ `fal` 的 `2` 段止日官方始终未给；⑥ `AutoClaw` 只能核到「公开博客没有」，不能写「停办」；⑦ `MiniMax M4` 官方权重仍无时间表；⑧ `Antigravity` 免费档配额仍无数字（第 `23` 期）；⑨ `OpenCode` 免费 `id` 背后的实际模型版本未实测；⑩ 带小时的倒计时**保留上期小时位、只进天数**，不足一天的部分未逐行重算。

---

"""
# Note: fix typo in CH9 line by replacing "huggingface.co/papers" etc.

FOOT = """### ④ 本期第四章脚注

**① 三态分布（按 `CSV` 逐行实算；`CSV` 本期已重跑，`@@TOTAL@@` 条与表体一致）**：

- **【A】已过期但状态仍非收口态：`@@A@@` 条（`100` 期 `45`，`@@D_A@@`）** —— 桶内最老的仍是 `腾讯老混元` 停服（`09-30`，**已过 `77` 天**，`Q04` 连续第 `71` 期未决）；`豆包工作 30 天订阅`（`10-17`，已过 `60` 天）、`腾讯智能体平台元器`（`10-29`，已过 `48` 天）；`fal HappyWan` 已过 `2` 天；最年轻的是 `杭州全城 Coding`（`12-09`，已过 `7` 天）。
- **【B】14 天内到期：`@@B@@` 条（`100` 期 `1`，`@@D_B@@`）** —— **本期清零**：唯一在桶内的 `电信星辰 MaaS`（`12/15`）已期满并收口，转入 `C` 桶；新入表的 `2` 条都无截止日，落 `D` 桶。
- **【C】已结束：`@@C@@` 条（`100` 期 `8`，`+1`）** —— `Qoder MiniMax M4` 仍在；**新进 `电信星辰 MaaS`（`12/15 23:59` 期满，`AIHOT` 已撤卡）**。
- **【D】日期无法解析：`@@D@@` 条（`100` 期 `222`，`@@D_D@@`）** —— **`100` 期 `CSV` 里 `5` 条旧名行（`AIHOT` / `Antigravity` / `OpenCode` / `OpenRouter` / `AutoClaw 小红书`）与本期的表体行名对不上，被重复计入；本期总账逐字回写后旧名归并（`−5`），同时 `4.2` 补入 `Xing-VL2.0-Decision-20261215` 与 `tencent/LIVoice-Simul-4B` 两行（`+2`）** → `222 − 5 + 2 = 220`。不是新活动（`4.1` 仍 `71`、`4.2` `65 → 67`）。
- **【E】窗口外（>14 天）：`@@E@@` 条（`100` 期 `6`，`0`）** —— 五条落 `12/31`、一条 `Runway` 企业版。
  **对账：`A@@A@@ + B@@B@@ + C@@C@@ + D@@D@@ + E@@E@@ = @@TOTAL@@`。** ✅ **`CSV` 按 `101` 表体重建，`@@TOTAL@@` 条与表体一致**；**`@@TOTAL@@ = 4.1 的 71 + 4.2 的 67 + 总账并入的 @@LEDGERONLY@@`**；**`282 → 280` 是总账旧名归并 `5` 条、再补入 `2` 条新行、并有一条 `电信星辰` 从 `B` 落 `C`（净 `−2`）**。

**② 色标与状态双口径（按 `CSV` 实算，共 `@@TOTAL@@`）**：

- **色标（状态列行首）**：🟢`@@GREEN@@` / 🟡`@@YELLOW@@` / ⚠`@@WARN@@` / 🟠`@@ORANGE@@` / ⚪`@@WHITE@@` / 🔴`@@RED@@` / 空`@@EMPTY@@` ＝ **`@@TOTAL@@`**
- **`classify()`（状态列语义）**：`live @@LIVE@@` / `pending @@PENDING@@` / `unclear @@UNCLEAR@@` / `switch @@SWITCH@@` / `over @@OVER@@` / `crit @@CRIT@@` ＝ **`@@TOTAL@@`**

**本期净变化：`C +1`（电信星辰 `B → C`）、`B −1`、`D −2`（旧名重复归并 −5、补入 2 行 +2）；`A` 与 `E` 不动。没有一条活动被归档、改期或移出；`5` 条旧名行只是账本重名归并、不是停办。** `B` 桶本期清零；`12/15` 三张卡里只有电信星辰进表，另两张是 `AIHOT` 卡、不进 `CSV`。

**⚠️ `🟢` 与 `live` 差 `@@GDIFF@@`，第 `15` 期仍在 —— 结构性差额，不是错误。** 差额出在 `OpenCode DeepSeek V4.1 Flash` 那一行（状态列同时含「口径」与「存疑」，`classify()` 先命中 `unclear`，色标却是 `🟢`）。**处置：差额每期实跑、不当常数、不追改历史。**

**③ 逐行 diff（按行名对齐）**：

- **`4.1` 共 `71` 行（`71 → 71`）**：**实质改写 `@@S41_SUB@@` 行**；**仅换数字 `@@S41_NUM@@` 行**（天数 `±1`、期数推进等）；**一字未动 `@@S41_SAME@@` 行**。**口径：带小时的短语保留上期小时位，只进天数**（第九章已知限制第 `10` 条）。
- **`4.2` 共 `67` 行（`65 → 67`，补入 `2` 行）**：**实质改写 `@@S42_SUB@@` 行**、**补入 `2` 行**（`Xing-VL2.0-Decision-20261215`、`tencent/LIVoice-Simul-4B`）；**仅换数字 `@@S42_NUM@@` 行**；**一字未动 `@@S42_SAME@@` 行**（含新行计 `67`）。
- **`0` 归档 / `0` 改期 / `2` 补入（`4.2` 新行）/ `0` 移出**：**`4.1` 结构零变动（`71 → 71`）；`4.2` 补 `2` 条 → 总账 `207 → 209`、`CSV` `282 → 280`（旧名归并）**。`电信星辰` 只在桶间移动（`B → C`），行数不变。

**④ `102` 期强制动作（`12` 条）**

1. **`OpenRouter` `473` 第 `2` 期**：免费三格（`17`/`14`/`18`）与 `:batch 89` 是否回落；`scaledown/toolcall-fast:free` 是否存活第 `2` 期；`google/lyria-4` 是否仍在 `max_price=0`（按次收费）、是否进 `:free`。
2. **`1214` 改回官方价后**：`$0.15`/`$0.60` 与 `6` 段 `overrides` 是否再动；`~deepseek/deepseek-flash-latest` 是否跟到新价；官方英文价目表是否改（`deepseek_pricing.html` 本期仍 `29,608` 字节）。
3. **连续第 `2` 晚 `17` 条调价**：`glm-5.3-flash` 是否再回弹或回落；`glm-5.1` / `glm-4.7` 是否续降；`1017` 的 `$0.045`/`$0.25` 是否保持；`1214:batch` 是否改价。
4. **`AIHOT` `55` / `¥808` 第 `2` 期**：`12/16` 的 `TRAE 国内版 MiniMax M4`（今天截止）是否撤下；页面是否补新卡；`¥808` 是否变；`43` 张「12月16日核实」隔日是否变 `12月17日`。
5. **`fal` `12/14` 之后第 `3` 天**：页面是否改过去时；`2` 段是否摘（第 `10` 次复核）；`250` 段领取口是否关闭。
6. **`Runway` / `Runware`**：`Kling` 过期第 `16` 天是否摘；`Runway` 页字节是否稳定在 `1,338,959`；`Runware` 同窗字节是否继续漂移；`pruna` 计数是否继续降；`klingai 20% OFF`（`12/21`）是否续。
7. **`HF` 回补第 `5` 期**：`27` 单位是否继续涨；`LongCat-2.5` 是否续跌、`LongCat-2.0` 回正是否延续；`ERNIE-Base` 是否连续第 `4` 期跌；`DeepSeek-1214` 下载是否续涨。
8. **`Qwen4` 的 `GGUF` 是否破 `9,000` 万**（`89,800,165`）；`unsloth` 是否破 `3,200` 万（`31,858,394`）；倍数 `96.0×` 是否继续收窄。
9. **`MiniMax M4` 第 `13` 天**：官方仓是否出现；第三方 `5` 仓是否被删；`www.minimaxi.com/pricing` 第二版第 `29` 天是否改文案。
10. **`AutoClaw` `M11W8` 剩余 `5` 天**：是否补挂；索引 `72,494` 字节是否终于变；`M11W5` `404` 第 `26` 期。
11. **`Xing-VL2.0-Decision` / `LIVoice` / 两张 `NVFP4`**：`Xing-VL` 是否起量、`likes` 是否破 `0`；`LIVoice` `gated` 是否仍 `auto`、README `401` 是否可读；两张 `NVFP4` 的 `downloads` 是否涨。
12. **`Astra` 第 `6` 天 `Free` 是否出现**；`Devin` 是否改过去时；`Antigravity` `/pricing` 是否连续第 `3` 期 `200`、`ag_home` 是否连 `200`；**长期缺口**：`lmarena`（下期第 `33` 期）/ `aa`（第 `32` 期）/ `grok`（第 `21` 期）各重试 `1` 次。

"""

NEW42 = (
    "|🟢 **`XingChen-AGI` `Xing-VL2.0-Decision-20261215`（**`Qwen3.8-27B` 底座 · 图像多选决策模型 · `26.1B` 总参 · `Apache-2.0`**）**"
    "| **无截止日（开放权重；官方未给回收日）** "
    "| 🟢 **`created 2026-12-15T12:16:47Z`（北京 `12/15 20:16`，窗口内）、`lastModified 12/15 12:30Z`、`zero-shot-classification`、`48` 文件、`usedStorage 52,224,546,216 B`（约 `52.2 GB`）、`downloads 0` / `likes 0`**。 "
    "README 自报 `Decision Index 0.3 Public Vision Suite` **`83.84`**（`12,210` 题 / `11` 个基准；`self-reported`，私有集另行评测）；**只做图像多选分类（`1–255` 个选项），不生成文本、坐标或检测框**。 "
    "**权重与边界见第一章第 `3` 条**。 [附录 100](details.html) |\n"
    "|🟢 **腾讯 `LIVoice-Simul-4B`（**流式同传 · `6.3B` · `audio-to-audio` · `gated: auto`**）**"
    "| **无截止日（开放权重；官方未给回收日）** "
    "| 🟢 **`created 2026-12-14T11:42:36Z`（北京 `12/14 19:42`，`100` 期窗口内漏登、本期补登）、`lastModified 12/15 08:43Z`、`BF16` `6,318,465,280` 参、`usedStorage 15,069,027,174 B`、`27` 文件、`audio-to-audio`、`gated: auto`、`downloads 0` / `likes 5`**。 "
    "卡头 `license: apache-2.0`，基座标签含 `Qwen/Qwen3.5-4B` / `Qwen3-0.6B` / `Voxtral-Mini-4B-Realtime-2602`；**README 本期 `401`（gated 未申请），只记仓元数据、不引文案**。 [附录 100](details.html) |"
)
