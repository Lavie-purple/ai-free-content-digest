# -*- coding: utf-8 -*-
"""103 期正文文本（下）：五 / 六 / 七 / 八 / 九 / 脚注模板 / 新增 4.2 行。"""

CH5 = """## 五、本期纠错清单（对 102 期）

1. **`102` 期把 `Mistral 5` 的 `HF` 仓与官方发布混成一条时间线。** 本期核到：两个 `NemoChonk` 仓 `created 12/16 13:27–13:29Z`（北京 `12/16 21:27–21:29`），官方博客落 `12/17`，`lastModified 12/17 21:45–21:46Z`（北京 `12/18 05:45–05:46`）。**处置：按 `413` 把「仓创建」「仓改」「官方公告」三件事分开写；仓早于公告约一天属补登，不写成当天发布。**
2. **`OpenRouter` 全量 `+1` 被上一期口径带偏成「免费池回升」。** `102` 期是「付费进、`:free` 出」，本期全量 `472 → 473` 是**两个付费 `Mistral 5` 档净进**、免费三格一格未动。**处置：全量与免费池分开写，免费三格用集合 diff 确认为 `0`，不写「免费池回升」。**
3. **`102` 期第三章把 `Astra` 发布页字节写成 `openai.com/pricing` 的数。** 本期按页分开：`Astra` 发布页 `611,155`（`+11,294`）、`openai.com/pricing` 另计。**处置：两个页各自记字节，不互相替代。**
4. **`102` 期脚注 `「Qwen4 GGUF 破 9,000 万」` 到本期已被越过。** 合计从 `95,950,168` 到 `102,366,702`，破 `1` 亿。**处置：`103` 起写「破 `1` 亿」、倍数基数改用官方主仓当期值 `378,565`（`92.3×`），不沿用上期 `93.9×`。**
5. **总账正文条目数要先跟头部对齐再回写。** `102` 期头部写 `211` 时正文两处仍是旧数；本期 `ledger103.py` 在回写前先断言正文 `211 / 69 / 142` 与全量表标题一致，避免再出现「头部改了、正文没改」。

---

"""

CH6 = """## 六、避坑提示（本期补入 4 条：443–446）

- **`443` 开源权重 ≠ 免费 API，且 `license: other` 要读原文。** `Mistral 5 Nano`/`Flash` 权重在 `HF` 免费下载，许可 `Mistral Ecosystem Open-Weight 5`（改版 `MIT`，模型托管商 / 大营收公司须另签）；`OpenRouter` 两档是付费 API、`is_open_weight: false`。**写「免费」前先拆四层：能下载 / 能跑 / 能商用 / API 是否收费；`license: other` 一律读 `LICENSE` 原文，不按「开源」二字放行。**
- **`444` 目录条数回升要看进的是谁，不写「免费池变大」。** `OpenRouter` 全量 `472 → 473`，进的两个都是付费档（`mistral-5-flash` / `-nano`）、免费三格全平。**先看新增 id 的 `pricing.prompt` 与是否带 `:free`，再决定写「目录回升」还是「免费池变化」；两条线不混。**
- **`445` 平台价可以两期反向，同一 id 翻倍后腰斩是常态。** `deepseek-v4-pro-0813` 与 `~pro-latest` 从 `$0.66`/`$1.98` 翻倍（`102`）又腰斩回 `$0.66`/`$1.98`（`103`）；`qwen3.8-27b` 单期输入 `+1185.7%`。**「涨幅记录」要带抓次日期，不把单次快照写成趋势；别名 `~` 与主线同动、不重复计。**
- **`446` 项数不变时额度仍可动，核实日是刷新标签不是开始日。** `AIHOT` `54` 项集合零变化，页自报折算 `¥810 → ¥809`；核实日标签从 `41` 张 `12/17` 转为 `29` 张 `12/18`。**「项数持平」不等于「额度冻结」， diverge 时只引页自报、不配平；核实日只证聚合页刷新过，不证活动开始。**

---

"""

