# -*- coding: utf-8 -*-
"""106 期正文文本（下）：五 / 六 / 七 / 八 / 九 / 脚注模板。"""

CH5 = """## 五、本期纠错清单（对 105 期）

1. **`105` 期 `4.1` 的 `ERNIE 5.5 Flash Preview` 行写「同日在 `OpenRouter` 出现 `:free` 零价条目」是误写（且与本行状态列自相矛盾）。** 同行状态列已写「`:free` 端点连续第 `8` 期缺席，基座仍 `$0.28`/`$1.13`」；`106` 期全量 `480` 条复核：`ERNIE` 相关只有 `baidu/ernie-5.5-flash-preview`（`$0.28` / `$1.13`、缓存 `$0.028`、`1,024,000` 上下文、`is_open_weight true`）与 `baidu/ernie-light-dt-1.0-intl`，`:free 14` 个 id 里没有 ERNIE 条目，`zero` / `free` 两个集合本期 `diff` 均为空。**处置：`106` 期该行不再写「出现 `:free` 零价条目」，只记三仓下载、`?author=baidu` `43` 仓与 `:free` 缺席（第一章第 `3` 条）。**
2. **`105` 期 `4.2` 的 `Inkling-2-Small` 行用 `?author=tmlab` 列表口径 `229,980` / `758` 当读数，未与详情对照。** `106` 期经 WebFetch 直取详情：`thinkingmachines/Inkling-2-Small` `downloads 227,853` / `likes 760`（`created 2026-11-04T19:51:05Z`、`lastModified 2026-11-20T14:09:59Z`、`apache-2.0`、`gated false`、`36` 文件 / `24` 分片、`safetensors.total 594,050,672,720`、`usedStorage 393,509,649,692`）；同门 `Inkling-2-Small-MXFP8` 列表 `6,227` / `28` → 详情 `5,793` / `28`（`created 11-04T19:51:29Z`、`lastModified 11-20T14:10:39Z`、`8` 分片口径 `48` 分片、`fp8`）。**两仓详情都比 `105` 期列表值低（`−2,127` / `−434`），`likes` 反高 `2` —— 列表是缓存、`downloads` 是近 `30` 天滚动**。**处置：`106` 期该行改按详情写 `227,853` / `760`，列表只作仓清单（避坑 `457`）。**
3. **`105` 期第二章第 `1` 节把「卡册」列成独立指标行并写「变化 `0`」，实际它与项数同值、不是独立指标。** `105` 期 `56` 项 / 卡册 `56` 张，`106` 期 `55` 项 / 卡册 `55` 张 —— 每项一张卡（项数 `−1`，卡册同步 `−1`）；且页面「我的卡册」是登录用户视角文案，不是全站使用量。**处置：`106` 期表格保留该行只作「与项数同步」注记，不单列为独立统计。**
4. **`105` 期把 `Antigravity` `/pricing` 的单次字节跳变 `+125,621` 写进标题（`334,815` 字节（`+125,621`）），未说明这是一次性差异。** `106` 期同页 `334,815` 字节（`0`）、`md5` 变、可见词频逐项同值（`Gemini Helium` `9` / `Gemini Hydrogen` `7` / `Models included` `6` / `$19.99` `1`），说明 `+125,621` 只是 `104 → 105` 的一次性抓取差异，不是持续增长。**处置：`106` 期该行与第三章第 `5` 节只写 `md5` + 词频，不再把单次跳变写成趋势。**
5. **`105` 期用 `Kling` 词频 `18` 处给 `Kling 4.0` 五折横幅做旁证，口径太宽。** `106` 期原始 HTML 逐项计数：`Kling` `18` 处（与上期同值，是泛称，含 `Kling 4.5` 等套餐名）、**`Kling 4.0` `5` 处**（旧横幅与旧描述内）、`Kling 4.5` / `Seedance 2.6` 已进套餐表（可见文本 `4.0 → 4.5` 三处、`2.5 → 2.6` 两处）、`promoBanners` 仍 `3` 条、`kling4DiscountBadge "25% off"` 与 `kling4DiscountTooltip "25% off Kling 4.0 generations until November 30."` 未摘。**处置：`106` 期 `Kling 4.0` 与 `Kling` 泛称分列写（避坑 `455` 的同源纪律：计数必须写明是哪个词）。**

---

"""

