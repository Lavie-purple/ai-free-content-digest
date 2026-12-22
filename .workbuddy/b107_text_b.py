# -*- coding: utf-8 -*-
"""107 期正文文本（下）：五 / 六 / 七 / 八 / 九 / 脚注模板。"""

CH5 = """## 五、本期纠错清单（对 106 期）

1. **`106` 期第一章第 `1` 节写 `thinkingmachines/inkling-2-small` 主线「`supported_parameters` `21` 项」，实为 `20` 项（计数错）。** 落盘 `or_all.json` 用 `len(supported_parameters)` 实算：主线 `20` 项（`frequency_penalty` / `include_reasoning` / `logit_bias` / `logprobs` / `max_tokens` / `min_p` / `presence_penalty` / `reasoning` / `reasoning_effort` / `repetition_penalty` / `response_format` / `seed` / `stop` / `structured_outputs` / `temperature` / `tool_choice` / `tools` / `top_k` / `top_logprobs` / `top_p`），`:tee` 行 `10` 项（`include_reasoning` / `logprobs` / `max_tokens` / `reasoning` / `reasoning_effort` / `response_format` / `structured_outputs` / `tool_choice` / `tools` / `top_logprobs`）；`107` 期同两行仍为 `20` / `10`，而 `temperature` / `top_p` / `seed` 不在 `:tee` 行内这句成立。**处置：`107` 期起参数数量一律从落盘 JSON `len()` 实算、不手数；本文即第五章第 `1` 条。**
2. **`106` 期第二章第 `3` 节与 `4.1` 的 `Runway` 行写「`promoBanners` 数组仍 `3` 条」，`3` 是数组元素数、不是字段计数，原文未写口径。** 原始 HTML 里 `promoBanners` 字段只出现 `1` 处，其数组内 `3` 个 `key`：`sanity:b0c6d551-b9f2-4ea5-944a-ab723ad232b6`（企业版 `up to 2 months … Sign by 12/31`、`expiresAt 2027-01-01T05:00:00.000Z`）、`sanity:promo-banner-how-i-ai`（`25% off` 首单券、无 `expiresAt`）、`sanity:promo-banner-kling-4-discount`（`Kling 4.0` `25% off`、`expiresAt 2026-12-01T05:00:00.000Z`）；`106` / `107` 两期逐字同构、`1` 处字段 / `3` 个 `key` / `2` 条 `expiresAt`。**处置：`107` 期起写「字段 `1` 处、数组 `3` 个 `key`」并列出 `key` 名，不再只写「数组 `3` 条」（第二章第 `3` 节、`4.1` `Kling 4.0` 行、避坑 `461`）。**
3. **`106` 期第二章第 `1` 节把「`12/21` 核实 `43` 张」直接对应到页内 `12月21日` 标签，没写清它与字符串计数（`47` 次）不是一回事。** `106` 页 `12月21日` 出现 `47` 次、核实日只 `43` 张（差 `4`，多出的 `4` 次是 `Offer` 的到期 / 有效期字段，如 `validThrough`）；`107` 页 `12月22日` `46` 次、核实日 `42` 张，差仍是 `4`。**处置：核实日张数只按卡片解析（`li.ft-row` 的核实日字段）取，不用页内日期字符串计数；`107` 期第二章第 `1` 节明写「核实日 `42` 张 ≠ 页内 `12月22日` `46` 次」。**
4. **`106` 期第五章第 `4` 条把 `Antigravity` `/pricing` 的 `+125,621` 定性为「一次性抓取差异」，依据只有 `106` 期同字节（`0`），没给文本 diff。** `107` 期同页 `334,815 → 345,119`（`+10,304`、`md5` 变），可见文本 diff 有明确对应改动（新增 `Antigravity Mobile`、`Google Play` / `Download app`，横幅由 `Gemini Helium in Google Antigravity` 改成 `Google Antigravity is now available on Android and iOS`）—— **同页字节可归零（`106` 期 `0`）也可跳变（`107` 期 `+10,304`），「一次性」只描述当次、不能当规律**。**处置：`107` 期该页只写「字节 + 文本 diff + 词频」三件，不再给字节变化定性（第三章第 `5` 节、`4.1` A60 行）。**

---

"""