CH7 = """## 七、按任务选型速查（延续 102 期 · 本期改 `18` 行）

| 你想要 | 选这个 | 本期变化 | 边界 |
| --- | --- | --- | --- |
| **零成本调 API、要免费池** | `OpenRouter` `:free` 池 | **`13` 条（`13 → 13`）：三格全平（`16/13/17`）、无进无出** | **目录回升 `+1` 来自两个付费档，与免费池无关；`max_price=0` 含按次的 `lyria-4`** |
| **下载开源前沿模型自托管** | `Mistral 5 Nano` / `Flash`（`NemoChonk`） | **新开源：`Nano 95B/7B` / `Flash 422B/24B` · `1M` · `Mistral Ecosystem Open-Weight 5`（改版 MIT）** | **权重免费下载、API 付费；托管商/大营收公司须另签；`created` 早于公告约 1 天** |
| **按平台低价调 DeepSeek 新 Flash** | `OpenRouter` `deepseek/deepseek-v4.1-flash-1214` | **`$0.034`/`$0.46` 一格未动、`overrides` 仍未回填** | **平台侧价，官方仍 `$0.15`/`$0.6`；无峰谷段** |
| **按官方价核 DeepSeek** | `docs.deepseek.com` 价目页 | **英文价目页未重取（沿用 `102`）** | **闲时 `$0.15`/`$0.6`、峰时 `$0.3`/`$1.2` 未动** |
| **调 DeepSeek 0801 / pro** | `deepseek/deepseek-v4-pro-0813` | **`$0.66`/`$1.98`（`−50%`，`102` 翻倍后回吐）** | **平台价两期反向，按抓次快照记** |
| **要便宜的 GLM** | `z-ai/glm-5.3-flash` | **`$0.042`/`$0.184`（`−43.2%`，缓存读 `$0.041`）** | **与 `102` 的 `$0.074` 回落；别名同动** |
| **零成本调国产大模型** | `z-ai/glm-5.3:free` | **存活第 `5` 期；`$0/$0`、`1M`** | **随时可摘** |
| **开源研究型 agent 模型** | `perplexity-ai/hydra-1-flash` | **`321B` MoE、`MIT`、`FP8-GPTQ`；`170` 下载（`+168`）/`69` 赞 —— 补登后首度起量** | **自报分数未复现；Vals 排名是榜单口径** |
| **实时语音 / 全双工（免费层）** | `Gemini Live 1` / `Live Duplex 1` | **`live-1` GA、`duplex-1` `v1beta`，免费 + 付费层（沿用 `102`）** | **并发按档限；未直抓官方页** |
| **医疗影像/文本离线检索** | `google/embeddinggemma-biomed` | **新开源：`270M`/`440M`/`740M`、`8192` 上下文、`HAI-DEF Terms`、`109` 下载** | **权重免费、分数自报未复现；`license: other` 须读原文** |
| **国内每日大额免费 Token** | 七牛云 `Conatus`（`qiniu/conatus-free`） | **已实名每日 `1` 亿；充值后 `10` 亿；到 `12/31`（距今 `13` 天）** | **要实名；不结转；本期未重取官方页** |
| **写代码、要平台内免费模型** | `OpenCode` `-free` 池 | **`11` 个 `id` 不变；页 `129,063` 两期同值** | **免费段 `limited time` 无结束日** |
| **一键跑 `Qwen4`（`4-bit`）** | `unsloth/Qwen4-35B-A3B-GGUF` | **`34,959,868`（`+1,533,583`）；`GGUF` 合计 `102,366,702` 破 `1` 亿** | **`limit=200` 加满，是下界；`92.3×` 官方仓** |
| **搬官方权重、要可审计** | `Qwen/Qwen4-35B-A3B` | **`378,565`（`+22,603`）；`-FP8` `387,543`（`+77,870`）** | **`downloads` 近 `30` 天口径** |
| **最强国产旗舰、但只能调 API** | **MiniMax `M4`** | **第 `14` 天官方仓仍无；定价页 `287,115`（`+70`）** | **第三方 `5` 仓是社区；无开源时间表** |
| **要一个 $0 的浏览器 agent 额度** | `Google Antigravity` 个人免费档 | **`/pricing` 连续第 `4` 期 `200`、仍 `$0/month` + `1` 个 `Gemini 4 Hydrogen`** | **配额仍无数字（第 `25` 期）** |
| **国内免费额度、要一页看全** | `AIHOT` Token 羊毛 | **`54` 项（`0`）/ `¥809`（`−1`）/ 页 `185,322`；核实日转向 `12/18`** | **折算自报、不配平；卡册 `54`** |
| **视频/图像分发层促销** | `Runway` / `Runware` | **`Kling` 过期第 `17` 天仍挂；`Runware` 页 `+33,796` 但 `endsAt` 仍 `6` 个** | **分发层页；过期横幅留在数组是常态** |

---

"""

