# -*- coding: utf-8 -*-
"""105 期正文文本（下）：五 / 六 / 七 / 八 / 九 / 脚注模板。"""

CH5 = """## 五、本期纠错清单（对 104 期）

1. **`104` 期 `4.2` 的 `Inkling-2-Small` 行仍是更早的旧读数。** 该行写 `209,788` 下载（`+2,648`）/ `likes 686`（`+4`），但同抓次 `?author=tmlab` 列表为 `225,130` / `758`（`103` 期列表为 `229,178` / `759`），至少连续两期没随表重取。**处置：`105` 期按 `105` 列表重写为 `229,980` / `758`（`+4,850` 对 `104` 列表值），并注明是 `?author=tmlab` 列表口径、`lastModified` 本期未单独取。**
2. **`104` 期把「页头横幅 `New Gemini Helium in Google Antigravity`」写成了 `/pricing` 可见内容。** `104` 落盘 `/pricing`（`209,194`）与 `105` 落盘（`334,815`）中 `New Gemini Helium` 均 `0` 命中；`105` 的 `ag_home`（`229,505`）里也只有链接 `blog/gemini-helium-in-google-antigravity`、文本仍 `0` 命中。**处置：`105` 期只写可核词频（`Gemini Helium` `9` 处、`Gemini Hydrogen` `7` 处、`Models included` `6` 处）与 `ag_home` 链接，不再写未见逐字的横幅。**
3. **`104` 期把「两次同字节」当成页面未变的旁证。** `104` 期写 `Runway` `1,344,521`「两次同字节」、`fal` `530,679`、`H3-Image` 定价页 `286,301`；`105` 期这三页字节仍同值，但 `md5` 全部改变、可见计数未变；反过来 `OpenCode` `130,781`、`AutoClaw` `72,494` 是 `md5` 同值。**处置：同字节只写「长度相同」；内容是否变看 `md5`，条目是否变看词频 / 集合。**
4. **`104` 期 `quick_items.csv` 的 `fal` 行状态与正文矛盾。** 该行 `截止日` 仍为 `2026-12-14`、`状态` 仍为 `over`，而同文件 `截止说明` 写 `12/21` 领取、`4.1` 行是 `🟢 生效中`、摘要写「距今 2 天」。**处置：`105` 期把该行改为 `截止日 2026-12-21`、`状态 live`，由 `q105.py` 同步。**
5. **`104` 期第八章第 `③` 条 `000` 清单漏列端点。** 漏了 `runway_news2` 与 `windsurf_pricing2`，只把 `mistral_news` 标 `×2`。**处置：`105` 期按落盘 `0` 字节文件逐个核对，共 `17` 个：`aa_home`、`cognition_blog`、`grok_pricing`、`hn_front`、`lmarena`、`meta_ai_blog`、`meta_blog`、`mistral_news`（`×2`）、`papers_hf`、`perplexity_blog`、`runway_news`（`×3`）、`windsurf_pricing`（`×2`）、`xai_news`；以后以 `find tmp_NNN_s -size 0` 逐文件比对，不手抄。**

---

"""

CH6 = """## 六、避坑提示（本期补入 4 条：451–454）

- **`451` 五格全平 ≠ 什么都没发生；先拆三格定义再看变动去了哪。** 本期 `OpenRouter` 全量 `479 → 479`、`max_price=0 17` / `:free 14` / `prompt=0 18` / `:batch 91` / `:tee 16` 全平，但同抓次仍有 `7` 行 `pricing` 数字变动与 `10` 处字段变动。**持平只写「集合 / 条数同值」，不要写成「平台没有变化」；三格不是同一集合（`17` ＝ `:free 14` ＋ `lyria` 三条，`18` 再加 `openrouter/free`）。**
- **`452` 写「N 条调价」只数 `prompt` / `completion` 数字；非价格字段单列。** 本期 `pricing` 数字变动 `7` 行、仅删字段 `0` 行；另 `is_moderated false → true` `3` 条、`max_completion_tokens` `6` 条、`step-5` 上下文 `1,048,576 → 1,000,000`。**把这些并进「调价」会误导；`is_moderated` 与上下文长度不是价格、也不是免费权益。**
- **`453` `downloads 0` / 个位数只记当次读数：次日可爆量，既不说「没人要」也不反推。** 新开源四件第 `2` 天：`Cascade 3` `0 → 1,392`、`Muse Glimmer 1.5` `3 → 4,645`（同族 `GGUF` `160,103`）、`INTELLECT-4` `2 → 63`、`Nex-IC` `53 → 93`；此前 `NemoChonk` 两仓 `0 → 15,516` / `4,434`、`EmbeddingGemma` 的 `GGUF` `0 → 2,644` 同理。**`downloads` 是近 `30` 天滚动、`likes` 更接近实时；首日数字只说「首日」，不用来下判断。**
- **`454` 同字节 ≠ 同内容；`?author=` 列表会旧于详情。** `105` 期 `fal` `530,679`、`Runway` `1,344,521`、`www.minimaxi.com/pricing` `286,301` 字节均与上期同值但 `md5` 全变；而 `?author=meta-models` 列表里主仓 `likes 784`、详情文件是 `847`，`Inkling-2-Mini-Base` 列表 `574`、详情 `594`。**内容判断用 `md5` + 词频；数字冲突以详情 JSON 为准，作者列表只当仓清单。**

---

"""