CH6 = """## 六、避坑提示（本期补入 4 条：459–462）

- **`459` `pricing` 变动的「行数」会被 `~` 别名放大：`11` 行里 `3` 行是别名，独立 `id` 只有 `8` 条。** 本期同抓次：`deepseek/deepseek-v4.1-flash-1214` 与 `~deepseek/deepseek-flash-latest` 同动（输出 `$0.60 → $0.46`、缓存 `$0.0165 → $0.009`）、`deepseek/deepseek-v4-pro-0813` 与 `~deepseek/deepseek-pro-latest` 同动（三项各 `+100.0%`）、`z-ai/glm-5.3-flash` 与 `~z-ai/glm-flash-latest` 同动（输入 `+161.9%` / 输出 `+226.1%`）。**「`11` 行」是接口行数，「`8` 条」是独立模型；两个数都要给、不混用；`~` 别名与主行同价不是两次调价。**
- **`460` `HF` 的 `GGUF` 合计首次下降（`−72,757`）不等于「热度转冷」：`200` 条集合在换血，单仓持平也会让合计变。** 本期 `122,226,780 → 122,154,023`，进 `21` / 出 `21` / 留 `179`：共同仓 `+18,884`、新进 `+323,876`、出榜 `−415,517`（三项相加 `= −72,757`）；`unsloth` 单仓 `40,032,138`（`0`，首次持平）、官方主仓 `455,790`（`+16,428`）→ 倍数 `91.1× → 87.8×` 是**分母涨**、不是分子跌。**合计下降必须先做三分量对账再写；`limit=200` 打满时合计是下界、不是全量。**
- **`461` 原始 HTML 的词频会被 `desktop` / `mobile` 双份放大：横幅元素数 ≈ 原始计数 ÷ 2。** `Runway` 促销数组每条横幅在原始 HTML 里 `desktop` / `mobile` 各一份 —— `up to 2 months` 原始 HTML `4` 处 / 可见文本 `2` 处，`Sign by 12/31` 原始 `4` / 可见 `2`（**元素数 = 原始计数 ÷ 2**）；同期 `Runway` 字节 `+7,646` 而可见文本 diff 为空、`Kling 4.0` `5` 处仍在。**写「N 条横幅」前先说计数层（原始 HTML / 可见文本 / JSON 数组）；「字节变了」不写成「活动改了」。**
- **`462` 「`Free` 计划默认模型」「`select customers`」「今日上线」都不是免费 API 额度：三层要拆开读。** `Anthropic` `Sonnet 5.6` 是 `claude.ai` `Free` 计划默认模型（应用层）—— 同抓次 `OpenRouter` 里 `anthropic/claude-sonnet-5.6` 是 `$2` / `$10` 付费价点，零价 `18` 个与 `:free 14` 个逐条不变；`OpenAI` `GPT-6.2 Cyber` 只给 `select customers, including through Amazon Bedrock`，`openai.com/pricing` 仍 `Free 2` / `Skydive 2`；`Kimi K3.2 Flash` 在 `Kimi Work` / `Kimi Code` / `Kimi.com` / `Kimi` 应用上线，官方逐字 `We'll roll out API access and the open model weights in the coming weeks.`（API 未开、权重未开）。**应用侧默认模型 / 定向客户 / API 与权重三层，任意一层免费不等于另一层免费。**

---

"""