CH8 = """## 八、本期信源体系更新

**① 本期主抓（窗口 `12/17 17:45 → 12/18 05:50`）：** `openrouter.ai/api/v1/models` 全量 `473` + 四切片；`mistral.ai/news/mistral-5/`（官方博客）；`hf-mirror.com` 的 `NemoChonk` 两仓、`embeddinggemma-biomed` 三仓、`27` 单位详情（串行）+ 单列仓 + `?search=Qwen4-35B-A3B-GGUF&limit=200`；`aihot.news/free-tokens`（`185,322`）+ 首页；`freellm.net`（`175,654`）；`runway.com/pricing`（`1,340,204`）+ `runware.ai/pricing`（`879,515`）；`fal.ai/happy-wan`（`529,560`）；`opencode.ai/docs/zen`（`129,063`）；`qoder.com`/`qoder.cn`（`866,962`/`619,504`）；`antigravity.google/pricing`（`205,495`）+ 首页（`229,565`）；`openai.com/index/introducing-gpt-6-3-astra/`（`611,155`）；`docs.devin.ai/desktop/models`（`742,668`）；`autoclaw.zhipuai.cn/blog/news`（`72,494`）；`www.minimaxi.com/pricing`（`287,115`）。

**② 重试恢复 `200` 的关键页：** `ag_pricing`（`205,495`）、`ag_home`（`229,565`）、`deepmind_blog`（`189,106`）、`hf_papers`（`650,001`）—— 首抓 `000` 后重试恢复，按 `079`「关键页首次 `000` 必须重试」。

**③ 本期 `000` / 缺口：** `aa_home` 本期 `000`（上期 `874,694`，`Artificial Analysis` 缺口重新打开）；`lmarena`、`grok_pricing`、`meta_blog`、`xai_news`、`hn_front` 仍 `000`/`0`。**长期缺口**：`lmarena`（第 `34` 期）、`grok.com/pricing`（第 `22` 期）、`aa`（新缺口，下期重试）。

**④ `404` / `403`：** `autoclaw_m11w5`–`m11w9`、`devin_pricing`、`ithome_ai` 等仍 `404`；`producthunt_ai` 等 `403`。`Anthropic Conjectures` 官方页实测返回 `404`（正文为 Claude 写的 404 诗），**不收录、只记一次探测**。

**⑤ 新信源抽样（用户 `T0–T4` 清单）：** 本期未扩大抽样，沿用 `098` 的 27 个抽样结论（11 个 `200`、16 个 `000`/`403`/`404`）；`aihot.news` 主站可读，`aihot.virxact.com` 与主站同字节。

---

"""

