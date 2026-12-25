# -*- coding: utf-8 -*-
"""110 期正文后部：CH5 / CH6 / CH7 / CH8 / CH9 / FOOT。"""

CH5 = """## 五、本期纠错清单（对 109 期）

1. **`109` 期 4.1 第 `74` 行（火山引擎 `Seedance 2.6 flash`）页字节写 `1,995,724`（`+18,556`）—— 那是 `108` 期的值。** `109` 期同抓次落盘 `tmp_109_s/volcengine_free.html` 实为 **`1,996,494`**（`108 → 109` 应为 `+770`；`109` 期同章 4.1 导语与第一章第 `5` 节当时也写 `1,996,494`，只有该行没跟上）。**处置：`110` 期该行写本期同抓次 `volcengine.html` / `volcengine_free.html` 双双 `1,997,461`（`+967`）；已过期行内页字节一律以本期同抓次落盘文件 `wc -c` 为准、不沿用上期行文。**
2. **`109` 期 4.2「`Mistral` `Mistral 5 Nano` / `Flash`」行写 `OpenRouter` 两条 `is_open_weight` 仍 `false` —— 与同抓次 JSON 不符。** `109` 与 `110` 两期 `or_all.json` 中 `mistralai/mistral-5-flash`、`mistralai/mistral-5-nano` 均为 **`is_open_weight true`**；`109` 期全量计数 `is_open_weight 193 → 194` 也只有在两条转 `true` 时才成立。**处置：`110` 期该行改写 `is_open_weight 为 true` 并注明 `109` 期误写；`4.2` 行引用 `OpenRouter` 字段必须回查同抓次 `or_all.json` 逐 `id` 值，不抄上期结论。**
3. **`109` 期 4.2 第 `33` 行「`ERNIE-5.5-Flash-Preview` 开放权重」写三仓 `29,966` / `3,348` / `6,301`（合计 `39,615`，`+871`）—— 那是 `108` 期读数。** `109` 期同抓次 `a109_hf` 与 `4.1` 第 `6` 行均为 **`30,491` / `3,450` / `6,533`（合计 `40,474`，`+859`）**；同一期两处对同一组三仓给了两套数。**处置：`110` 期 4.2 行写本期值 `30,029` / `3,232` / `6,395`（合计 `39,656`，`−818`、likes `415 + 21 + 17 = 453`，`−24`）；`4.1` 与 `4.2` 同源三仓必须同值。**
4. **`109` 期 4.2 第 `32` 行「`ERNIE-5.5-Flash-Base`」写主仓 `5,703`（`−5`）、`BF16` `3,385`（`+30`）、`likes` `318` + `50`（`368`，`+1`）—— 同属 `108` 期旧值。** `109` 期同抓次实为 主仓 **`5,666`**、`BF16` **`3,368`**、`likes` `319` + `50`（`369`）；`110` 期同抓次为 主仓 **`5,571`（`−95`）**、`BF16` **`3,355`（`−13`）**、`likes` **`303` + `48`（`351`，`−17`）**。**处置：`110` 期行写本期值并注「主仓连续第 `10` 期下调」；`Base` 两仓与 `Preview` 三仓的 `likes` 一律以详情口径、不混 `?author=baidu` 列表。**

---

"""

CH6 = """## 六、避坑提示（本期补入 4 条：471–474）

- **`471` `expiration_date` 到期次日出目录：字段只说明页面自报到期日，不能反推「因到期而移除」，也不能拿同前缀一行代替整族。** 本期 `thinkingmachines/inkling-small` 的 `expiration_date` 逐字 `2026-12-24`，`12/25` 全量 `489` 条里已无此 `id`（全量 `expiration_date 26 → 25`、`is_open_weight 194 → 193` 两条差额都由这一行带走）；但同门 `inkling-2-mini` / `:tee`、`inkling-2-small` / `:tee`、`inkling-small:batch`、`inkling` 仍在。**判据：① 目录行是否在，只看本期全量 `id` 集合；② 到期日只照抄 `expiration_date`，不写因果（接避坑 `469`）；③ 同族回归/退出要按完整 `id` 比对，前缀相同不算一条。**
- **`472` 同抓次两次读数差 `191,354` 且关键词成批复现：先按「读数不稳」处理，只写第几份读到，不写「活动恢复 / 下架」。** 本期 `Runway` 同抓次第一份 `1,318,290`（`promoBanners` `0`、`Kling` `7`、`Kling 4.0` `0`）、第二份 `1,509,644`（`promoBanners` `1`、`Kling` `21`、`Kling 4.0` `5`、`November` `8`、`25% off` `6`、`Sign by 12/31` `2`），但第二份读到的三条横幅里两条 `expiresAt` 是 `2026-12-23T16:10Z` / `2026-12-01T05:00Z`（均过期）、一条是 `HOWIAI` 折扣码 —— **是历史横幅数组，不是「活动恢复」**。**判据：同抓次两次字节不同 → 只写「第几份读到」；读到过期 `expiresAt` → 不写「仍在促销」；要写恢复，须等下期单值 + 未过期条款。**
- **`473` 同一模型在「权重仓 / API 目录 / 下游平台」三处必须分开写，不能互相印证「免费」。** 本期 `智谱 GLM-5.4` 同时在：`HF` 权重（可下载、`license: other`）、`OpenRouter` `z-ai/glm-5.4`（`$1.4`/`$4.4`、付费行、不在 `:free 14`）、`Devin` 模型页（`GLM-5.4` High/Low/Max、`MODEL_PROVIDER_ZAI`、付费档）。**任何一处都不构成「免费 API」；「开放权重」只说明权重可下载，不等于免费调用，也不等于进免费池。**
- **`474` 新条目「首记」前先分官方仓 / 同组织其他仓 / 社区派生仓三口径，并把列表与详情的 `likes` 差写出来。** 本期 `GLM-5.4`：详情 `likes 797`、`?author=zai` 列表 `790`、`trending` `724`（差 `7`）；`?author=zai` `25` 条里官方 `GLM-5.4` 系只有 `GLM-5.4` / `-BF16` `1,887` / `-FP8` `449`，而 `?search=GLM-5.4` `40` 条里多数是社区仓（`13` 个 `GGUF`、窗口内新建 `6` 仓）。**判据：官方/同组织/社区分列；`?author=` 与详情冲突以详情为准并写出接口名（接 `107` 期纠错第 `3` 条）；社区新仓不算官方发布。**

---

"""