CH6 = """## 六、避坑提示（本期补入 4 条：455–458）

- **`455` 全量 `+1` / `:tee +1` ≠ 免费池扩容：先看进的是哪个后缀、哪一格。** 本期 `OpenRouter` 全量 `479 → 480`（进 `1` / 出 `0`），新增的是 `thinkingmachines/inkling-2-small:tee` —— 付费价点 `$0.30` / `$1.00`，`:tee` 从 `16` 到 `17`；`:free 14`、零价 `18`、`max_price=0 17`、`prompt=0 18`、`:batch 91` 全部不动。**`:tee` / `:batch` 是路由后缀；`max_price=0 17` ＝ `:free 14` ＋ `lyria` 三条按次；`prompt=0 18` ＝ 上二者再并 `openrouter/free`；写「扩容」只能指 `:free` 池。**
- **`456` `pricing` 里新增的非 token 键（`web_search: '0.012'`）不并进 token 单价、不换算。** 本期 `amazon/ergo-1.0` 三项 token 价各 `+28.2% / +28.2% / +16.6%` 之外，`pricing` 字典多出 `web_search: '0.012'` —— 原值未标单位（按次还是按千次未知），本报告只按原文记 `'0.012'`，**不写「每百万 token」、不并进 `prompt` / `completion` 涨跌幅、不据此算折合**；同理 `input_cache_read` 被删（`gemma-3-27b-it`）也只记「删字段」，不当成降价。
- **`457` `?author=` 列表与详情是两个接口、两个时间点：数字冲突以详情为准，列表只作仓清单。** 本期 `Inkling-2-Small` 详情 `227,853` / `760`，而 `105` 期 `?author=tmlab` 列表为 `229,980` / `758`（高 `2,127` / 低 `2`）；`Inkling-2-Small-MXFP8` 列表 `6,227` → 详情 `5,793`。**`downloads` 是近 `30` 天滚动口径，可负增长；列表来自缓存、可旧于详情也可高于详情。引用时必须写明接口（详情 / 列表），不混用。**
- **`458` `expiration_date` 新增是目录字段，不是「免费到期」、不进 `4.1`。** 本期 `moonshotai/kimi-k2.5` 新增 `expiration_date 2027-01-26`（全量带该字段 `23 → 24` 条）；同抓次 `is_moderated` `140 → 141`（`amazon/ergo-1.0`、`qwen/qwen3.8-27b:tee` `false → true`、`kimi-k2.5` `true → false`）。**这些不是价格、不是活动截止日，`4.1` 只收官方活动条款给的日期；`kimi-k2.5` 的 token 价本期未动（输入 `$0.60` / 输出 `$3.00`），只新增缓存读 `$0.10`。**

---

"""