CH9 = """## 九、来源与核查说明

**本期一手来源（按引用顺序）**：`mistral.ai/news/mistral-5/`（`December 17, 2026`）、`hf-mirror.com/api/models/mistralai/NemoChonk-Nano-95B-A7B-Preview` 与 `…-Flash-422B-A24B-Preview`、`hf-mirror.com/api/models/google/embeddinggemma-biomed` / `litert-community/…` / `ggml-org/…GGUF`、`openrouter.ai/api/v1/models`（全量 `473` 与 `max_price=0` / `:free` / `:batch` / `:tee` 四个子集，`id` 已落盘）、`blog.google/innovation-and-ai/technology/health/embeddinggemma-biomed`（`Dec 17, 2026`）、`aihot.news/free-tokens`（`185,322`）、`aihot.news` 首页、`freellm.net`（`175,654`）、`runway.com/pricing`（`1,340,204`）、`runware.ai/pricing`（`879,515`）、`fal.ai/happy-wan`（`529,560`）、`opencode.ai/docs/zen`（`129,063`）、`qoder.com` / `qoder.cn`（`866,962` / `619,504`）、`antigravity.google/pricing`（`205,495`）与 `antigravity.google/`（`229,565`）、`openai.com/index/introducing-gpt-6-3-astra/`（`611,155`）、`docs.devin.ai/desktop/models`（`742,668`）、`autoclaw.zhipuai.cn/blog/news`（`72,494`）、`www.minimaxi.com/pricing`（`287,115`）、`hf-mirror.com` 的 `27` 个单位详情 + 单列仓 + `?search=Qwen4-35B-A3B-GGUF&limit=200`、`?author=` 组织列表、`blog.google/technology/ai/` 与 `deepmind_blog`（`189,106`）。

**二手/聚合来源（已标注）**：`AIHOT`（羊毛页、首页，只作线索与转引）；`freellm.net`（第三方名录）；`openai.com/news` 列表与 `pricing` 页（`Skydive` 只到列表 + 定价页标注，官方公告页未直抓）；`about.fb.com`（经 `AIHOT` 条目转引 `Muse Video 2` / `Muse Image 2`）。

**核查纪律**：① 每个数字都来自当次抓取的原文，**不做跨期相加、不做跨名单相减**；② `HF` 读数来自镜像（`huggingface.co` 本机 `000`）；③ `downloads` 为近 `30` 天口径、**可负增长、可整表冻结、可集中回补**；④ 聚合器**只作方向证据，不作官方口径**；⑤ **页字节一律 `wc -c`、同抓次配对**；⑥ **「公告日」「仓的 `createdAt`」「上架日」三件事分开写**；⑦ **没取到的页写「未复核」，不写「没变化」**；⑧ **半截响应整次作废**；⑨ **`overrides` 有则按段读；本轮 `1214` 的 `overrides` 仍未回填**；⑩ **平台价与官方价分列，不互相替代**；⑪ **开源权重与免费 API 分四层核**，不因「开源」二字放行免费结论。

**已知限制**：① `Mistral 5` 官方分数未复现、`license` 原文有营收门槛；② `EmbeddingGemma` 自报分数未复现、`HAI-DEF Terms` 原文未逐条核；③ `OpenAI Skydive` 官方公告页未抓、`$100`/月来自 `AIHOT` 描述；④ `Gemini Live 1` / `Duplex 1` 官方页未直抓（沿用 `102` 转引）；⑤ `七牛云 Conatus` 底层模型未公布、本期未重取官方页；⑥ `15` 条调价原因官方未给；⑦ `AutoClaw` 只能核到「公开博客没有」；⑧ `MiniMax M4` 官方权重无时间表；⑨ `Antigravity` 配额仍无数字（第 `25` 期）；⑩ 带小时的倒计时**保留上期小时位、只进天数**，不足一天的部分未逐行重算；⑪ `aa_home` 本期 `000`、缺口重开。

---

"""