CH7 = """## 七、按任务选型速查（延续 104 期 · 本期改 `20` 行）

| 你想要 | 选这个 | 本期变化 | 边界 |
| --- | --- | --- | --- |
| **零成本调 API、要免费池** | `OpenRouter` `:free` 池 | **`14` 条不变（与 `104` 同）；全量 `479`、五格全平（`17/14/18/91/16`）** | **`max_price=0` 含 `lyria` 按次三条；`prompt=0` 还含 `openrouter/free`；三格不是同一集合** |
| **便宜调 DeepSeek 新 Flash** | `openrouter.ai` 的 `1214` / `1214:batch` | **`1214` `$0.034`/`$0.60`（输出 `−20%`）；`1214:batch` `$0.05`/`$0.15`（输出 `−21.1%`）、缓存读 `$0`；`1214:tee` `$0.55`/`$1.40` 不变** | **`overrides` 仍未回填；别名 `~deepseek-flash-latest` 同降 `−20%`** |
| **按官方价核 DeepSeek** | `docs.deepseek.com` 价目页 | **`29,608` 字节、`md5` 同值（未变）** | **闲时 `$0.15`/`$0.6`、峰时 `$0.3`/`$1.2`、缓存 `$0.003`/`$0.006` 均未动** |
| **30B 开源多模态、单卡本地跑** | `meta-models/Muse-Glimmer-1.5-30B` | **`4,645`（`+4,642`）/ `847` 赞（`+353`）；同族 `GGUF` `160,103` / `8` 仓合计 `187,491`** | **`Apache-2.0`；`OpenRouter` `$0.30`/`$1.20`；首日 `3` 只是时点读数** |
| **新开源、要 `:free` 同日可调** | `prime-intellect/intellect-4` / `:free` | **`63`（`+61`）/ `69` 赞（`+44`）；付费 `$0.10`/`$0.40`、`:free` `$0`/`$0` 不变；新出 `INTELLECT-4-BF16`** | **`MIT`；`1M`；`:free` 与付费同 `created 12/19 10:07` 北京** |
| **半导体 IC 设计 agent** | `nex-agi/Nex-IC` | **`93`（`+40`）/ `10` 赞（`+1`）；`$0.60`/`$2.40`、`262K` 不变；同族 `Nex-IC-Flash` `47` / `10`** | **`MIT`；约 `749B`；`created 12/14`/`12/17` 均早于 `104` 窗口** |
| **NVIDIA 新 MoE 开源** | `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` | **`0 → 1,392` / `135 → 278` 赞；`BF16 31.6B`** | **`openmdw-1.1` 须读原文；本抓次 `OpenRouter` 仍无 id** |
| **要便宜的开源 `:free` 国产档** | `z-ai/glm-5.3:free` | **仍在 `:free 14` 池内，`$0`/`$0`、`1M`；本期 `:free` 无进出** | **随时可摘；`:free` 与付费档 id 不同** |
| **监控平台侧价格 / 字段变动** | `OpenRouter` 全量 `pricing` | **`7` 行数字变动（`1017` `−26.5%`、`1214` `−20%`、`gemma-3-27b-it` `+181.2%`、`kimi-k2.5` `+20%`、`qwen3.5-35b-a3b` `+130.8%`）；`10` 处字段变动** | **数字 / 字段分列；单期快照不作趋势** |
| **一键跑 `Qwen4`（`4-bit`）** | `unsloth/Qwen4-35B-A3B-GGUF` | **`37,639,329`（`+1,352,383`）；`GGUF` 合计 `112,547,925`（`+5,105,504`）；`88.8×`** | **`limit=200` 是下界；`200` 条进 `25` / 出 `25`** |
| **搬官方权重、要可审计** | `Qwen/Qwen4-35B-A3B` | **`423,983`（`+20,463`）/ `10,771` 赞（`+133`）；`-FP8` `441,720`（`+9,781`）/ `1,133`（`−24`）** | **`downloads` 近 `30` 天口径；两仓点赞方向相反** |
| **医疗影像/文本离线检索** | `google/embeddinggemma-biomed` | **第 `3` 天 `1,133`（`+726`）/ `189` 赞（`+43`）；`GGUF` 仓 `2,644`（`+1,477`）** | **`HAI-DEF Terms`（`license: other`）；分数官方自报** |
| **最强国产旗舰、但只能调 API** | **MiniMax `M4`** | **第 `16` 天官方仓仍无；第三方 `5` 仓 `4,985`（`+156`）/ `6` 赞（`+3`）** | **第三方仓是社区蒸馏；无开源时间表** |
| **要一个 `$0` 的浏览器 agent 额度** | `Google Antigravity` 个人免费档 | **`/pricing` 第 `6` 期 `200`（`334,815`、`+125,621`）；免费档 `$0/month` ＋ `2` 个模型；`Pro $19.99/month` 首次可读** | **配额仍无数字（第 `27` 期）；`ag_home` 恢复 `200`** |
| **要一个「替你在电脑上点」的免费时长** | `OpenAI Skydive` 假期促销 | **`ChatGPT Plus`（EEA / 英国 / 瑞士除外）或 `Business` 标准席每周 `60` 分钟 `Default` 速度免费，到 `2027-01-02 10:00 PT`** | **自动灰度、无需报名；`macOS 26+` / Windows；到期剩余分钟不保留** |
| **写代码、要平台内免费模型** | `OpenCode` `-free` 池 | **`11` 个 `id` 与 `12` 行文案不变；页 `130,781`（`0`、`md5` 同值）；`limited time` `16`** | **免费段 `limited time` 无结束日；新付费行不进池** |
| **国内免费额度、要一页看全** | `AIHOT` Token 羊毛 | **`56` 项（`0`）/ `¥809`（`0`）/ 页 `190,959`（`+645`）；`41` 张核实日转 `12/20`** | **折算自报、不配平；卡册 `56`** |
| **视频/图像分发层促销** | `Runway` / `Runware` | **`Kling` 过期第 `19` 天仍挂；`Runware` `endsAt` `7` 条不变、`880,738`（`+98`）** | **分发层页；过期横幅留在数组是常态；同字节看 `md5`** |
| **阿里 HappyWan 免费段** | `fal.ai/happy-wan` | **`2` 段第 `13` 次复核仍在；`250` 段领取 `12/21`（距今 `1` 天）；页 `530,679`（`0`、`md5` 变）** | **`5` 折不是免费；仅 `480p`；额度不结转** |
| **查一次性限时表 / 已过期清单** | 本期 `4.1`（`73` 行） | **`Qoder` 到期第 `7` 天（`.com` `299,595`、`−567,648`）；`微信小程序`/`七牛云` `12/31` 距今 `11` 天；新增 `Skydive` `1/3`** | **带小时短语保留上期小时位、只进天数；`Devin pricing 404` 第 `10` 期** |

---

"""