CH7 = """## 七、按任务选型速查（延续 105 期 · 本期改 `20` 行）

| 你想要 | 选这个 | 本期变化 | 边界 |
| --- | --- | --- | --- |
| **零成本调 API、要免费池** | `OpenRouter` `:free` 池 | **`14` 条不变（与 `105` 同）；全量 `479 → 480`（仅 `:tee +1`）；`17/14/18/91/17`** | **`max_price=0 17` 含 `lyria` 按次三条；`prompt=0 18` 还含 `openrouter/free`；五格不是同一集合** |
| **便宜调 DeepSeek 新 Flash** | `openrouter.ai` 的 `1214` / `1214:batch` | **`1214` 主线 `$0.034`/`$0.60` 未动；`1214:batch` `$0.05 → $0.045` / `$0.15 → $0.191`、缓存 `$0 → $0.002`；`1017` `$0.098`/`$0.294` 未动** | **同抓次 `pricing` `15` 行数字变动 + `1` 行仅字段；平台价单期快照** |
| **按官方价核 DeepSeek** | `docs.deepseek.com` 价目页 | **`29,608` 字节、`md5` 同值（未变）** | **闲时 `$0.15`/`$0.6`、峰时 `$0.3`/`$1.2`、缓存 `$0.003`/`$0.006` 均未动** |
| **30B 开源多模态、单卡本地跑** | `meta-models/Muse-Glimmer-1.5-30B` | **`14,907`（`+10,262`）/ `1,190` 赞（`+343`）；同族 `GGUF` `600,942` / `295`、`8` 仓合计 `702,182`** | **`Apache-2.0`；`OpenRouter` `$0.30`/`$1.20`；`downloads` 近 `30` 天滚动** |
| **新开源、要 `:free` 同日可调** | `prime-intellect/intellect-4` / `:free` | **`593`（`+530`）/ `125` 赞（`+56`）；`INTELLECT-4-BF16` `2 → 192`；付费 `$0.10`/`$0.40`、`:free` `$0`/`$0` 不变** | **`MIT`；`1M`；`:free` 与付费同 `created 12/19 10:07` 北京** |
| **半导体 IC 设计 agent** | `nex-agi/Nex-IC` | **`210`（`+117`）/ `10` 赞（`0`）；`$0.60`/`$2.40`、`262K` 不变；同族 `Nex-IC-Flash` `47 → 107` / `10`** | **`MIT`；约 `749B`；`Nex-IC-Flash` 为 `license: other`** |
| **NVIDIA 新 MoE 开源** | `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` | **`4,868`（`+3,476`）/ `554` 赞（`+276`）；`BF16 31.6B`** | **`openmdw-1.1` 须读原文；本抓次 `OpenRouter` `480` 条仍无 id** |
| **要便宜的开源 `:free` 国产档** | `z-ai/glm-5.3:free` | **仍在 `:free 14` 池内，`$0`/`$0`、`1M`；本期 `:free` 无进出** | **随时可摘；`:free` 与付费档 id 不同** |
| **监控平台侧价格 / 字段变动** | `OpenRouter` 全量 `pricing` | **`15` 行数字变动（`deepseek-v4.1-flash` 输入 `+160.0%`、`qwen3.5-35b-a3b` `−56.7%`）；另 `1` 行仅字段（`kimi-k2.5` 新增缓存 `$0.10`）＋ `19` 处字段变动** | **数字 / 字段分列；`web_search` 键不入 token 单价** |
| **一键跑 `Qwen4`（`4-bit`）** | `unsloth/Qwen4-35B-A3B-GGUF` | **`40,032,138`（`+2,392,809`）；`GGUF` 合计 `122,226,780`（`+9,678,855`）；`91.1×`** | **`limit=200` 是下界；`200` 条进 `24` / 出 `24`** |
| **搬官方权重、要可审计** | `Qwen/Qwen4-35B-A3B` | **`439,362`（`+15,379`）/ `10,981` 赞（`+210`）；`-FP8` `449,286`（`+7,566`）/ `1,135`（`+2`）** | **`downloads` 近 `30` 天口径；两仓点赞同涨** |
| **医疗影像/文本离线检索** | `google/embeddinggemma-biomed` | **第 `4` 天 `1,588`（`+455`）/ `229` 赞（`+40`）；`GGUF` 仓 `3,044`（`+400`）** | **`HAI-DEF Terms`（`license: other`）；分数官方自报** |
| **最强国产旗舰、但只能调 API** | **MiniMax `M4`** | **第 `17` 天官方仓仍无；第三方 `5` 仓 `5,162`（`+177`）/ `6` 赞（`0`）** | **第三方仓是社区蒸馏；无开源时间表** |
| **要一个 `$0` 的浏览器 agent 额度** | `Google Antigravity` 个人免费档 | **`/pricing` 第 `7` 期 `200`（`334,815`、`md5` 变）；免费档 `$0/month` ＋ `2` 个模型** | **配额仍无数字（第 `28` 期）；`ag_home` `200`（`229,505`）** |
| **要一个「替你在电脑上点」的免费时长** | `OpenAI Skydive` 假期促销 | **`ChatGPT Plus`（EEA / 英国 / 瑞士除外）或 `Business` 标准席每周 `60` 分钟 `Default` 速度免费，到 `2027-01-02 10:00 PT`（第 `2` 天条款未改）** | **自动灰度、无需报名；`macOS 26+` / Windows；到期剩余分钟不保留** |
| **写代码、要平台内免费模型** | `OpenCode` `-free` 池 | **`11` 个 `id` 与 `12` 行文案不变；页 `135,585`（`+4,804`）、`limited time` `16`** | **免费段 `limited time` 无结束日；新付费行不进池** |
| **国内免费额度、要一页看全** | `AIHOT` Token 羊毛 | **`55` 项（`−1`）/ `¥811`（`+2`）/ 页 `190,516`（`−443`）；`12/21` 核实 `43` 张、`40` 张由 `12/20` 转来** | **折算自报、不配平；卡册与项数同值（`55` 张）** |
| **视频/图像分发层促销** | `Runway` / `Runware` | **`Kling` 过期第 `20` 天仍挂（`Runway` `1,344,521`、`0`、`md5` 变；套餐改 `Kling 4.5` / `Seedance 2.6`）；`Runware` `880,835`（`+97`）、`endsAt` `7` 条** | **分发层页；过期横幅留在数组是常态；同字节看 `md5`** |
| **阿里 HappyWan 免费段** | `fal.ai/happy-wan` | **`2` 段第 `14` 次复核仍在；`250` 段领取 `12/21`（当天）；页 `530,680`（`+1`、`md5` 变、文本不变）** | **`5` 折不是免费；仅 `480p`；额度不结转** |
| **查一次性限时表 / 已过期清单** | 本期 `4.1`（`73` 行） | **`Qoder` 到期第 `8` 天（`.com` `299,595` / `.cn` `290,506`、`md5` 同值）；`微信小程序`/`七牛云` `12/31` 距今 `10` 天；`Skydive` `1/3` 距今 `13` 天** | **带小时短语保留上期小时位、只进天数；`Devin pricing 404` 第 `11` 期** |

---

"""