FOOT = """### ④ 本期第四章脚注

**① 三态分布（按 `CSV` 逐行实算；`CSV` 本期已重跑，`@@TOTAL@@` 条与表体一致）**：

- **【A】已过期但状态仍非收口态：`@@A@@` 条（`102` 期 `44`，`@@D_A@@`）** —— 桶内最老的仍是 `腾讯老混元` 停服（`09-30`，**已过 `79` 天**，`Q04` 连续第 `73` 期未决）；`豆包工作 30 天订阅`（`10-17`，已过 `62` 天）、`腾讯智能体平台元器`（`10-29`，已过 `50` 天）；最年轻的是 `杭州全城 Coding`（`12-09`，已过 `9` 天）。**无新增无移出。**
- **【B】14 天内到期：`@@B@@` 条（`102` 期 `7`，`@@D_B@@`）** —— 五条 `12/31` 旧档（`Gemini 3.8 Flash`、`Moonshot K2`、`腾讯云 TokenHub`、`微信小程序`、`Hy4 flash` 工作台限免）+ `七牛云 Conatus`（`12/31`）+ `fal` 顺延（`12/21`）仍在窗口（`12/31` 距 `12/18` 为 `13` 天）；**本期 `Runway` 企业版（`1/1`）因基准日推进，距 `12/18` 正好 `14` 天，从 `E` 桶自然进入 `B` 桶（`+1`）**。无其它进出。
- **【C】已结束：`@@C@@` 条（`102` 期 `9`，`@@D_C@@`）** —— `Qoder MiniMax M4`、`电信星辰 MaaS` 仍在；无进出。
- **【D】日期无法解析：`@@D@@` 条（`102` 期 `222`，`@@D_D@@`）** —— **`4.2` 补入 `2` 行无截止日权益（`Mistral 5` 开放权重、`EmbeddingGemma for Biomedicine` 开放权重），各 `+1`**；无旧名归并。
- **【E】窗口外（>14 天）：`@@E@@` 条（`102` 期 `1`，`@@D_E@@`）** —— **空桶**：原唯一的 `Runway` 企业版（`1/1`）距 `12/18` 进入 `14` 天窗口，本期移入 `B` 桶（`−1`）。
  **对账：`A@@A@@ + B@@B@@ + C@@C@@ + D@@D@@ + E@@E@@ = @@TOTAL@@`。** ✅ **`CSV` 按 `103` 表体重建，`@@TOTAL@@` 条与表体一致**；**`@@TOTAL@@ = 4.1 的 72 + 4.2 的 71 + 总账并入的 @@LEDGERONLY@@`**；**`283 → 285` 是 `4.2` 补 `2` 行（`Mistral 5`、`EmbeddingGemma`），无删行**。

**② 色标与状态双口径（按 `CSV` 实算，共 `@@TOTAL@@`）**：

- **色标（状态列行首）**：🟢`@@GREEN@@`（`102` 期 `208`，`@@GDIFF_P1@@`）/ 🟡`@@YELLOW@@` / ⚠`@@WARN@@` / 🟠`@@ORANGE@@` / ⚪`@@WHITE@@` / 🔴`@@RED@@` / 空`@@EMPTY@@` ＝ **`@@TOTAL@@`**
- **`classify()`（状态列语义）**：`live @@LIVE@@`（`102` 期 `207`，`@@LDIF_P1@@`）/ `pending @@PENDING@@` / `unclear @@UNCLEAR@@` / `switch @@SWITCH@@` / `over @@OVER@@` / `crit @@CRIT@@` ＝ **`@@TOTAL@@`**

**本期净变化：`live +2`、`🟢 +2`（两条新登记 `Mistral 5` 开放权重 / `EmbeddingGemma` 开放权重）；其余状态与色标全部不动。`0` 归档 / `0` 改期 / `2` 补入（`4.2` 两行）/ `0` 移出。**

**⚠️ `🟢` 与 `live` 差 `@@GDIFF@@`，第 `17` 期仍在 —— 结构性差额，不是错误。** 差额出在 `OpenCode DeepSeek V4.1 Flash` 那一行（状态列同时含「口径」与「存疑」，`classify()` 先命中 `unclear`，色标却是 `🟢`）。**处置：差额每期实跑、不当常数、不追改历史。**

**③ 逐行 diff（按行名对齐）**：

- **`4.1` 共 `72` 行（`72 → 72`，不增不减）**：**实质改写 `@@S41_SUB@@` 行**；**仅换数字 `@@S41_NUM@@` 行**（天数 `±1`、期数推进等）；**一字未动 `@@S41_SAME@@` 行**（按 `72` 行对齐）。**口径：带小时的短语保留上期小时位，只进天数**（第九章已知限制第 `10` 条）。
- **`4.2` 共 `71` 行（`69 → 71`，补入 `2` 行）**：**实质改写 `@@S42_SUB@@` 行**、**补入 `2` 行**（`Mistral 5` 开放权重、`EmbeddingGemma for Biomedicine` 开放权重）；**仅换数字 `@@S42_NUM@@` 行**；**一字未动 `@@S42_SAME@@` 行**（按 `69` 行对齐，含新行计 `71`）。
- **`0` 归档 / `0` 改期 / `2` 补入 / `0` 移出**：**`4.2` 补 `2` 条 → 总账 `211 → 213`、`CSV` `283 → 285`**。`OpenRouter` 免费档行随目录读数改名（`472/16/13 → 473/16/13`，全量 `+1`），总账同步改名、不计新增。

**④ `104` 期强制动作（`12` 条）**

1. **`OpenRouter` `473` 第 `2` 期**：全量是否续升；免费三格（`16`/`13`/`17`）是否变动；`mistral-5-flash` / `-nano` 是否进 `:free`、`morph-v3-fast:batch` 是否回归；`google/lyria-4` 是否仍在 `max_price=0`（按次收费）。
2. **`Mistral 5` 权重第 `2` 天**：`NemoChonk` 两仓 `downloads` 是否起量（本期 `0`）、`likes` 是否续涨；`license` 原文是否更新；`OpenRouter` 两档是否进免费池；官方 `mistral.ai/news` 是否补 benchmark 复现。
3. **`qwen3.8-27b` `+1185.7%` 与 `0813` 腰斩**：是否回弹；`1214` 平台价 `$0.034`/`$0.46` 的 `overrides` 是否回填；同抓次变动数是否仍 `15` 条；`glm-5.3-flash` 是否续降。
4. **`AIHOT` `54` / `¥809` 第 `2` 期**：`¥809` 是否随同名重算再动；`12/18` 核实日是否继续扩散；`七牛云 Conatus` 卡是否在；项数集合是否仍 `54`。
5. **`fal` `12/21` 第 `3` 天**：`250` 段领取口是否开到 `12/21`；`2` 段是否摘（第 `12` 次复核）；页字节 `529,560` 是否再变。
6. **`Runway` / `Runware`**：`Kling` 过期第 `18` 天是否摘；`Runway` 页字节 `1,340,204` 是否稳定；`Runware` 页 `879,515`（`+33,796`）是否回落、`endsAt` 是否仍 `6` 个。
7. **`HF` 回补第 `7` 期**：`27` 单位是否续涨（`+210,391` 后）；`LongCat-2.5` / `LongCat-2.0` / `ERNIE-Base` 两仓是否连续第 `3` 期跌；`DeepSeek-1214` 是否续涨（`66,827`）；`hydra`（`170`）/ `LIVoice` / `Xing-VL` / 两张 `NVFP4` 是否续量。
8. **`Qwen4` 的 `GGUF` 是否在 `1` 亿上站稳**（`102,366,702`）；`unsloth` 是否破 `3,500` 万（`34,959,868`）；倍数 `92.3×` 是否续收窄；`200` 条名次是否再换 `12` 进 `12` 出。
9. **`EmbeddingGemma for Biomedicine` 第 `2` 天**：`google/embeddinggemma-biomed` `downloads 109` 是否起量、`likes 31` 是否涨；`LiteRT` / `GGUF` 仓是否起量；`HAI-DEF Terms` 原文是否补核。
10. **`MiniMax M4` 第 `15` 天**：官方仓是否出现；第三方 `5` 仓是否被删；`www.minimaxi.com/pricing` `287,115` 是否再变；`H3-Image` 第二版第 `31` 天是否改文案。
11. **`AutoClaw` `M11W8` 第 `5` 天 / `M11W9` 第 `3` 天**：是否补挂；索引 `72,494` 字节七期同值是否被打破；`M11W5` `404` 第 `28` 期。
12. **`Astra` 第 `8` 天 `Free` 是否出现**；`Devin` 是否改过去时、`pricing 404` 第 `9` 期；`Antigravity` `/pricing` 是否连续第 `5` 期 `200`；**长期缺口**：`lmarena`（第 `35` 期）/ `grok`（第 `23` 期）/ `aa`（新缺口，本期 `000`）各重试 `1` 次。

---

"""