CH8 = """## 八、本期信源体系更新

**① 本期主抓（窗口 `12/19 18:30 → 12/20 12:55`）：** `openrouter.ai/api/v1/models` 全量 `479` ＋ 四切片；`hf-mirror.com` 的 `27` 单位详情（串行）＋ `Muse-Glimmer-1.5-30B`、`INTELLECT-4`、`Nex-IC`、`Nemotron-Labs-Cascade-3-30B-A3B`、`NemoChonk` 两仓、`embeddinggemma-biomed` 三仓、`DeepSeek-1214`、`hydra-1-flash` 单列仓 ＋ `?search=Qwen4-35B-A3B-GGUF&limit=200` ＋ `?author=` 列表；`aihot.news/free-tokens`（`190,959`）＋ 首页（`232,894`）；`freellm.net`（`152,606`）；`runway.com/pricing`（`1,344,521`）；`runware.ai/pricing`（`880,738`）；`fal.ai/happy-wan`（`530,679`）；`opencode.ai/docs/zen`（`130,781`）；`docs.qoder.com/zh/events/minimax-m4-discount` / `docs.qoder.cn/events/minimax-m4-discount`（`299,595` / `290,506`）；`antigravity.google/pricing`（`334,815`）＋ `antigravity.google/`（`229,505`）；`openai.com/index/introducing-gpt-6-3-astra/`（`577,340`）＋ `openai.com/pricing`（`858,289`）；`docs.devin.ai/desktop/models`（`742,815`）；`autoclaw.zhipuai.cn/blog/news`（`72,494`）；`www.minimaxi.com/pricing`（`286,301`）；`deepseek.com` 价目与新闻页（`29,608` / `113,924`）；`OpenAI` Skydive 三页（`424,425` / `128,832` / `89,689`）＋ 媒体 `The Decoder`（`168,157`）。

**② 端点清单：** 本期沿用 `104` 期的 **`218` 个去重端点**，未新增 / 未删减；`Skydive` 三页与 `The Decoder` 为窗口外补抓的定向一手（不占清单编号）。

**③ 本期 `000` / 缺口（`17` 个，按 `0` 字节文件逐个核）：** `aa_home`、`cognition_blog`、`grok_pricing`、`hn_front`、`lmarena`、`meta_ai_blog`、`meta_blog`、`mistral_news`（`×2`）、`papers_hf`、`perplexity_blog`、`runway_news`（`×3`，含 `runway_news2`）、`windsurf_pricing`（`×2`）、`xai_news`。**长期缺口**：`lmarena`（第 `36` 期）、`grok.com/pricing`（第 `24` 期）、`aa`（第 `3` 期）。**`ag_home` 已恢复 `200`。**

**④ `404` / `403` / `412` / `301`：** `404` ＝ `autoclaw_m11w5`–`m11w9`、`devin_pricing`、`devin_changelog`、`gh_touchanything`、`ithome_ai`、`leiphone`、`qoder_events`；`403` ＝ `geekpark`、`ms_ai_blog`、`producthunt_ai`；`412` ＝ `caict`；`301` ＝ `openai_chatgpt_pricing`。

**⑤ 新信源抽样（用户 `T0–T4` 清单）：** 本期未扩大抽样，沿用 `098` 的 `27` 个抽样结论（`11` 个 `200`、`16` 个 `000`/`403`/`404`）；`aihot.news` 主站可读；本期新增 `OpenAI` 帮助中心两个 `Skydive` 页与媒体 `The Decoder` 的一手 / 二手对照。

---

"""