CH8 = """## 八、本期信源体系更新

**① 本期主抓（窗口 `12/20 12:55 → 12/21 18:10`）：** `openrouter.ai/api/v1/models` 全量 `480` ＋ 四切片；`hf-mirror.com` 的 `27` 单位详情（串行）＋ `Muse-Glimmer-1.5-30B`、`INTELLECT-4`、`Nex-IC`、`Nemotron-Labs-Cascade-3-30B-A3B`、`NemoChonk` 两仓、`embeddinggemma-biomed` 三仓、`DeepSeek-1214`、`hydra-1-flash` 单列仓 ＋ `?search=Qwen4-35B-A3B-GGUF&limit=200` ＋ `?author=` 列表；`aihot.news/free-tokens`（`190,516`）＋ 首页（`219,521`）；`freellm.net`（`153,306`）；`runway.com/pricing`（`1,344,521`）；`runware.ai/pricing`（`880,835`）；`fal.ai/happy-wan`（`530,680`）；`opencode.ai/docs/zen`（`135,585`）；`docs.qoder.com/zh/events/minimax-m4-discount` / `docs.qoder.cn/events/minimax-m4-discount`（`299,595` / `290,506`）；`antigravity.google/pricing`（`334,815`）＋ `antigravity.google/`（`229,505`）；`openai.com/index/introducing-gpt-6-3-astra/`（`577,798`）＋ `openai.com/pricing`（`858,845`）；`docs.devin.ai/desktop/models`（`742,821`）；`autoclaw.zhipuai.cn/blog/news`（`72,494`）；`www.minimaxi.com/pricing`（`286,301`）；`deepseek.com` 价目与新闻页（`29,608` / `113,924`）；`OpenAI` `Skydive` 产品页（`424,851`）＋ 帮助中心 `Using Skydive on Mac and Windows`（`128,828`）＋ `Skydive holiday promo`（`89,687`）；`qwen` / `kimi` / `moonshot` 博客与 `cursor` `/ `anthropic` / `copilot` / `volcengine` / `glm` / `doubao` / `sf` 等一手页；`aa_home`（`902,656`）、`cognition_blog`（`401,608`）、`runway_news`（`826,604`）、`windsurf_pricing`（`380,015`）恢复 `200`。

**② 端点清单：** 本期 **`231` 个去重端点**（`105` 期为 `218`，**新增 `13`、无删除**）：`or` `17` / `hf` `77` / 站点 `137`。新增 `13` ＝ `10` 个 `HF` 端点（`hf_muse_glimmer`、`hf_author_meta_models`、`hf_muse_gguf`、`hf_intellect4`、`hf_intellect4_bf16`、`hf_author_primeintellect`、`hf_nexic`、`hf_nexic_flash`、`hf_author_nex_agi`、`hf_cascade3`）＋ `3` 个 `OpenAI` `Skydive` 页（产品 / 帮助 / 促销）。

**③ 本期 `000` / 缺口（`17` 个 `0` 字节文件，逐个核）：** 站点 `12` ＝ `gblog_ai`、`grok_pricing`、`hn_front`、`lmarena`、`meta_ai_blog`、`meta_blog`、`mistral_news`（`×2`，含 `mistral_news2`）、`openai_chatgpt_pricing`、`papers_hf`、`perplexity_blog`、`xai_news`；`HF` `5` ＝ `hf_author_qwen`、`hf_minicpm5`、`hf_qwen4_35b`、`hf_qwen4_35bfp8`、`hf_qwen4_gguf200`（`HF` `77` 端点本机 `curl` 全 `000`，改由 WebFetch 补抓 `48` 详情 ＋ `6` 列表）。**截断**：`deepmind_blog` `29,569`。**恢复 `200`**：`aa_home`、`cognition_blog`、`runway_news`（`×3`）、`windsurf_pricing`（`×2`）；**新归零**：`gblog_ai`、`openai_chatgpt_pricing`（`301 → 0`）。**长期缺口**：`lmarena`（第 `37` 期）、`grok.com/pricing`（第 `25` 期）、`aa`（已恢复 `200`，第 `4` 期缺口复核）。

**④ `404` / `403` / `412` / `301`：** `404` ＝ `autoclaw_m11w5`–`m11w9`、`devin_pricing`、`devin_changelog`、`qoder_events`、`gh_touchanything`（`132` 字节）、`ithome_ai`、`leiphone`；`403` ＝ `geekpark`、`ms_ai_blog`、`producthunt_ai`；`412` ＝ `caict`（`2,535`）；`301` ＝ `openai_chatgpt_pricing`。

**⑤ 新信源抽样（用户 `T0–T4` 清单）：** 本期未扩大抽样，沿用 `098` 的 `27` 个抽样结论（`11` 个 `200`、`16` 个 `000`/`403`/`404`）；`aihot.news` 主站可读；本期新增 `OpenAI` 帮助中心两个 `Skydive` 页与产品页作为一手条款对照。

---

"""