CH7 = """## 七、按任务选型速查（延续 109 期 · 本期改 `22` 行）

| 你想要 | 选这个 | 本期变化 | 边界 |
| --- | --- | --- | --- |
| **零成本调 API、要免费池** | `OpenRouter` `:free` 池 | **`14` 条逐条不变（`zero diff` / `free diff` 均空）；全量 `490 → 489`（进 `0` / 出 `1`，出的是付费行 `inkling-small`）；五格 `17/14/18/94/21` 全平** | **`max_price=0 17` 含 `lyria` 三条；`prompt=0 18` 还含 `openrouter/free`；看同门先比 `id` 全文** |
| **想用混元新 Flash、要免费额度** | `腾讯混元 Hy4.1 flash` · `WorkBuddy` | **限时免费至 `2027-01-31`（媒体转述；按 `12/25` 距今 `37` 天）；第 `2` 天** | **产品内限免、不是 API 免费；未取到 `WorkBuddy` 官方页；媒体口径** |
| **想调 `Hy4.1 flash` API** | `openrouter.ai` 的 `tencent/hy4.1-flash` | **`$0.035` / `$0.1405`、缓存 `$0.0015`、`1M`、`is_open_weight true`、`19` 个参数、本期未动** | **与 `hy4-flash` 同价、`hy4-flash` 未下架；汇率 `7.1` 是本报假设** |
| **便宜调 DeepSeek 新 Flash** | `openrouter.ai` 的 `1214` / `1214:batch` | **`1214` 输入 `−50.0%`（`$0.01`）/ 输出 `+20.0%`（`$0.12`）/ 缓存 `+400.0%`（`$0.09`）；`:batch` `$0.025` / `$0.15`；`max_completion_tokens 262,144`** | **同抓次 `11` 行里 `2` 行是别名；平台价单期快照** |
| **30B 开源多模态、单卡本地跑** | `meta-models/Muse-Glimmer-1.5-30B` | **`54,301`（`+8,674`）/ `1,817` 赞（`+100`）；同族 `GGUF` `1,573,580`（`+184,455`）、`8` 仓合计 `1,881,333`、`29.0×`** | **`Apache-2.0`；`OpenRouter` `$0.30`/`$1.20`；`downloads` 近 `30` 天滚动** |
| **新开源、要 `:free` 同日可调** | `prime-intellect/intellect-4` / `:free` | **`2,913`（`+631`）/ `274` 赞（`+32`）；`INTELLECT-4-BF16` `496`（`+99`）/ `6`（`0`）；`:free` `$0`/`$0` 不变** | **`MIT`；`:free` 仍在池；两仓 `lastModified 12/24 13:24Z` 窗口内** |
| **半导体 IC 设计 agent** | `nex-agi/Nex-IC` | **`506`（`+102`）/ `11` 赞（`0`）；`$0.60`/`$2.40`、`262K` 不变；同族 `Nex-IC-Flash` `228`（`+50`）/ `10`（`0`）** | **`MIT`；约 `749B`；`Nex-IC-Flash` 为 `license: other`** |
| **NVIDIA 新 MoE 开源** | `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` | **`16,410`（`+2,398`）/ `1,040` 赞（`+69`）；`40` 文件（`0`）、`lastModified 12/23 22:19Z` 未变** | **`openmdw-1.1` 须读原文；本抓次 `OpenRouter` `489` 条仍无 id；详情 `1,040` vs 列表 `1,018`** |
| **NVIDIA 4B 级小模型** | `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B` | **第 `3` 期补抓详情：`GGUF` `26,381`/`285`、`NVFP4` `951`/`47`、`BF16` `1,970`/`210`；合计 `29,302`/`542`** | **`license: other`；列表 `likes` 与详情不同、以详情为准；`OpenRouter` 无 id** |
| **要便宜的开源 `:free` 国产档** | `z-ai/glm-5.3:free` | **仍在 `:free 14` 池内，`$0`/`$0`、`1M`；主线 `glm-5.3` 本期输入 `+481.4%`（`$0.45`）、输出 `+28.7%`、缓存 `−100.0%`** | **随时可摘；目录字段能加能删、不入 `4.1`（避坑 `469`）** |
| **监控平台侧价格 / 字段变动** | `OpenRouter` 全量 `pricing` | **`11` 行数字变动（`2` 行别名）、`0` 行仅字段；`6` 处非价格字段；`is_moderated` `145 → 143`、`expiration_date` `26 → 25`、`is_open_weight` `194 → 193`** | **数字 / 字段分列；`11` 行里 `2` 行是别名（避坑 `459`）** |
| **一键跑 `Qwen4`（`4-bit`）** | `unsloth/Qwen4-35B-A3B-GGUF` | **`43,338,531`（`+1,044,952`）；`GGUF` 合计 `136,968,432`（`+5,383,830`、进 `20` / 出 `20`）；`83.96×`** | **`limit=200` 是下界；三分量全正；`unsloth` 点赞 `4,783`** |
| **搬官方权重、要可审计** | `Qwen/Qwen4-35B-A3B` | **`516,189`（`+19,901`）/ `11,631` 赞（`+86`）；`-FP8` `492,676`（`+11,216`）/ `1,149`（`0`）** | **`downloads` 近 `30` 天口径；主仓 `likes` 详情 `11,631` vs `?author=Qwen` 列表 `11,577`** |
| **医疗影像/文本离线检索** | `google/embeddinggemma-biomed` | **第 `8` 天 `2,171`（`+154`）/ `423` 赞（`+46`）；`GGUF` 仓 `3,577`（`+191`）；三仓续涨** | **`HAI-DEF Terms`（`license: other`）；分数官方自报** |
| **最强国产旗舰、但只能调 API** | **MiniMax `M4`** | **第 `21` 天官方仓仍无；第三方 `5` 仓 `5,842`（`+145`）/ `6` 赞（`0`）** | **第三方仓是社区蒸馏；无开源时间表** |
| **要一个 `$0` 的浏览器 agent 额度** | `Google Antigravity` 个人免费档 | **`/pricing` 第 `11` 期 `200`（`344,110`、`0`）；免费档 `$0/month` ＋ `2` 个模型；`ag_home` 仍 `000`** | **配额仍无数字（第 `32` 期）；同字节、`md5` 变** |
| **要一个「替你在电脑上点」的免费时长** | `OpenAI Skydive` 假期促销 | **`ChatGPT Plus`（EEA / 英国 / 瑞士除外）或 `Business` 标准席每周 `60` 分钟 `Default` 速度免费，到 `2027-01-02 10:00 PT`（第 `6` 天条款未改）** | **自动灰度、无需报名；`macOS 26+` / Windows；帮助页 `Updated: yesterday` 只改相对时间** |
| **写代码、要平台内免费模型** | `OpenCode` `-free` 池 | **`10` 个唯一 `id` 不变；页 `135,702`（同字节、`md5` 同值）** | **`limited time` 无结束日；`hy4-flash-free` 展示名维持 `Hy4.1 flash Free`** |
| **国内免费额度、要一页看全** | `AIHOT` Token 羊毛 | **`57` 项（`0`）/ `¥808`（`−3`）/ 页 `195,098`（`+74`）；`4` 进 `4` 出为折算微调；核实日 `12/25` `42` 张** | **折算自报、不配平；卡册 `57` 张；字符串 `43` 次 vs 卡 `42` 张** |
| **视频/图像分发层促销** | `Runway` / `Runware` | **`Runway` 同抓次两次 `1,318,290` / `1,509,644`（差 `191,354`、不稳）；`Runware` `880,106`（`−1,625`）、`462 priced models`、`pruna` `17`** | **只写「第二份读到」、不写活动恢复（避坑 `472`）；分发层页** |
| **阿里 HappyWan 免费段** | `fal.ai/happy-wan` | **`2` 段第 `18` 次复核仍在；`250` 段领取日 `12/21` 已过第 `4` 天（文案未撤）；页 `533,474`（`+746`、可见文本 diff 为空）** | **`5` 折不是免费；仅 `480p`；额度不结转** |
| **查一次性限时表 / 已过期清单** | 本期 `4.1`（`76` 行） | **`Qoder` 到期第 `12` 天（`.com` `304,193` / `.cn` `294,989`）；`12/31` 距今 `6` 天；`Skydive` `1/3` 距今 `9` 天；`Hy4.1 flash` · `WorkBuddy` 限免 `1/31` 距今 `37` 天** | **带小时短语保留上期小时位、只进天数；`Devin pricing 404` 第 `15` 期；`fal` 领取日 `12/21` 已过仍在 `4.1`** |

---

"""