CH9 = """## 九、来源与核查说明

**本期一手来源（按引用顺序）**：`openrouter.ai/api/v1/models`（全量 `479` 与 `max_price=0` / `:free` / `:batch` / `:tee` 四个子集，`id` 已落盘）；`hf-mirror.com/api/models/` 的 `27` 个跟踪单位与 `meta-models/Muse-Glimmer-1.5-30B`、`PrimeIntellect/INTELLECT-4`、`nex-agi/Nex-IC`、`nvidia/Nemotron-Labs-Cascade-3-30B-A3B`、`mistralai/NemoChonk-Nano-95B-A7B-Preview`、`…-Flash-422B-A24B-Preview`、`google/embeddinggemma-biomed`、`litert-community/embeddinggemma-biomed-740m-litert-lm`、`ggml-org/embeddinggemma-biomed-GGUF`、`deepseek-ai/DeepSeek-V4.1-Flash-1214`、`perplexity-ai/hydra-1-flash`，以及 `?author=` 列表与 `?search=Qwen4-35B-A3B-GGUF&limit=200`；`aihot.news/free-tokens`（`190,959`）；`freellm.net`（`152,606`）；`runway.com/pricing`（`1,344,521`）；`runware.ai/pricing`（`880,738`）；`fal.ai/happy-wan`（`530,679`）；`opencode.ai/docs/zen`（`130,781`）；`docs.qoder.com/zh/events/minimax-m4-discount` / `docs.qoder.cn/events/minimax-m4-discount`（`299,595` / `290,506`）；`antigravity.google/pricing`（`334,815`）＋ `antigravity.google/`（`229,505`）；`openai.com/index/introducing-gpt-6-3-astra/`（`577,340`）＋ `openai.com/pricing`（`858,289`）；`docs.devin.ai/desktop/models`（`742,815`）；`autoclaw.zhipuai.cn/blog/news`（`72,494`）；`www.minimaxi.com/pricing`（`286,301`）；`deepseek.com` 价目页与新闻页（`29,608` / `113,924`）；`OpenAI` `Skydive` 产品页（`424,425`）＋ 帮助中心 `Using Skydive on Mac and Windows`（`128,832`）＋ `Skydive holiday promo`（`89,689`）。

**二手/聚合来源（已标注）**：`AIHOT`（羊毛页、首页，只作线索与转引）；`freellm.net`（第三方名录）；`The Decoder`（`2026-12-19`，`Skydive` 报道，只作媒体对照）；外部检索的 `OpenAI` / `Google` 博客与第三方榜单：**未落盘、未直抓，只作外部检索口径，本期不据此改写一手数字**。

**核查纪律**：① 每个数字都来自当次抓取的原文，**不做跨期相加、不做跨名单相减**；② `HF` 读数来自镜像（`huggingface.co` 本机 `000`）；③ `downloads` 为近 `30` 天口径、**可负增长、可整批刷新、首日 `0` 不代表没人要**；④ 聚合器**只作方向证据，不作官方口径**；⑤ **页字节一律 `wc -c`、同抓次配对**；⑥ **「公告日」「仓的 `createdAt`」「上架日」三件事分开写**；⑦ **没取到的页写「未复核」，不写「没变化」**；⑧ **半截响应整次作废**；⑨ **`pricing` 字典变动先拆「数字变动 / 仅删字段」；非价格字段再单列**；⑩ **平台价与官方价分列**；⑪ **开源权重与免费 API 分四层核**；⑫ **同字节看 `md5`，同 `md5` 才写逐字节未变**；⑬ **`?author=` 列表与详情冲突以详情为准**。

**已知限制**：① `Skydive` 的 `17×` / `26×` / `OSWorld 2.1` 约 `2` 分钟 vs `11` 分钟均为 OpenAI 自报、未独立复现；② `openai.com` 的 `Skydive` 产品页未逐段核对全部限制条款，只引了帮助中心促销页与产品页首段；③ `Muse Glimmer 1.5` 同族 `8` 仓合计来自 `?author=meta-models` 列表、与主仓详情 `likes` 差 `63`（`784` vs `847`），汇总只用列表值；④ `Nex-IC-Flash` / `INTELLECT-4-BF16` 只读列表元数据，未取详情；⑤ `openmdw-1.1` 与 `Apache-2.0` 的许可证原文未逐条读；⑥ `ag_home` 恢复 `200`，但首页内容只核了 `Gemini Helium` / `New Gemini Helium` 词频；⑦ `AutoClaw` 只能核到「公开博客没有」；⑧ `MiniMax M4` 官方权重无时间表；⑨ `Antigravity` 配额仍无数字（第 `27` 期）；⑩ 带小时的倒计时**保留上期小时位、只进天数**，不足一天的部分未逐行重算；⑪ `Qoder .com` 页字节缩 `65%` 但可见文本未变，页面结构原因未查；⑫ `MiniMax M3.1 / M2` 等历史页未重取。

---

"""