CH7 = """## 七、按任务选型速查（延续 106 期 · 本期改 `19` 行）

| 你想要 | 选这个 | 本期变化 | 边界 |
| --- | --- | --- | --- |
| **零成本调 API、要免费池** | `OpenRouter` `:free` 池 | **`14` 条不变（与 `106` 同）；全量 `480 → 488`（进 `8` / 出 `0`，全部付费价点；`:tee 17 → 21`）；`17/14/18/91/21`** | **`max_price=0 17` 含 `lyria` 按次三条；`prompt=0 18` 还含 `openrouter/free`；五格不是同一集合** |
| **便宜调 DeepSeek 新 Flash** | `openrouter.ai` 的 `1214` / `1214:batch` | **`1214` 输出 `$0.60 → $0.46`（`−23.3%`）、缓存 `$0.0165 → $0.009`、输入 `$0.034` 未动；`1214:batch` 输出 `$0.191 → $0.182`；`0813` 三项 `+100.0%`** | **同抓次 `11` 行数字变动（`3` 行是 `~` 别名、独立 `8` 条）、`0` 行仅字段；平台价单期快照** |
| **按官方价核 DeepSeek** | `docs.deepseek.com` 价目页 | **`29,608` 字节、`md5` 同值（两期逐字节同值）** | **闲时 `$0.15`/`$0.6`、峰时 `$0.3`/`$1.2`、缓存 `$0.003`/`$0.006` 均未动** |
| **30B 开源多模态、单卡本地跑** | `meta-models/Muse-Glimmer-1.5-30B` | **`24,309`（`+9,402`）/ `1,370` 赞（`+180`）；同族 `GGUF` `934,142` / `344`、`8` 仓合计 `1,084,461`** | **`Apache-2.0`；`OpenRouter` `$0.30`/`$1.20`；`downloads` 近 `30` 天滚动** |
| **新开源、要 `:free` 同日可调** | `prime-intellect/intellect-4` / `:free` | **`1,099`（`+506`）/ `171` 赞（`+46`）；`INTELLECT-4-BF16` `192`（`0`）/ `4`（`+3`）；付费 `$0.10`/`$0.40`、`:free` `$0`/`$0` 不变** | **`MIT`；`1M`；`:free` 与付费同 `created 12/19 10:07` 北京** |
| **半导体 IC 设计 agent** | `nex-agi/Nex-IC` | **`210`（`0`）/ `10` 赞（`0`）；`$0.60`/`$2.40`、`262K` 不变；同族 `Nex-IC-Flash` `107`（`0`）/ `10`** | **`MIT`；约 `749B`；`Nex-IC-Flash` 为 `license: other`** |
| **NVIDIA 新 MoE 开源** | `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` | **`7,907`（`+3,039`）/ `765` 赞（`+211`）；`BF16 31.6B`** | **`openmdw-1.1` 须读原文；本抓次 `OpenRouter` `488` 条仍无 id** |
| **要便宜的开源 `:free` 国产档** | `z-ai/glm-5.3:free` | **仍在 `:free 14` 池内，`$0`/`$0`、`1M`；本期 `:free` 无进出** | **随时可摘；`:free` 与付费档 id 不同** |
| **监控平台侧价格 / 字段变动** | `OpenRouter` 全量 `pricing` | **`11` 行数字变动（`1214` 输出 `−23.3%`、`glm-5.3-flash` 输入 `+161.9%` / 输出 `+226.1%`、`gpt-oss-120b` 输入 `+143.2%`）；`0` 行仅字段；另 `3` 处非价格字段** | **数字 / 字段分列；`11` 行里 `3` 行是别名（避坑 `459`）；`is_moderated` `141 → 144`、`expiration_date` 仍 `24` 条** |
| **一键跑 `Qwen4`（`4-bit`）** | `unsloth/Qwen4-35B-A3B-GGUF` | **`40,032,138`（`0`）；`GGUF` 合计 `122,154,023`（`−72,757`、进 `21` / 出 `21`）；`87.8×`** | **`limit=200` 是下界；下降来自出榜 `−415,517`（避坑 `460`）** |
| **搬官方权重、要可审计** | `Qwen/Qwen4-35B-A3B` | **`455,790`（`+16,428`）/ `11,152` 赞（`+171`）；`-FP8` `456,751`（`+7,465`）/ `1,145`（`+10`）** | **`downloads` 近 `30` 天口径；两仓点赞同涨** |
| **医疗影像/文本离线检索** | `google/embeddinggemma-biomed` | **第 `5` 天 `1,588`（`0`）/ `284` 赞（`+55`）；`GGUF` 仓 `3,044`（`0`）；三仓下载首次全平** | **`HAI-DEF Terms`（`license: other`）；分数官方自报** |
| **最强国产旗舰、但只能调 API** | **MiniMax `M4`** | **第 `18` 天官方仓仍无；第三方 `5` 仓 `5,388`（`+226`）/ `6` 赞（`0`）** | **第三方仓是社区蒸馏；无开源时间表** |
| **要一个 `$0` 的浏览器 agent 额度** | `Google Antigravity` 个人免费档 | **`/pricing` 第 `8` 期 `200`（`345,119`、`+10,304`、`md5` 变）；免费档 `$0/month` ＋ `2` 个模型；新增 `Antigravity Mobile`** | **配额仍无数字（第 `29` 期）；`ag_home` 本期 `000`（`0` 字节）** |
| **要一个「替你在电脑上点」的免费时长** | `OpenAI Skydive` 假期促销 | **`ChatGPT Plus`（EEA / 英国 / 瑞士除外）或 `Business` 标准席每周 `60` 分钟 `Default` 速度免费，到 `2027-01-02 10:00 PT`（第 `3` 天条款未改）** | **自动灰度、无需报名；`macOS 26+` / Windows；到期剩余分钟不保留** |
| **写代码、要平台内免费模型** | `OpenCode` `-free` 池 | **`11` 个 `id` 与 `12` 行文案不变；页 `136,109`（`+524`）、`limited time` `16`** | **免费段 `limited time` 无结束日；新增两条 `Claude 5.6` 付费行不进池** |
| **国内免费额度、要一页看全** | `AIHOT` Token 羊毛 | **`55` 项（`0`）/ `¥811`（`0`）/ 页 `190,528`（`+12`）；`12/22` 核实 `42` 张、`10` 张未动** | **折算自报、不配平；卡册与项数同值（`55` 张）** |
| **视频/图像分发层促销** | `Runway` / `Runware` | **`Kling` 过期第 `21` 天仍挂（`Runway` `1,352,167`、`+7,646`、文本 diff 为空）；`Runware` `882,151`（`+1,316`）、`endsAt` `7` 条、`Showing 1 to 50 of 456 → 459`** | **分发层页；过期横幅留在数组是常态；`promoBanners` 字段 `1` 处 / 数组 `3` 个 `key`** |
| **阿里 HappyWan 免费段** | `fal.ai/happy-wan` | **`2` 段第 `15` 次复核仍在；`250` 段领取日 `12/21` 已过第 `1` 天（文案未撤）；页 `531,871`（`+1,191`、`HappyWan` 改写、新增 `Muse Video 2`）** | **`5` 折不是免费；仅 `480p`；额度不结转** |
| **查一次性限时表 / 已过期清单** | 本期 `4.1`（`74` 行） | **`Qoder` 到期第 `9` 天（`.com` `299,595` / `.cn` `290,506`、`md5` 同值）；`微信小程序`/`七牛云` `12/31` 距今 `9` 天；`Skydive` `1/3` 距今 `12` 天** | **带小时短语保留上期小时位、只进天数；`Devin pricing 404` 第 `12` 期；`fal` 领取日 `12/21` 已过仍在 `4.1`** |

---

"""