CH8 = """## 八、本期信源体系更新

**① 本期主抓（窗口 `12/24 18:40 → 12/25 12:20`）：** `openrouter.ai/api/v1/models` 全量 `489` ＋ 四切片（`?max_price=0` 同抓次取两次，`md5` 同值）＋ `q=glm-5.4` / `q=minimax-m4` 等单查；`hf-mirror.com` 的 `27` 单位详情 ＋ `zai-org/GLM-5.4` 详情、`?author=zai`（`25`）、`?search=GLM-5.4`（`40`）、社区 `GGUF`（`13`）＋ `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-{GGUF,NVFP4,BF16}` 三仓补抓详情 ＋ `?author=` 列表（`meta-models` / `PrimeIntellect` / `nex-agi` / `baidu` / `nvidia` / `tencent` / `mistralai` / `tmlab` / `qwen` / `deepseek` / `moonshot` / `minimax` / `xingchen` / `phanes`）＋ `?search=Qwen4-35B-A3B-GGUF&limit=200`；`aihot.news/free-tokens`（`195,098`）＋ 首页（`250,440`）；`freellm.net`（`153,222`）；`runway.com/pricing`（`1,318,290`，同抓次第二次 `1,509,644`）；`runware.ai/pricing`（`880,106`）；`fal.ai/happy-wan`（`533,474`）；`opencode.ai/docs/zen`（`135,702`）；`docs.qoder.com/zh/events/minimax-m4-discount` / `docs.qoder.cn/events/minimax-m4-discount`（`304,193` / `294,989`）；`antigravity.google/pricing`（`344,110`）＋ `antigravity.google/`（`000`）；`openai.com/index/introducing-gpt-6-3-astra/`（`583,913`）＋ `openai.com/pricing`（`864,664`）；`docs.devin.ai/desktop/models`（`746,611`）；`autoclaw.zhipuai.cn/blog/news`（`72,494`）；`www.minimaxi.com/pricing`（`289,188`）；`deepseek.com` 价目与新闻页（未再变）；`OpenAI` `Skydive` 产品页（`430,569`）＋ 帮助中心 `Using Skydive on Mac and Windows`（`115,442`）＋ `Skydive holiday promo`（`75,581`）；`anthropic.com/pricing`（`1,490,893`）＋ `anthropic.com/news/claude-opus-5-6`（`554,476`）＋ 新闻列表（`349,867`）；`moonshot.html`（`367,871`）＋ `kimi.com` 博客列表（`296,816`）＋ 首页（`79,791`）；`volcengine` 方舟模型列表 `volcengine.html` / `volcengine_free.html`（均 `1,997,461`，不再截断）；`bailian_models`（`150,147`）、`kling`（`127,555`）、`hf_papers`（`271,478`，恢复 `200`）、`trae_pricing`（`87,123`，恢复完整）；`IT之家` / `量子位`（`qbitai` `67,615`）等媒体索引页。

**② 端点清单：** 本期 **`233` 个端点**（`109` 期同为 `233`，端点清单未增删）：按 URL 分组 **`or` `20`**（`18` 个 `or_` 前缀 ＋ `free_models_json.json` / `openrouter_prompt0.json` 两个 OpenRouter JSON）/ **`hf` `77`** / **站点 `136`**（`108` 期写的「`or` `18` / 站点 `138`」是按文件名前缀计，见 `109` 期第五章第 `3` 条）。`233` 行 ＝ `231` 个唯一文件名 ＋ `mistral_news.html` / `xai_news.html` 各重复 `1` 条。

**③ 本期 `000` / 缺口（`20` 个 `0` 字节文件 / `22` 行，全在站点侧；`HF` `0` 个）：** 站点 `20` 个文件 ＝ `aa_home`、`ag_home`、`cognition_blog`、`deepmind_blog`、`grok_pricing`、`hn_front`、`lmarena`、`meta_ai_blog`、`meta_blog`、`mistral_news`（`×2`）、`mistral_news2`、`openai_chatgpt_pricing`（`301`）、`papers_hf`、`perplexity_blog`、`runway_news`（`×2`）、`runway_news2`、`runway_news3`、`windsurf_pricing`（`×2`）、`xai_news`（`×2`）。其中 `000` 状态 `21` 次 / `19` 个文件（`mistral_news` 与 `xai_news` 各重复 `1` 次）、`301` `1` 个（`openai_chatgpt_pricing`）。**本期恢复 `200` 一个**：`hf_papers`（`59,648 → 271,478`）；**本期新归零一个**：`deepmind_blog`（`192,471 → 0`）；**`leiphone` 由 `404`（`1,289`）变 `502`（`3,976`）**；`trae_pricing` 由 `4,427`（不完整）恢复 `87,123`；`ag_home` 仍 `000`（连续第 `2` 期）；`devin_pricing` 与 `devin_changelog` 仍 `404`。**长期缺口**：`lmarena`（第 `41` 期）、`grok.com/pricing`（第 `29` 期）、`aa`（第 `8` 期）。

**④ `404` / `403` / `412` / `502` / `301`：** `404` ＝ `autoclaw_m11w5`–`m11w9`（各 `19,028` 字节）、`devin_changelog`（`581,942`）、`devin_pricing`（`504,309`）、`gh_touchanything`（`132`）、`ithome_ai`（`2,192`）、`qoder_events`（`118,851`）；`403` ＝ `geekpark`（`110`）、`ms_ai_blog`（`5,210`）、`producthunt_ai`（`5,284`）；`412` ＝ `caict`（`2,463`）；`502` ＝ `leiphone`（`3,976`）；`301` ＝ `openai_chatgpt_pricing`（`0` 字节）。

**⑤ 新信源抽样（用户 `T0–T4` 清单）：** 本期未扩大抽样，沿用 `098` 的 `27` 个抽样结论（`11` 个 `200`、`16` 个 `000`/`403`/`404`）；`aihot.news` 主站可读；本期新读的页面：`zai-org/GLM-5.4` 详情与 `?author=zai` / `?search=GLM-5.4`、社区 `GGUF` 列表；`nvidia` `Dory2.0-4B` 三仓详情；`volcengine.html` 与 `volcengine_free.html` 同字节双份；`openai` / `anthropic` / `moonshot` / `minimax` 各跟踪页；`bailian_models`、`kling`、`hf_papers`、`trae_pricing`。

---

"""