CH9 = """## 九、来源与核查说明

**本期一手来源（按引用顺序）**：`openrouter.ai/api/v1/models`（全量 `480` 与 `max_price=0` / `:free` / `:batch` / `:tee` 四个子集，`id` 已落盘）；`hf-mirror.com/api/models/` 的 `27` 个跟踪单位与 `meta-models/Muse-Glimmer-1.5-30B`、`PrimeIntellect/INTELLECT-4`、`nex-agi/Nex-IC`、`nvidia/Nemotron-Labs-Cascade-3-30B-A3B`、`mistralai/NemoChonk-Nano-95B-A7B-Preview`、`…-Flash-422B-A24B-Preview`、`google/embeddinggemma-biomed`、`litert-community/embeddinggemma-biomed-740m-litert-lm`、`ggml-org/embeddinggemma-biomed-GGUF`、`deepseek-ai/DeepSeek-V4.1-Flash-1214`、`perplexity-ai/hydra-1-flash`、`thinkingmachines/Inkling-2-Small`、`thinkingmachines/Inkling-2-Small-MXFP8`，以及 `?author=` 列表与 `?search=Qwen4-35B-A3B-GGUF&limit=200`；`aihot.news/free-tokens`（`190,516`）；`freellm.net`（`153,306`）；`runway.com/pricing`（`1,344,521`）；`runware.ai/pricing`（`880,835`）；`fal.ai/happy-wan`（`530,680`）；`opencode.ai/docs/zen`（`135,585`）；`docs.qoder.com/zh/events/minimax-m4-discount` / `docs.qoder.cn/events/minimax-m4-discount`（`299,595` / `290,506`）；`antigravity.google/pricing`（`334,815`）＋ `antigravity.google/`（`229,505`）；`openai.com/index/introducing-gpt-6-3-astra/`（`577,798`）＋ `openai.com/pricing`（`858,845`）；`docs.devin.ai/desktop/models`（`742,821`）；`autoclaw.zhipuai.cn/blog/news`（`72,494`）；`www.minimaxi.com/pricing`（`286,301`）；`deepseek.com` 价目页与新闻页（`29,608` / `113,924`）；`OpenAI` `Skydive` 产品页（`424,851`）＋ 帮助中心 `Using Skydive on Mac and Windows`（`128,828`）＋ `Skydive holiday promo`（`89,687`）。

**二手/聚合来源（已标注）**：`AIHOT`（羊毛页、首页，只作线索与转引）；`freellm.net`（第三方名录）；外部检索的 `OpenAI` / `Google` 博客与第三方榜单：**未落盘、未直抓，只作外部检索口径，本期不据此改写一手数字**。

**核查纪律**：① 每个数字都来自当次抓取的原文，**不做跨期相加、不做跨名单相减**；② `HF` 读数来自镜像（`huggingface.co` 本机 `000`，本期另经 WebFetch 补取详情）；③ `downloads` 为近 `30` 天口径、**可负增长、可整批刷新、首日 `0` 不代表没人要**；④ 聚合器**只作方向证据，不作官方口径**；⑤ **页字节一律 `wc -c`、同抓次配对**；⑥ **「公告日」「仓的 `createdAt`」「上架日」三件事分开写**；⑦ **没取到的页写「未复核」，不写「没变化」**；⑧ **半截响应整次作废**；⑨ **`pricing` 字典变动先拆「数字变动 / 仅删字段」；非价格字段再单列**；⑩ **平台价与官方价分列**；⑪ **开源权重与免费 API 分四层核**；⑫ **同字节看 `md5`，同 `md5` 才写逐字节未变**；⑬ **`?author=` 列表与详情冲突以详情为准、并写明接口**。

**已知限制**：① `Skydive` 的 `17×` / `26×` / `OSWorld 2.1` 约 `2` 分钟 vs `11` 分钟均为 OpenAI 自报、未独立复现；② `openai.com` 的 `Skydive` 产品页未逐段核对全部限制条款，只引了帮助中心促销页与产品页首段；③ `Muse Glimmer 1.5` 同族 `8` 仓合计来自 `?author=meta-models` 列表逐仓相加、与主仓详情 `likes` 有差（列表 `1,159` vs 详情 `1,190`），汇总只用列表值；④ `Inkling-2-Small` / `Inkling-2-Small-MXFP8` 详情来自本期 WebFetch 补取，`?author=tmlab` 列表本期未重取（`105` 期列表 `229,980` / `758`）；⑤ `openmdw-1.1`、`Apache-2.0` 与 `Nex-IC-Flash` 的 `license: other` 原文未逐条读；⑥ `ag_home` 只核了 `Gemini Helium` / `New Gemini Helium` 词频；⑦ `AutoClaw` 只能核到「公开博客没有」；⑧ `MiniMax M4` 官方权重无时间表；⑨ `Antigravity` 配额仍无数字（第 `28` 期）；⑩ 带小时的倒计时**保留上期小时位、只进天数**，不足一天的部分未逐行重算；⑪ `amazon/ergo-1.0` 的 `web_search: '0.012'` 单位未标，只按原文记；⑫ `minimax_news` `86,175` 同字节但 `md5` 变，未逐段读。

---

"""