NEW42 = (
    "|🟢 **`Mistral` `Mistral 5 Nano` / `Flash` 开放权重（**代号 `NemoChonk` · `Nano 95B` 总参 / `7B` 激活、`Flash 422B` / `24B` 激活 · `1M` 上下文 · 多模态 + agentic + reasoning + coding · 与 `NVIDIA` 联合、`Mistral Ecosystem Open-Weight 5`（改版 `MIT`）**）**"
    "| **无截止日（开放权重；`license: other` 须读原文，模型托管商 / 大营收公司须另签）** "
    "| 🟢 **`HF` 仓 `mistralai/NemoChonk-Nano-95B-A7B-Preview`（`created 12/16 13:29Z`、`627` 赞）与 `…-Flash-422B-A24B-Preview`（`created 12/16 13:27Z`、`235` 赞），均 `downloads 0`、`lastModified 12/17 21:45–21:46Z`（北京 `12/18 05:45–05:46`，窗口末）。仓 `created` 早于官方公告（`December 17, 2026`）约 `1` 天 → 补登口径（避坑 `443`）。 `OpenRouter` 以付费档 `mistral-5-flash`（`$0.105`/`$0.30`）、`mistral-5-nano`（`$0.0525`/`$0.15`）上架、`is_open_weight: false` —— 权重免费下载、API 按量付费、未进免费池**。 [附录 103](details.html) |\n"
    "|🟢 **`Google` `EmbeddingGemma for Biomedicine` 开放权重（**医疗多模态嵌入 · 文本 `270M` / 图文 `440M` / 统一 `740M`（含 `300M` 音频编码器）· `768` 维 · `8192` 上下文 · `HAI-DEF Terms of Use`**）**"
    "| **无截止日（开放权重；`license: other` → `HAI-DEF Terms`，须读原文）** "
    "| 🟢 **`google/embeddinggemma-biomed`（`created 11/20 23:42Z`、`lastModified 12/17 16:52Z`（北京 `12/18 00:52`）、`downloads 109` / `likes 31`）；端侧 `litert-community/embeddinggemma-biomed-740m-litert-lm` 与 `ggml-org/embeddinggemma-biomed-GGUF` 均 `0` 下载。 官方博客 `Dec 17, 2026`：映射医学影像 / 临床文本 / 单细胞基因表达到同一嵌入空间，配合 `MedGemma 2` 做本地 `RAG`，自报 `33` 项基准中 `32` 项超基线。 `HF`/`Gemini`/`Kaggle` 可下、`LiteRT-LM`/`GGUF`/`Ollama` 支持**。 [附录 103](details.html) |"
)