CH9 = """## 九、来源与核查说明

**本期一手来源（按引用顺序）**：`openrouter.ai/api/v1/models`（全量 `489` 与 `max_price=0` / `:free` / `:batch` / `:tee` 四个子集，`id` 已落盘，`max_price=0` 同抓次取两次 `md5` 同值）；`hf-mirror.com/api/models/` 的 `27` 个跟踪单位与 `zai-org/GLM-5.4`、`nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-{GGUF,NVFP4,BF16}`、`tencent/Hy4.1-flash` 与 `-INT4`、`meta-models/Muse-Glimmer-1.5-30B`、`PrimeIntellect/INTELLECT-4` 与 `-BF16`、`nex-agi/Nex-IC` 与 `-Flash`、`nvidia/Nemotron-Labs-Cascade-3-30B-A3B`、`mistralai/NemoChonk-Nano-95B-A7B-Preview` 与 `-Flash-422B-A24B-Preview`、`google/embeddinggemma-biomed` 三仓、`deepseek-ai/DeepSeek-V4.1-Flash-1214`、`perplexity-ai/hydra-1-flash`、`PHANES-AI/TouchAnything-v2`、`PHANES-AI/TouchWAM-Pretrain`、`tencent/LIVoice-Simul-4B`、`XingChen-AGI/Xing-VL2.0-Decision-20261215`、`PhaiModelLab/Phai-M1`、`meituan-longcat/LongCat-2.5` 与 `-2.0`、`thinkingmachines/Inkling-2-Mini-Base`，以及 `?author=` 列表与 `?search=Qwen4-35B-A3B-GGUF&limit=200`；`aihot.news/free-tokens`（`195,098`）＋ 首页（`250,440`）；`freellm.net`（`153,222`）；`runway.com/pricing`（`1,318,290` / 同抓次 `1,509,644`）；`runware.ai/pricing`（`880,106`）；`fal.ai/happy-wan`（`533,474`）；`opencode.ai/docs/zen`（`135,702`）；`docs.qoder.com/zh/events/minimax-m4-discount` / `docs.qoder.cn/events/minimax-m4-discount`（`304,193` / `294,989`）；`antigravity.google/pricing`（`344,110`）；`openai.com/index/introducing-gpt-6-3-astra/`（`583,913`）＋ `openai.com/pricing`（`864,664`）；`docs.devin.ai/desktop/models`（`746,611`）；`autoclaw.zhipuai.cn/blog/news`（`72,494`）；`www.minimaxi.com/pricing`（`289,188`）；`deepseek.com` 价目与新闻页；`OpenAI` `Skydive` 产品页（`430,569`）＋ 帮助中心（`115,442`）＋ `Skydive holiday promo`（`75,581`）；`anthropic.com/pricing`（`1,490,893`）＋ `anthropic.com/news/claude-opus-5-6`（`554,476`）＋ 新闻列表（`349,867`）；`volcengine.com` 方舟模型列表双份（均 `1,997,461`）；`moonshot.html`（`367,871`）＋ `kimi.com` 博客列表（`296,816`）＋ 首页（`79,791`）。

**二手/聚合来源（已标注）**：`AIHOT`（羊毛页、首页，只作线索与转引）；`freellm.net`（第三方名录）；`IT之家` / `量子位` / `TechCrunch` / `The Verge` 等媒体索引（只作线索）；`WorkBuddy` 限免与 `Hy4.1 flash` 规格仍为 `IT之家` `12/24` 两条转述（媒体口径、未见官方页）；外部检索到的第三方讨论**未落盘、未直抓，本期不据此改写一手数字**。

**核查纪律**：① 每个数字都来自当次抓取的原文，**不做跨期相加、不做跨名单相减**；② `HF` 读数来自镜像（`huggingface.co` 本机 `000`，本期 `77` 端点全 `200`）；③ `downloads` 为近 `30` 天口径、**可负增长、可整批刷新、首日 `0` 不代表没人要**；④ 聚合器**只作方向证据，不作官方口径**；⑤ **页字节一律 `wc -c`、同抓次配对**；⑥ **「公告日」「仓的 `createdAt`」「上架日」三件事分开写**；⑦ **没取到的页写「未复核」，不写「没变化」**；⑧ **半截响应整次作废**；⑨ **`pricing` 字典变动先拆「数字变动 / 仅删字段」；非价格字段再单列；`~` 别名与主行分列计数**（避坑 `459`）；⑩ **平台价与官方价分列**；⑪ **开源权重与免费 API 分四层核**；⑫ **同字节看 `md5`，同 `md5` 才写逐字节未变**；⑬ **`?author=` 列表与详情冲突以详情为准，并把接口名写出来**（`107` 期纠错第 `3` 条）；⑭ **免费池每期做集合 `in` / `out`**（避坑 `463`）；⑮ **`:batch` / `:tee` / `:free` / `~` 先归一化到主线再数模型**（避坑 `464`）；⑯ **同抓次两次字节不同 → 只写「第几份读到」**（避坑 `467` / `472`）；⑰ **`200` 不等于完整、截断份不进计数**（避坑 `468`）；⑱ **`expiration_date` 能加能删、不当截止日、不反推移除原因**（避坑 `469` / `471`）；⑲ **权威仓 / API 目录 / 下游平台三处分开写、不互证「免费」**（避坑 `473`）。

**已知限制**：① `Hy4.1 flash` 的模型规格、定价与 `WorkBuddy` 限免仍只读到 `IT之家` 两条转述（`12/24 12:49` / `14:44`），**未取到腾讯混元官方页正文、未取到 `WorkBuddy` 官方页**；② `HF` 两仓 `license: other` → `tencent-hy-license` 未读 `LICENSE` 原文；③ `Runway` 同抓次两次抓取字节不同（`1,318,290` / `1,509,644`，差 `191,354`），第二份读到两条已过期 `expiresAt` 的横幅；④ `volcengine.html` 与 `volcengine_free.html` 本期均 `1,997,461`；⑤ `GLM-5.4` 的 `license: other` 未读 `LICENSE` 原文，`quantization_config.modules_to_not_convert` `893` 项未逐项核；⑥ `GLM-5.4` 的 `?author=zai` 列表 `likes 790` 与详情 `797` 差 `7`，以详情为准；⑦ `Dory2.0-4B` 三仓 `likes` 列表与详情差（`260`/`285`、`43`/`47`、`188`/`210`），以详情为准；⑧ `Cascade 3` `likes` 详情 `1,040` vs 列表 `1,018`；⑨ `Devin` `pricing` / `changelog` 均 `404`，仍不可作条款依据；⑩ 社区 `GLM-5.4` `GGUF` `13` 条中窗口内新建 `6` 仓未逐一读卡；⑪ 带小时的倒计时**保留上期小时位、只进天数**，不足一天的部分未逐行重算；⑫ `Skydive` 两页 `Updated` 相对时间为渲染值、未作条款证据；⑬ `huggingface.co` 本机仍 `000`、`HF` 全部走 `hf-mirror.com`；⑭ `ag_home` 仍 `000`、`deepmind_blog` 本期新归零（`192,471 → 0`）。

---

"""