FOOT = """### ④ 本期第四章脚注

**① 三态分布（按 `CSV` 逐行实算；`CSV` 本期已重跑，`@@TOTAL@@` 条与表体一致）**：

- **【A】已过期但状态仍非收口态：`@@A@@` 条（`105` 期 `44`，`@@D_A@@`）** —— 桶内最老的仍是 `腾讯老混元` 停服（`09-30`，**已过 `82` 天**，`Q04` 连续第 `76` 期未决）；`豆包工作 30 天订阅`（`10-17`，已过 `65` 天）、`腾讯智能体平台元器`（`10-29`，已过 `53` 天）；最年轻的是 `杭州全城 Coding`（`12-09`，已过 `12` 天）。**无新增无移出。**
- **【B】14 天内到期：`@@B@@` 条（`105` 期 `9`，`@@D_B@@`）** —— 六条 `12/31`（`Gemini 3.8 Flash`、`Moonshot K2`、`腾讯云 TokenHub`、`微信小程序`、`Hy4 flash` 工作台限免、`七牛云 Conatus`）＋ `fal` 顺延（`12/21`，距今 `0` 天）＋ `Runway` 企业版（`1/1`，距今 `11` 天）＋ `OpenAI Skydive` 假期促销（`1/3`，距今 `13` 天）。**`12/31` 距今 `10` 天。**
- **【C】已结束：`@@C@@` 条（`105` 期 `9`，`@@D_C@@`）** —— `Qoder MiniMax M4`、`电信星辰 MaaS` 仍在；无进出。
- **【D】无截止日：`@@D@@` 条（`105` 期 `228`，`@@D_D@@`）** —— `4.2` 无新增行（`75 → 75`），`4.1` 无新行；无旧名归并。
- **【E】窗口外（>14 天）：`@@E@@` 条（`105` 期 `0`，`@@D_E@@`）** —— **空桶**。
  **对账：`A@@A@@ + B@@B@@ + C@@C@@ + D@@D@@ + E@@E@@ = @@TOTAL@@`。** ✅ **`CSV` 按 `106` 表体重建，`@@TOTAL@@` 条与表体一致**；**`@@TOTAL@@ = 4.1 的 73 + 4.2 的 75 + 总账并入的 @@LEDGERONLY@@`**；**`290 → 290` 无补入、无删行**。

**② 色标与状态双口径（按 `CSV` 实算，共 `@@TOTAL@@`）**：

- **色标（状态列行首）**：🟢`@@GREEN@@`（`105` 期 `215`，`@@GDIFF_P1@@`）/ 🟡`@@YELLOW@@` / ⚠`@@WARN@@` / 🟠`@@ORANGE@@` / ⚪`@@WHITE@@` / 🔴`@@RED@@` / 空`@@EMPTY@@` ＝ **`@@TOTAL@@`**
- **`classify()`（状态列语义）**：`live @@LIVE@@`（`105` 期 `214`，`@@LDIF_P1@@`）/ `pending @@PENDING@@` / `unclear @@UNCLEAR@@` / `switch @@SWITCH@@` / `over @@OVER@@` / `crit @@CRIT@@` ＝ **`@@TOTAL@@`**

**本期净变化：`live +0`、`🟢 +0`（`4.1` / `4.2` 均无补入、无移出）；其余状态与色标全部不动。`0` 归档 / `0` 改期 / `0` 补入 / `0` 移出。**

**⚠️ `🟢` 与 `live` 差 `@@GDIFF@@`，第 `20` 期仍在 —— 结构性差额，不是错误。** 差额出在 `OpenCode DeepSeek V4.1 Flash` 那一行（状态列同时含「口径」与「存疑」，`classify()` 先命中 `unclear`，色标却是 `🟢`）。**处置：差额每期实跑、不当常数、不追改历史。**

**③ 逐行 diff（按行名对齐）**：

- **`4.1` 共 `73` 行（`73 → 73`，不增不减）**：**实质改写 `@@S41_SUB@@` 行**；**仅换数字 `@@S41_NUM@@` 行**（天数 `±1`、期数推进等）；**一字未动 `@@S41_SAME@@` 行**；**补入 `0` 行**。**口径：带小时的短语保留上期小时位，只进天数**（第九章已知限制第 `10` 条）。
- **`4.2` 共 `75` 行（`75 → 75`，不增不减）**：**实质改写 `@@S42_SUB@@` 行**、**补入 `0` 行**；**仅换数字 `@@S42_NUM@@` 行**；**一字未动 `@@S42_SAME@@` 行**。
- **`0` 归档 / `0` 改期 / `0` 补入 / `0` 移出**：**`4.1`、`4.2` 均无增减 → 总账 `217` 条不变、`CSV` `290 → 290`**。`OpenRouter` 免费档行读数 `480/17/14/18`（`105` 期 `479/17/14/18`）。

**④ `107` 期强制动作（`12` 条）**

1. **`OpenRouter` `480` 第 `4` 期**：全量是否续涨、进 / 出各几条；五格（`17`/`14`/`18`/`91`/`17`）是否仍只有 `:tee` 动；零价 `18` 个 id 与 `:free 14` 个是否仍逐条不变；`:tee` 新行 `inkling-2-small:tee` 是否续涨 / 下架。
2. **同抓次 `15` 行调价第 `2` 期**：`deepseek-v4.1-flash` 输入 `$0.13` 是否站稳、`1214:batch` `$0.045` / `$0.191` / 缓存 `$0.002` 是否续；`qwen3.5-35b-a3b` 回吐后 `$0.065`/`$0.75` 是否再动；`gemma-3-27b-it` 输出 `$0.16` 与删缓存是否改回；`glm-5.1:tee` `$1.25`/`$4.00`；`kimi-k3.1-pro` 三项 `+11.0%`；`kimi-k2.5` 新增缓存 `$0.10` 与 `expiration_date 2027-01-26`。
3. **新开源四件第 `4` 天**：`Muse-Glimmer-1.5-30B` `14,907` / `1,190`、同族 `GGUF` `600,942` / `8` 仓合计 `702,182`；`INTELLECT-4` `593` / `125` 与 `INTELLECT-4-BF16` `192`；`Nex-IC` `210` / `10` 与 `Nex-IC-Flash` `107`；`Cascade 3` `4,868` / `554`；`NVIDIA` 是否进 `OpenRouter`。
4. **`HF` 回补第 `10` 期**：`27` 单位 `+129,825` 后是否续涨；`Hy4` 五仓是否连续第 `2` 期齐跌（`Hy4-flash` 三仓第 `4` 期）；`ERNIE-Base`、`LongCat` 是否续跌；`likes` `12` 涨 `15` 平 `0` 跌是否仍无下跌。
5. **`Qwen4` 的 `GGUF`**：`122,226,780` 是否破 `1.25` 亿；`unsloth 40,032,138` 是否破 `4,100` 万；倍数 `91.1×` 是否再走阔；`200` 条集合是否继续换血（`24` 进 `24` 出）。
6. **`AIHOT` `55` / `¥811` 第 `2` 期**：`55` 项 / `¥811` 是否回补；小浣熊免费版新卡是否仍在；核实日 `12/21` `43` 张是否续转 `12/22`；两张模思卡是否复活。
7. **`freellm.net` `526/305/31/447`**：页 `153,306` 是否续涨；四格是否仍平；正文模型表换人是否影响计数。
8. **`Runway` / `Runware` / `fal`**：`Kling` 过期第 `21` 天是否摘、`Kling 4.0` `5` 处是否清；`Runway` 是否仍 `1,344,521`（看 `md5`）；`Runware` `endsAt 7` 是否保持、`klingai-video-4-5-preview` 的 `launch week`（`endsAt 12/21 15:00Z`）是否过期仍在数组；`fal` `12/21` 之后 `250` 段是否改文案 / 摘、`2` 段第 `15` 次复核是否仍在。
9. **`Qoder` / `OpenCode`**：`Qoder` 到期第 `9` 天 `.com` `299,595` / `.cn` `290,506` 是否再变、`md5` 是否仍同值、是否摘页；`OpenCode` `11` 个 `-free` id 是否仍不变、`135,585` 是否再涨（新增 `H3` 系列付费行是否续增）。
10. **`Antigravity` / `ag_home` / `Astra` / `Devin`**：`/pricing` 第 `8` 期 `200`、`334,815` 是否再变、免费档是否仍 `2` 个、配额是否出现数字；`ag_home` 是否稳 `200`；`Astra` 第 `11` 天 `Free` 是否出现；`Devin` `742,821` 与 `pricing 404` 第 `12` 期。
11. **`OpenAI Skydive` / `MiniMax` / `AutoClaw`**：促销 `4.1` 行第 `3` 天；`openai.com/pricing` `Free 2` / `Skydive 2` 是否变；帮助中心 `Skydive holiday promo` 是否改期 / 改额度；`Skydive` 是否进 `Free` 档；`MiniMax M4` 第 `18` 天官方仓、第三方 `5` 仓 `5,162`；`AutoClaw` `M11W8` 第 `8` 天 / `M11W9` 第 `6` 天是否仍 `404`。
12. **长期缺口**：`lmarena`（第 `38` 期）/ `grok`（第 `26` 期）/ `aa`（已恢复 `200`，复核是否稳）/ `deepmind_blog` 截断（`29,569`）/ `gblog_ai`、`openai_chatgpt_pricing` 新归零复核；`000` 清单按 `0` 字节文件重数。

---

"""