CH8 = """## 八、本期信源体系更新

**① 本期主抓（窗口 `12/21 18:10 → 12/22 16:05`）：** `openrouter.ai/api/v1/models` 全量 `488` ＋ 四切片；`hf-mirror.com` 的 `27` 单位详情（串行）＋ `Muse-Glimmer-1.5-30B`、`INTELLECT-4`、`Nex-IC`、`Cascade 3`、`NemoChonk` 两仓、`embeddinggemma-biomed` 三仓、`DeepSeek-1214`、`hydra-1-flash` 单列仓 ＋ `?search=Qwen4-35B-A3B-GGUF&limit=200` ＋ `?author=` 列表；`aihot.news/free-tokens`（`190,528`）＋ 首页（`239,183`）；`freellm.net`（`153,095`）；`runway.com/pricing`（`1,352,167`）；`runware.ai/pricing`（`882,151`）；`fal.ai/happy-wan`（`531,871`）；`opencode.ai/docs/zen`（`136,109`）；`docs.qoder.com/zh/events/minimax-m4-discount` / `docs.qoder.cn/events/minimax-m4-discount`（`299,595` / `290,506`）；`antigravity.google/pricing`（`345,119`）＋ `antigravity.google/`（`000`）；`openai.com/index/introducing-gpt-6-3-astra/`（`581,496`）＋ `openai.com/pricing`（`862,216`）；`docs.devin.ai/desktop/models`（`692,218`）；`autoclaw.zhipuai.cn/blog/news`（`72,494`）；`www.minimaxi.com/pricing`（`286,303`）；`deepseek.com` 价目与新闻页（`29,608` / `113,924`）；`OpenAI` `Skydive` 产品页（`428,260`）＋ 帮助中心 `Using Skydive on Mac and Windows`（`128,829`）＋ `Skydive holiday promo`（`89,685`）；`anthropic.com/news/claude-opus-5-6`（`552,046`）＋ `anthropic.com/pricing`（`1,490,893`）；`openai.com/index/introducing-gpt-6-2-cyber/`（`550,093`）；`kimi.com/en/blog/kimi-k3-2-flash`（`214,091`）＋ 博客列表（`297,752`）＋ 首页（`79,477`）；`qwen` / `anthropic` / `cursor` / `copilot` / `volcengine` / `glm` / `doubao` / `sf` 等一手页；`hf_papers.html` 补抓 `307,917`。

**② 端点清单：** 本期 **`231` 个去重端点**（与 `106` **相同，无增删**）：`or` `17` / `hf` `77` / 站点 `137`。

**③ 本期 `000` / 缺口（`22` 个 `0` 字节文件，全在站点侧；`HF` `0` 个）：** 站点 `22` ＝ `aa_home`、`ag_home`、`cognition_blog`、`deepmind_blog`、`devin_pricing`、`gblog_ai`、`grok_pricing`、`hn_front`、`lmarena`、`meta_ai_blog`、`meta_blog`、`mistral_news`（`×2`，含 `mistral_news2`）、`openai_chatgpt_pricing`、`papers_hf`、`perplexity_blog`、`runway_news`（`×3`）、`windsurf_pricing`（`×2`）、`xai_news`。**新归零 `10` 个**：`aa_home`（`902,656 → 0`）、`ag_home`（`229,505 → 0`）、`cognition_blog`（`401,608 → 0`）、`devin_pricing`（`502,490 → 0`）、`runway_news`（`×3`，`826,604 → 0`）、`windsurf_pricing`（`×2`，`380,015 → 0`）；`deepmind_blog` 由截断 `29,569 → 0`。`gblog_ai`、`openai_chatgpt_pricing` 仍 `0`。**`HF` `77` 个端点初抓 `20` 个 `429`（`quota of 10000 api requests per 5 minutes`），串行重试后全部 `200`，`HF` 零字节归 `0`**（`106` 期 `5` 个）。**长期缺口**：`lmarena`（第 `38` 期）、`grok.com/pricing`（第 `26` 期）、`aa`（恢复后再归零，第 `5` 期缺口复核）。

**④ `404` / `403` / `412` / `301`：** `404` ＝ `autoclaw_m11w5`–`m11w9`、`devin_changelog`（`580,234` 字节）、`gh_touchanything`（`132` 字节）、`ithome_ai`、`leiphone`、`qoder_events`；`403` ＝ `geekpark`、`ms_ai_blog`、`producthunt_ai`；`412` ＝ `caict`（`2,454`）；`301` ＝ `openai_chatgpt_pricing`。

**⑤ 新信源抽样（用户 `T0–T4` 清单）：** 本期未扩大抽样，沿用 `098` 的 `27` 个抽样结论（`11` 个 `200`、`16` 个 `000`/`403`/`404`）；`aihot.news` 主站可读；本期新用三家官方文章页作一手正文：`anthropic.com/news/claude-opus-5-6`（`552,046`）、`openai.com/index/introducing-gpt-6-2-cyber/`（`550,093`）、`kimi.com/en/blog/kimi-k3-2-flash`（`214,091`）。

---

"""