FOOT = """### ④ 本期第四章脚注

**① 三态分布（按 `CSV` 逐行实算；`CSV` 本期已重跑，`@@TOTAL@@` 条与表体一致）**：

- **【A】已过期但状态仍非收口态：`@@A@@` 条（`104` 期 `44`，`@@D_A@@`）** —— 桶内最老的仍是 `腾讯老混元` 停服（`09-30`，**已过 `81` 天**，`Q04` 连续第 `75` 期未决）；`豆包工作 30 天订阅`（`10-17`，已过 `64` 天）、`腾讯智能体平台元器`（`10-29`，已过 `52` 天）；最年轻的是 `杭州全城 Coding`（`12-09`，已过 `11` 天）。**无新增无移出。**
- **【B】14 天内到期：`@@B@@` 条（`104` 期 `8`，`@@D_B@@`）** —— 六条 `12/31`（`Gemini 3.8 Flash`、`Moonshot K2`、`腾讯云 TokenHub`、`微信小程序`、`Hy4 flash` 工作台限免、`七牛云 Conatus`）＋ `fal` 顺延（`12/21`，距今 `1` 天）＋ `Runway` 企业版（`1/1`，距今 `12` 天）＋ **新增 `OpenAI Skydive` 假期促销（`1/3`，距今 `14` 天）**。**`12/31` 距今 `11` 天。**
- **【C】已结束：`@@C@@` 条（`104` 期 `9`，`@@D_C@@`）** —— `Qoder MiniMax M4`、`电信星辰 MaaS` 仍在；无进出。
- **【D】无截止日：`@@D@@` 条（`104` 期 `228`，`@@D_D@@`）** —— `4.2` 无新增行（`75 → 75`），`4.1` 新行有截止日、不进 D 桶；无旧名归并。
- **【E】窗口外（>14 天）：`@@E@@` 条（`104` 期 `0`，`@@D_E@@`）** —— **空桶**。
  **对账：`A@@A@@ + B@@B@@ + C@@C@@ + D@@D@@ + E@@E@@ = @@TOTAL@@`。** ✅ **`CSV` 按 `105` 表体重建，`@@TOTAL@@` 条与表体一致**；**`@@TOTAL@@ = 4.1 的 73 + 4.2 的 75 + 总账并入的 @@LEDGERONLY@@`**；**`289 → 290` 是 `4.1` 补 `1` 行（`OpenAI Skydive`），无删行**。

**② 色标与状态双口径（按 `CSV` 实算，共 `@@TOTAL@@`）**：

- **色标（状态列行首）**：🟢`@@GREEN@@`（`104` 期 `214`，`@@GDIFF_P1@@`）/ 🟡`@@YELLOW@@` / ⚠`@@WARN@@` / 🟠`@@ORANGE@@` / ⚪`@@WHITE@@` / 🔴`@@RED@@` / 空`@@EMPTY@@` ＝ **`@@TOTAL@@`**
- **`classify()`（状态列语义）**：`live @@LIVE@@`（`104` 期 `213`，`@@LDIF_P1@@`）/ `pending @@PENDING@@` / `unclear @@UNCLEAR@@` / `switch @@SWITCH@@` / `over @@OVER@@` / `crit @@CRIT@@` ＝ **`@@TOTAL@@`**

**本期净变化：`live +1`、`🟢 +1`（`4.1` 补入 `OpenAI Skydive` 假期促销）；其余状态与色标全部不动。`0` 归档 / `0` 改期 / `1` 补入（`4.1` Skydive）/ `0` 移出。**

**⚠️ `🟢` 与 `live` 差 `@@GDIFF@@`，第 `19` 期仍在 —— 结构性差额，不是错误。** 差额出在 `OpenCode DeepSeek V4.1 Flash` 那一行（状态列同时含「口径」与「存疑」，`classify()` 先命中 `unclear`，色标却是 `🟢`）。**处置：差额每期实跑、不当常数、不追改历史。**

**③ 逐行 diff（按行名对齐）**：

- **`4.1` 共 `73` 行（`72 → 73`，补 `1` 行）**：**实质改写 `@@S41_SUB@@` 行**；**仅换数字 `@@S41_NUM@@` 行**（天数 `±1`、期数推进等）；**一字未动 `@@S41_SAME@@` 行**（按 `72` 行对齐）；**补入 `1` 行（`OpenAI Skydive` 假期促销）**。**口径：带小时的短语保留上期小时位，只进天数**（第九章已知限制第 `10` 条）。
- **`4.2` 共 `75` 行（`75 → 75`，不增不减）**：**实质改写 `@@S42_SUB@@` 行**、**补入 `0` 行**；**仅换数字 `@@S42_NUM@@` 行**；**一字未动 `@@S42_SAME@@` 行**。
- **`0` 归档 / `0` 改期 / `1` 补入（`4.1`）/ `0` 移出**：**`4.2` 无新增 → 总账 `217` 条不变、`CSV` `289 → 290`**。`OpenRouter` 免费档行读数 `479/17/14/18` 与上期同值。

**④ `106` 期强制动作（`12` 条）**

1. **`OpenRouter` `479` 第 `3` 期**：全量是否续平、五格（`17`/`14`/`18`/`91`/`16`）是否仍全平；零价 `18` 个 id 是否仍逐条不变；`:free` 是否有新增或摘除。
2. **同抓次 `7` 行调价第 `2` 期**：`1214` 输出 `$0.60` 是否站稳、`1214:batch` `$0.15` / 缓存 `$0` 是否续；`1017` `$0.294` / 缓存 `$0.00294`；`gemma-3-27b-it` `$0.45` 与缓存 `$0.04`、`kimi-k2.5` `$0.60`/`$3.00`、`qwen3.5-35b-a3b` `$0.15`/`$1.00` 是否回吐；`is_moderated true` `3` 条是否扩散。
3. **新开源四件第 `3` 天**：`Muse-Glimmer-1.5-30B` `4,645` / `847`、同族 `GGUF` `160,103`；`INTELLECT-4` `63` / `69` 与 `INTELLECT-4-BF16`；`Nex-IC` `93` / `10` 与 `Nex-IC-Flash`；`Cascade 3` `1,392` / `278`；`NVIDIA` 是否进 `OpenRouter`。
4. **`HF` 回补第 `9` 期**：`27` 单位 `+139,263` 后是否续涨；`Hy4-flash` 三仓是否连续第 `3` 期齐跌；`ERNIE-Base`、`LongCat` 是否续跌；`likes` `10` 涨 `12` 平 `5` 跌是否扩大。
5. **`Qwen4` 的 `GGUF`**：`112,547,925` 是否破 `1.15` 亿；`unsloth 37,639,329` 是否破 `3,800` 万；倍数 `88.8×` 是否再收窄；`200` 条集合是否继续大换血（`25` 进 `25` 出）。
6. **`AIHOT` `56` / `¥809` 第 `3` 期**：`56` 项 / `¥809` 是否仍平；核实日 `12/20` `41` 张是否续转 `12/21`；`12/19` `4` 张是否再动。
7. **`freellm.net` `526/305/31/447`**：页 `152,606` 是否续涨；四格是否续升；`Providers 31` 是否变。
8. **`Runway` / `Runware` / `fal`**：`Kling` 过期第 `20` 天是否摘；`Runway` 是否仍 `1,344,521`（看 `md5`）；`Runware` `endsAt 7` 是否保持、`880,738` 是否续变；`fal` `12/21` 当天最后一天、`2` 段第 `14` 次复核是否摘、`250` 段是否改文案。
9. **`Qoder` / `OpenCode`**：`Qoder` 到期第 `8` 天 `.com` `299,595` / `.cn` `290,506` 是否再变、可见文本是否仍不变、是否摘页；`OpenCode` `11` 个 `-free` id 是否仍不变、`md5` 是否变。
10. **`Antigravity` / `ag_home` / `Astra` / `Devin`**：`/pricing` 第 `7` 期 `200`、`334,815` 是否再膨胀、`Pro $19.99` 是否改版、免费档是否仍 `2` 个；`ag_home` 是否稳 `200`；`Astra` 第 `10` 天 `Free` 是否出现；`Devin` `742,815` 与 `pricing 404` 第 `11` 期。
11. **`OpenAI Skydive`**：促销 `4.1` 行第 `1` 天起；`openai.com/pricing` `Free 2` / `Skydive 2` 是否变；帮助中心 `Skydive holiday promo` 是否改期 / 改额度；`Skydive` 是否进 `Free` 档；`MiniMax M4` 第 `17` 天官方仓、`AutoClaw` `M11W8` 第 `7` 天 / `M11W9` 第 `5` 天是否仍 `404`。
12. **长期缺口**：`lmarena`（第 `37` 期）/ `grok`（第 `25` 期）/ `aa`（第 `4` 期）/ `ag_home` 复核；`000` 清单按 `0` 字节文件重数。

---

"""