FOOT = """### ④ 本期第四章脚注

**① 三态分布（按 `CSV` 逐行实算；`CSV` 本期已重跑，`@@TOTAL@@` 条与表体一致）**：

- **【A】已过期但状态仍非收口态：`@@A@@` 条（`109` 期 `45`，`@@D_A@@`）** —— 桶内最老的仍是 `腾讯老混元` 停服（`09-30`，**已过 `86` 天**，`Q04` 连续第 `80` 期未决）；`豆包工作 30 天订阅`（`10-17`，已过 `69` 天）、`腾讯智能体平台元器`（`10-29`，已过 `57` 天）；`fal HappyWan` 领取日 `12/21` 已过、行仍 `🟢` 生效中（页未撤、文案未改）；最年轻的仍是 `杭州全城 Coding`（`12-09`，已过 `16` 天）。**本期 A 桶无进出。**
- **【B】14 天内到期：`@@B@@` 条（`109` 期 `9`，`@@D_B@@`）** —— 六条 `12/31`（`Gemini 3.8 Flash`、`Moonshot K2`、`腾讯云 TokenHub`、`微信小程序`、`Hy4 flash` 工作台限免、`七牛云 Conatus`）＋ `Runway` 企业版（`1/1`，距今 `7` 天）＋ `OpenAI Skydive` 假期促销（`1/3`，距今 `9` 天）＋ `Anthropic` 假期用量翻倍（`1/4 08:00` 北京，距今 `10` 天）。**`12/31` 距今 `6` 天。**
- **【C】已结束：`@@C@@` 条（`109` 期 `9`，`@@D_C@@`）** —— `Qoder MiniMax M4`、`电信星辰 MaaS`、`Cognition Devin` 试用档、`MiniMax H3-Image` 旧版仍在；**本期 C 桶无进出**。
- **【D】无截止日：`@@D@@` 条（`109` 期 `232`，`@@D_D@@`）** —— `4.2` 补入 `1` 行（`79 → 80`：智谱 `zai-org/GLM-5.4` 开放权重）；无旧名归并。
- **【E】窗口外（>14 天）：`@@E@@` 条（`109` 期 `2`，`@@D_E@@`）** —— `腾讯混元` `Hy4.1 flash` · `WorkBuddy` 限时免费（`1/31`，距今 `37` 天）＋ `火山引擎` `Seedance 2.6 flash` 限时 `8` 折（`1/14`，距今 `20` 天）。
  **对账：`A@@A@@ + B@@B@@ + C@@C@@ + D@@D@@ + E@@E@@ = @@TOTAL@@`。** ✅ **`CSV` 按 `110` 表体重建，`@@TOTAL@@` 条与表体一致**；**`@@TOTAL@@ = 4.1 的 76 + 4.2 的 80 + 总账并入的 142`**；**`297 → @@TOTAL@@`（`4.1` 补入 `0`、`4.2` 补入 `1`，无删行）**。

**② 色标与状态双口径（按 `CSV` 实算，共 `@@TOTAL@@`）**：

- **色标（状态列行首）**：🟢`@@GREEN@@`（`109` 期 `222`，`@@GDIFF_P1@@`）/ 🟡`@@YELLOW@@` / ⚠`@@WARN@@` / 🟠`@@ORANGE@@` / ⚪`@@WHITE@@` / 🔴`@@RED@@` / 空`@@EMPTY@@` ＝ **`@@TOTAL@@`**
- **`classify()`（状态列语义）**：`live @@LIVE@@`（`109` 期 `221`，`@@LDIF_P1@@`）/ `pending @@PENDING@@` / `unclear @@UNCLEAR@@` / `switch @@SWITCH@@` / `over @@OVER@@` / `crit @@CRIT@@` ＝ **`@@TOTAL@@`**

**本期净变化：`live +1`、`🟢 +1`（`4.2` 补入 `1` 行，新增 `🟢` 生效中）；其余状态与色标全部不动。`0` 归档 / `0` 改期 / `1` 补入 / `0` 移出。**

**⚠️ `🟢` 与 `live` 差 `@@GDIFF@@`，第 `23` 期仍在 —— 结构性差额，不是错误。** 差额出在 `OpenCode DeepSeek V4.1 Flash` 那一行（状态列同时含「口径」与「存疑」，`classify()` 先命中 `unclear`，色标却是 `🟢`）。**处置：差额每期实跑、不当常数、不追改历史。**

**③ 逐行 diff（按行名对齐）**：

- **`4.1` 共 `76` 行（`76 → 76`，补入 `0` 行）**：**实质改写 `@@S41_SUB@@` 行**；**仅换数字 `@@S41_NUM@@` 行**（天数 `±1`、期数推进等）；**一字未动 `@@S41_SAME@@` 行**。**口径：带小时的短语保留上期小时位，只进天数**（第九章已知限制第 `11` 条）。
- **`4.2` 共 `80` 行（`79 → 80`，补入 `1` 行）**：**实质改写 `@@S42_SUB@@` 行**、**补入 `1` 行**（智谱 `zai-org/GLM-5.4` 开放权重，表末）；**仅换数字 `@@S42_NUM@@` 行**；**一字未动 `@@S42_SAME@@` 行**。
- **`0` 归档 / `0` 改期 / `1` 补入 / `0` 移出**：**`4.1` `76 → 76`、`4.2` `79 → 80` → 总账 `221 → 222`、`CSV` `297 → 298`**。`OpenRouter` 免费档行读数 `489/17/14/18`（`109` 期 `490/17/14/18`）。

**④ `111` 期强制动作（`12` 条）**

1. **`inkling-small` 出池后第 `1` 期**：全量 `489` 是否再动、进 / 出各几条；同门 `inkling-2-mini` / `inkling-2-small` / `inkling-small:batch` 是否跟着下线；五格（`17`/`14`/`18`/`94`/`21`）是否仍全平；`:free 14` 与零价 `18` 是否仍逐条不变。
2. **同抓次 `11` 行变动第 `1` 期**：`glm-5.3` 输入 `$0.45` / 输出 `$2` / 缓存 `$0` 是否回落或再涨；`1214` `$0.01` / `$0.12` / `$0.09`、`1214:batch` `$0.025` / `$0.15`；`gemma-4-31b-it` `$0.069` / `$0.115` / 缓存 `$0.034` 是否站稳；`gemma-4-26b-a4b-it` 三项 `−15.0%`；`kimi-k3:tee` `$2.3` / `$12`；`fugu-max` `web_search $0.007`；`ergo-1.0:batch`、`deepseek-v4-pro` 是否再动。
3. **`glm-5.4` 在 `OpenRouter` / `Devin` / `AIHOT` 第 `1` 期**：`z-ai/glm-5.4` `$1.4`/`$4.4`、缓存 `$0.26`、`1M`、`943,718` 是否变；`Devin` `GLM-5.4` High/Low/Max 是否保留、`credit_multiplier` 是否改；`AIHOT` `GLM-5.4` `16` 处是否续增；HF `GLM-5.4` `4,275`/`797` 是否起量；`?search=GLM-5.4` 是否破 `40`。
4. **`GLM-5.4` 权重仓第 `2` 期**：`BF16` `1,887` / `FP8` `449` / 主仓 `4,275` / `797` 走势；`?author=zai` `25` 条是否增；`?search=GLM-5.4` 社区 `GGUF` 是否破 `13`；是否出现官方量化仓；`license: other` 是否释明。
5. **`HF` 回补第 `14` 期**：`27` 单位 `+59,734` 后是否续涨；`MiniCPM5-GGUF` `+27,810`、`Qwen4-35B-A3B` `+19,901` 是否续涨；`Inkling-2-Mini` `−13,491` 是否续跌；`Hy4` 全族 `54,231`（`+757`）方向；`likes` `7` 跌是否扩。
6. **`Qwen4` 的 `GGUF`**：`136,968,432` 是否续涨；`unsloth` `43,338,531` 是否续涨、倍数 `83.96×`；`200` 条集合是否仍 `20` 进 `20` 出；主仓 `516,189` 与 `-FP8` `492,676`、主仓 `likes` 两口径差 `54`。
7. **`Dory2.0-4B` 第 `4` 期**：三仓详情 `26,381`/`285`、`951`/`47`、`1,970`/`210` 是否动；`?author=nvidia` 列表与详情 `likes` 差是否收敛；`OpenRouter` 是否出现 `id`。
8. **`Hy4.1 flash` 第 `3` 天**：`HF` 两仓 `167`/`308` 与 `145`/`31` 是否起量；`?author=tencent` 列表 `280` 是否追上详情；`OpenRouter` 是否仍 `$0.035`/`$0.1405`；`WorkBuddy` 限免官方页是否出现；`OpenCode` 展示名是否再改。
9. **`AIHOT` `57` / `¥808` 第 `1` 期**：`¥808` 是否再减或回升；`Offer` 是否再有折算微调；核实日是否整批转 `12/26`；`12/31` 六张到期卡是否开始撤；`GLM-5.4` `16` 处是否续增；首页是否续涨。
10. **`freellm.net` `523/305/31/445`**：四格方向是否续分化；`Providers 31` 是否破；页 `153,222` 是否续变。
11. **`Runway` / `Runware` / `fal` / `OpenCode` / `Qoder`**：`Runway` 两次 `1,318,290` / `1,509,644` 差 `191,354` → 下期是否恢复单值、`promoBanners` 是否仍只在第二份出现、`Kling` `7 → 21` 是否再变；`Runware` `462` 是否再涨；`fal` `12/21` 已过第 `5` 天、`2` 段第 `19` 次复核、页 `533,474`；`OpenCode` `135,702` 同字节同 `md5` 是否打破、`10` 个 `id` 是否仍不变；`Qoder` 到期第 `13` 天 `.com` `304,193` / `.cn` `294,989` 是否摘页。
12. **`Antigravity` / `ag_home` / `Astra` / `Devin` / `MiniMax` / `AutoClaw` / `Skydive` / 火山 + 长期缺口**：`/pricing` 第 `12` 期 `200`、`344,110`、免费档是否仍 `2` 个、配额是否出现数字（第 `33` 期）；`ag_home` 是否恢复 `200`；`Astra` 第 `15` 天 `Free` 是否出现；`Devin` `746,611` 与 `pricing 404` 第 `16` 期；`MiniMax M4` 第 `22` 天、第三方 `5,842` 是否再涨；`AutoClaw` `M11W8` 第 `12` 天 / `M11W9` 第 `10` 天；`Skydive` 第 `7` 天；`Seedance 2.6 flash` `8` 折第 `3` 天（个人 `1/14`、企业 `1/31`）；`volcengine.html` 完整双份是否保持；长期缺口 `lmarena`（第 `42` 期）/ `grok`（第 `30` 期）/ `aa`（第 `9` 期）/ `0` 字节文件 `20` 个重数。

---

"""