CH9 = """## 九、来源与核查说明

**本期一手来源（按引用顺序）**：`openrouter.ai/api/v1/models`（全量 `488` 与 `max_price=0` / `:free` / `:batch` / `:tee` 四个子集，`id` 已落盘）；`hf-mirror.com/api/models/` 的 `27` 个跟踪单位与 `meta-models/Muse-Glimmer-1.5-30B`、`PrimeIntellect/INTELLECT-4`、`nex-agi/Nex-IC`、`nvidia/Nemotron-Labs-Cascade-3-30B-A3B`、`mistralai/NemoChonk-Nano-95B-A7B-Preview`、`…-Flash-422B-A24B-Preview`、`google/embeddinggemma-biomed`、`litert-community/embeddinggemma-biomed-740m-litert-lm`、`ggml-org/embeddinggemma-biomed-GGUF`、`deepseek-ai/DeepSeek-V4.1-Flash-1214`、`perplexity-ai/hydra-1-flash`、`thinkingmachines/Inkling-2-Small`、`thinkingmachines/Inkling-2-Small-MXFP8`、`PHANES-AI/TouchAnything-v2`、`PHANES-AI/TouchWAM-Pretrain`，以及 `?author=` 列表与 `?search=Qwen4-35B-A3B-GGUF&limit=200`；`aihot.news/free-tokens`（`190,528`）；`freellm.net`（`153,095`）；`runway.com/pricing`（`1,352,167`）；`runware.ai/pricing`（`882,151`）；`fal.ai/happy-wan`（`531,871`）；`opencode.ai/docs/zen`（`136,109`）；`docs.qoder.com/zh/events/minimax-m4-discount` / `docs.qoder.cn/events/minimax-m4-discount`（`299,595` / `290,506`）；`antigravity.google/pricing`（`345,119`）；`openai.com/index/introducing-gpt-6-3-astra/`（`581,496`）＋ `openai.com/pricing`（`862,216`）；`docs.devin.ai/desktop/models`（`692,218`）；`autoclaw.zhipuai.cn/blog/news`（`72,494`）；`www.minimaxi.com/pricing`（`286,303`）；`deepseek.com` 价目页与新闻页（`29,608` / `113,924`）；`OpenAI` `Skydive` 产品页（`428,260`）＋ 帮助中心 `Using Skydive on Mac and Windows`（`128,829`）＋ `Skydive holiday promo`（`89,685`）；`anthropic.com/news/claude-opus-5-6`（`552,046`）＋ `anthropic.com/pricing`（`1,490,893`）；`openai.com/index/introducing-gpt-6-2-cyber/`（`550,093`）＋ `openai.com/news`（`358,820`）；`kimi.com/en/blog/kimi-k3-2-flash`（`214,091`）＋ 博客列表（`297,752`）＋ 首页（`79,477`）。

**二手/聚合来源（已标注）**：`AIHOT`（羊毛页、首页，只作线索与转引）；`freellm.net`（第三方名录）；`IT之家` / `量子位` / `InfomQn` / `TechCrunch` / `The Verge` 等媒体索引（只作线索）；外部检索到的第三方讨论**未落盘、未直抓，本期不据此改写一手数字**。

**核查纪律**：① 每个数字都来自当次抓取的原文，**不做跨期相加、不做跨名单相减**；② `HF` 读数来自镜像（`huggingface.co` 本机 `000`，`HF` `77` 端点初抓 `20` 个 `429` 后串行重试全 `200`）；③ `downloads` 为近 `30` 天口径、**可负增长、可整批刷新、首日 `0` 不代表没人要**；④ 聚合器**只作方向证据，不作官方口径**；⑤ **页字节一律 `wc -c`、同抓次配对**；⑥ **「公告日」「仓的 `createdAt`」「上架日」三件事分开写**；⑦ **没取到的页写「未复核」，不写「没变化」**；⑧ **半截响应整次作废**；⑨ **`pricing` 字典变动先拆「数字变动 / 仅删字段」；非价格字段再单列；`~` 别名与主行分列计数**（避坑 `459`）；⑩ **平台价与官方价分列**；⑪ **开源权重与免费 API 分四层核；应用侧 `Free` 计划 / 定向客户 / API 与权重再分三层**（避坑 `462`）；⑫ **同字节看 `md5`，同 `md5` 才写逐字节未变**；⑬ **`?author=` 列表与详情冲突以详情为准、并写明接口**。

**已知限制**：① `Anthropic` 假期条款只读发布页原文与定价页（`1,490,893`），未逐条读 `Terms` / 地区适用细则；② `Opus 5.6` / `Sonnet 5.6` 的价格与「`thinking is always on`」为官方页自报，`Fast mode` 只在 `Google Cloud` 的 `2.5×` 未复现；③ `GPT-6.2 Cyber` 的 `ExploitBench Plus 82.7%` / `ExploitGym >75%` 为 `OpenAI` 自报，未独立复现，且该模型仅面向 `select customers`，未在 `OpenRouter` 之外核到官方 API 价；④ `Kimi K3.2 Flash` 博客只读首页与首段，`API access` 与权重时间表官方逐字 `in the coming weeks`、无确切日期；⑤ `OpenAI` 12/21 新列表三条（`Voyager` / `GPT-Ada` / `System Card Addendum`）只读了新闻列表卡，未读正文；⑥ `Qwen4` `GGUF` 合计为 `limit=200` 打满的下界，集合进 `21` / 出 `21`；⑦ `Muse Glimmer` 同族 `8` 仓合计取 `?author=meta-models` 列表逐仓相加（`1,084,461`）、与详情 `likes` 有差（列表 `1,353` vs 详情 `1,370`）；⑧ `TouchWAM-Pretrain` 文件数本期按详情读 `15` 个（`106` 期记 `13` 个，`lastModified 12/21 15:02Z` 落在本期窗口内，未回溯差异）；⑨ `ag_home` 本期 `000`（`0` 字节），首页无法作旁证、不写「已复核」；⑩ 带小时的倒计时**保留上期小时位、只进天数**，不足一天的部分未逐行重算；⑪ `skydive` 帮助页与促销页 `Updated` 相对时间为渲染值、未作条款证据；⑫ `Anthropic` `Fast mode` 的 `$8` / `$40` 仅见官方发布页文字、未在定价页核到对应价目。

---

"""

FOOT = """### ④ 本期第四章脚注

**① 三态分布（按 `CSV` 逐行实算；`CSV` 本期已重跑，`@@TOTAL@@` 条与表体一致）**：

- **【A】已过期但状态仍非收口态：`@@A@@` 条（`106` 期 `44`，`@@D_A@@`）** —— 桶内最老的仍是 `腾讯老混元` 停服（`09-30`，**已过 `83` 天**，`Q04` 连续第 `77` 期未决）；`豆包工作 30 天订阅`（`10-17`，已过 `66` 天）、`腾讯智能体平台元器`（`10-29`，已过 `54` 天）；**新增 `1` 条：`fal HappyWan` 领取日 `12/21` 已过、行仍 `🟢` 生效中（页未撤、文案未改），由 B 桶跨入**；最年轻的仍是 `杭州全城 Coding`（`12-09`，已过 `13` 天）。
- **【B】14 天内到期：`@@B@@` 条（`106` 期 `9`，`@@D_B@@`）** —— 六条 `12/31`（`Gemini 3.8 Flash`、`Moonshot K2`、`腾讯云 TokenHub`、`微信小程序`、`Hy4 flash` 工作台限免、`七牛云 Conatus`）＋ `Runway` 企业版（`1/1`，距今 `10` 天）＋ `OpenAI Skydive` 假期促销（`1/3`，距今 `12` 天）＋ **新补入 `Anthropic` 假期用量翻倍（`1/4 08:00` 北京，距今 `13` 天）**；`fal` 跨入 A 桶后 B 桶净持平。**`12/31` 距今 `9` 天。**
- **【C】已结束：`@@C@@` 条（`106` 期 `9`，`@@D_C@@`）** —— `Qoder MiniMax M4`、`电信星辰 MaaS` 仍在；无进出。
- **【D】无截止日：`@@D@@` 条（`106` 期 `228`，`@@D_D@@`）** —— `4.2` 补入 `2` 行（`75 → 77`：`Anthropic Claude Opus 5.6 / Sonnet 5.6`、`Kimi K3.2 Flash`）；无旧名归并。
- **【E】窗口外（>14 天）：`@@E@@` 条（`106` 期 `0`，`@@D_E@@`）** —— **空桶**。
  **对账：`A@@A@@ + B@@B@@ + C@@C@@ + D@@D@@ + E@@E@@ = @@TOTAL@@`。** ✅ **`CSV` 按 `107` 表体重建，`@@TOTAL@@` 条与表体一致**；**`@@TOTAL@@ = 4.1 的 74 + 4.2 的 77 + 总账并入的 @@LEDGERONLY@@`**；**`290 → 293`（`4.1` 补入 `1`、`4.2` 补入 `2`，无删行）**。

**② 色标与状态双口径（按 `CSV` 实算，共 `@@TOTAL@@`）**：

- **色标（状态列行首）**：🟢`@@GREEN@@`（`106` 期 `215`，`@@GDIFF_P1@@`）/ 🟡`@@YELLOW@@` / ⚠`@@WARN@@` / 🟠`@@ORANGE@@` / ⚪`@@WHITE@@` / 🔴`@@RED@@` / 空`@@EMPTY@@` ＝ **`@@TOTAL@@`**
- **`classify()`（状态列语义）**：`live @@LIVE@@`（`106` 期 `214`，`@@LDIF_P1@@`）/ `pending @@PENDING@@` / `unclear @@UNCLEAR@@` / `switch @@SWITCH@@` / `over @@OVER@@` / `crit @@CRIT@@` ＝ **`@@TOTAL@@`**

**本期净变化：`live +3`、`🟢 +3`（`4.1` 补入 `1` 行、`4.2` 补入 `2` 行，均为新增 `🟢` 生效中）；其余状态与色标全部不动。`0` 归档 / `0` 改期 / `3` 补入 / `0` 移出。**

**⚠️ `🟢` 与 `live` 差 `@@GDIFF@@`，第 `21` 期仍在 —— 结构性差额，不是错误。** 差额出在 `OpenCode DeepSeek V4.1 Flash` 那一行（状态列同时含「口径」与「存疑」，`classify()` 先命中 `unclear`，色标却是 `🟢`）。**处置：差额每期实跑、不当常数、不追改历史。**

**③ 逐行 diff（按行名对齐）**：

- **`4.1` 共 `74` 行（`73 → 74`，补入 `1` 行）**：**实质改写 `@@S41_SUB@@` 行**；**仅换数字 `@@S41_NUM@@` 行**（天数 `±1`、期数推进等）；**一字未动 `@@S41_SAME@@` 行**；**补入 `1` 行**（`Anthropic` 假期用量翻倍，表末）。**口径：带小时的短语保留上期小时位，只进天数**（第九章已知限制第 `10` 条）。
- **`4.2` 共 `77` 行（`75 → 77`，补入 `2` 行）**：**实质改写 `@@S42_SUB@@` 行**、**补入 `2` 行**（`Anthropic Claude Opus 5.6 / Sonnet 5.6`、`Kimi K3.2 Flash`，表末）；**仅换数字 `@@S42_NUM@@` 行**；**一字未动 `@@S42_SAME@@` 行**。
- **`0` 归档 / `0` 改期 / `3` 补入 / `0` 移出**：**`4.1` `73 → 74`、`4.2` `75 → 77` → 总账 `217 → 219`、`CSV` `290 → 293`**。`OpenRouter` 免费档行读数 `488/17/14/18`（`106` 期 `480/17/14/18`）。

**④ `108` 期强制动作（`12` 条）**

1. **`OpenRouter` `488` 第 `2` 期**：全量是否续涨、进 / 出各几条；五格（`17`/`14`/`18`/`91`/`21`）是否仍只有 `:tee` 动；零价 `18` 个 id 与 `:free 14` 个是否仍逐条不变；新进 `8` 条（`claude-opus-5.6`、`claude-sonnet-5.6`、`gpt-6.2-cyber`、`subq-savant-1.5` 与 `4` 条 `:tee`）是否调价 / 下架。
2. **同抓次 `11` 行调价第 `2` 期**：`1214` 输出 `$0.46` 是否站稳、缓存 `$0.009`；`1214:batch` `$0.182`；`0813` 三项 `+100.0%` 是否回吐；`glm-5.3-flash` 输入 `$0.11` / 输出 `$0.60`；`gpt-oss-120b` `$0.09` / `$0.36`（缓存读字段是否补回）；`gemma-3-4b-it` `$0.04` / `$0.05` 与新增缓存 `$0.02`；`dolphin-mistral-24b-venice-edition` `$0.10` / `$0.45`；`3` 处非价格字段（`gemma-3-4b-it` `117,964`、`minimax-m4` `1,048,576` / `943,718`）。
3. **新开源四件第 `5` 天**：`Muse-Glimmer-1.5-30B` `24,309` / `1,370`、同族 `8` 仓 `1,084,461`；`INTELLECT-4` `1,099` / `171` 与 `INTELLECT-4-BF16` `192` / `4`；`Nex-IC` `210` / `10` 与 `Nex-IC-Flash` `107` / `10`；`Cascade 3` `7,907` / `765`；`NVIDIA` 是否进 `OpenRouter`。
4. **`HF` 回补第 `11` 期**：`27` 单位 `+70,479` 后是否续涨、`15` 仓持平是否延续；`Hy4` 五仓（`−478` / `+93` / 三平）方向；`Inkling-2-Mini` `−3,353` 是否续跌；`likes` `12` 涨 `14` 平 `1` 跌（`Hy4` `−1`）是否仍只一跌。
5. **`Qwen4` 的 `GGUF`**：`122,154,023` 是否续跌或回补；`unsloth` `40,032,138` 是否仍持平；倍数 `87.8×` 是否再收窄；`200` 条集合是否继续换血（`21` 进 `21` 出）；出榜分量是否仍大于新进。
6. **`AIHOT` `55` / `¥811` 第 `2` 期**：集合是否仍零进出；核实日是否再整批转 `12/23`；`12/31` 六张到期卡是否开始撤；两张模思卡是否复活；折算 `¥811` 是否变。
7. **`freellm.net` `524/303/31/445`**：三格同降后是否继续降；页 `153,095` 是否续变；`Providers 31` 是否破。
8. **`Runway` / `Runware` / `fal`**：`Kling` 过期第 `22` 天是否摘、`Kling 4.0` `5` 处是否清、`promoBanners` 是否仍 `3` 个 `key`；`Runway` `1,352,167` 是否再变；`Runware` `endsAt 7` 是否保持、新上 `Seed Audio 1.5` / `MAI-Transcribe-2.5` 是否续挂；`fal` `12/21` 已过第 `2` 天、`250` 段文案是否撤、`2` 段第 `16` 次复核是否仍在、`Muse Video 2` 是否续挂。
9. **`Qoder` / `OpenCode`**：`Qoder` 到期第 `10` 天 `.com` `299,595` / `.cn` `290,506` 是否再变、`md5` 是否仍同值、是否摘页；`OpenCode` `11` 个 `-free` id 是否仍不变、`136,109` 是否再涨（`Claude 5.6` 两条付费行是否续增）。
10. **`Antigravity` / `ag_home` / `Astra` / `Devin`**：`/pricing` 第 `9` 期 `200`、`345,119` 是否再变、免费档是否仍 `2` 个、配额是否出现数字、`Antigravity Mobile` 是否留在页；`ag_home` 是否恢复 `200`；`Astra` 第 `12` 天 `Free` 是否出现；`Devin` `692,218` 与 `pricing 404` 第 `13` 期。
11. **`Anthropic` / `Kimi` / `Skydive`**：`Anthropic` 假期用量翻倍第 `2` 天（`1/3 4 p.m. PT` 止）条款是否改；`Opus 5.6` / `Sonnet 5.6` 定价页计数是否再动；`Kimi K3.2 Flash` API 与权重是否上线（官方逐字 `in the coming weeks`）；`Kimi` 博客是否出新卡；`Skydive` 第 `4` 天帮助页相对时间与条款；`openai.com/pricing` `Free 2` / `Skydive 2` 是否变。
12. **长期缺口**：`lmarena`（第 `39` 期）/ `grok`（第 `27` 期）/ `aa`（本期再归零，第 `5` 期）/ `deepmind_blog`（`29,569 → 0`）/ `gblog_ai`、`openai_chatgpt_pricing` 恢复与否；`000` 清单按 `0` 字节文件重数（本期 `22` 个）。

---

"""
