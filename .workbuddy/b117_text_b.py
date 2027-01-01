# -*- coding: utf-8 -*-
"""117 期正文后部：CH5 / CH6 / CH7 / CH8 / CH9 / FOOT。"""

CH5 = """## 五、本期纠错清单（对 116 期）

1. **`116` 期写 `inclusionAI/Ling-3.3-flash`「`license` 字段为空」，漏了卡头与 `tags` 的 `MIT`。** 回查 `116` 期 `CH1` 第 `3` 节与 `CH9` 已知限制第 `④` 条均写「`license` 字段为空」；本期按同一接口实读：顶层 `license` 为 `空`，但**`tags` 含 `license:mit`、`cardData.license` 为 `mit`**（`pipeline_tag image-text-to-text`、`language ['en','zh']`）。**处置：`117` 期改口径为「顶层 `license` 字段为 `空`、`tags` 与 `cardData` 标 `MIT`」，不再写「为空」；`4.2` 行与 `CH3` 同步（避坑 `067` 口径：`license: other` 必读原文、其余 `license:*` 看 `tags` / `cardData`）。**
2. **`116` 期称 `glm54.html` / `zhipu_models.html`「本期未在抓取清单（沿用 `115` 期读数）」，实际两份都在清单内并被抓到。** `fetch116.sh` 第 `164` 行即 `glm54.html|https://docs.bigmodel.cn/cn/guide/start/model-overview`，`tmp_116_s/` 下 `glm54.html` / `zhipu_models.html` 均为 `239,286` 字节、`md5 c01c2232`（与 `115` 期同值所以读数没变、但确已抓取）；本期两份 `239,286` 字节同长、`md5 e0e957f9`。**处置：`117` 期 `CH3` 改写成「本期在抓取清单内、已重取」，并提醒「同值不等于没抓」；判「是否在清单」直接 `grep` 当次 `fetchNNN.sh`、不凭 `md5` 同值推断。**

---

"""

CH6 = """## 六、避坑提示（本期补入 4 条：499–502）

- **`499` `expiration_date` 由空变有是「新增未来到期日」，不是「本期到期下架」—— 先看日期落在哪一档。** 本期 `OpenRouter` 全量 `expiration_date` `19 → 24`（`+5`），五条全是 `openai/gpt-5.1`、`gpt-5.1:batch`、`gpt-5.3-codex`、`gpt-5.4-nano`、`gpt-5.4-nano:batch` 由 `空 → 2027-04-01`；本期真实到期摘除 `0` 条（无 `OUT`），全量净增 `1` 来自新增 `z-ai/glm-5.4:tee`。**判据：① `expiration_date` 计数变化拆「新增（`空 → 日期`）/ 摘除（日期到点下架）/ 改期」三栏；② 新增日期落在 `>14` 天窗口之外时，不进「近期到期」清单；③ 净增 / 净减要能由 `IN` / `OUT` 对平（`488 + 1 = 489`）**（接避坑 `487` / `464`）。
- **`500` 付费条目被删、涨价承诺兑现，不等于「免费池缩水」—— 先比 `-free` 集合再谈字节。** 本期 `opencode_zen.html` `137,198 → 136,055`（`−1,143`）：删 `GLM 5.3 Fast` / `Kimi K3.1 Pro Fast` 两条付费 fast 条目、删 `Prices double on January 1, 2027.` 并把价按承诺翻倍（`$0.50 / $9.00 → $1.00 / $18.00`、`$0.50 / $6.00 → $1.00 / $12.00`）、删到期的 Gemini Flash `50% off` 说明；**唯一 `-free` id `11` 条逐条不变**（`crux-alpha-free` 仍在）。**判据：① 页面缩水先抽 `-free` id 集合做 diff；② 付费行删除 / 折扣到期 / 涨价兑现三类归「付费变化」；③ 结论写「免费池零变动、付费区缩水」**（接避坑 `497` / `490`）。
- **`501` 同域同 URL 两份页，一份回来是半截 / 异形载荷时只认完整份，不拿 `去标签文本变长` 当增量。** 本期 `runway_pricing2.html` `1,510,550 → 1,016,624`（`−493,926`、`md5 a639080d`），去标签可见文本 `9,450 → 31,918` 且含 `self.__next_f.push` —— 与第一份 `1,510,550` 完整件不是同一形态；此类情况写「只按完整份记、两份不互校」。同类：`hf_papers` `675,666 → 194,163`、`swebench` `2,451,008 → 97,569`（均为截断响应，不作改版依据）。**判据：① 同域第二份字节骤降先查结尾是否到 `</html>`；② 去标签文本反而变长先搜 `__next_f` / 脚本载荷；③ 两份不能互校时只报一份并在表体注明**（接避坑 `468` / `489` / `492`）。
- **`502` 换期促销要连「已领过是否再给」「使用截止」一起抄；旧横幅撤下 ≠ 活动取消。** 本期 `fal_happywan.html` `324,113 → 314,888`：`Launch offer` `2 → 0` / `Dec 31` `2 → 0`，新句 `New Year offer: everyone on a plan by Jan 7, 11:59pm PT gets its free generations once. Free generations you got in December aren't added again. Use them by Jan 31.`，同批 `Meta Muse Video 2 is 50% off Until Jan 1` 横幅删；`Jan 7` 是领取窗口、`Jan 31` 是使用截止、`aren't added again` 排除已领用户。**判据：① 促销换期先抓「资格句 + 截止句 + 排除句」三句；② 旧横幅撤下只记「撤下」，不写「活动结束」；③ 新条款有两段截止（领取 / 使用）时分行写清**（接避坑 `496` / `501`）。

---

"""

CH7 = """## 七、按任务选型速查（延续 116 期 · 本期改 `23` 行）

| 你想要 | 选这个 | 本期变化 | 边界 |
| --- | --- | --- | --- |
| **零成本调 API、要免费池** | `OpenRouter` `:free` 池 | **全量 `488 → 489`（进 `1` / 出 `0`）；新增 `z-ai/glm-5.4:tee`（`:tee 27 → 28`）；`:free 14` 与零价 `18` 逐条不变（`zero diff` / `free diff` 均空）** | **`max_price=0 17` 含 `lyria` 三条；`prompt=0 18` 还含 `openrouter/free`；`:tee` 与主行不相加；`expiration_date 19 → 24`（5 条 `gpt-5.x` 新增 `2027-04-01`）、`is_open_weight 199 → 200`、`is_moderated 143 → 144`** |
| **想用混元新 Flash、要免费额度** | `腾讯混元 Hy4.1 flash` · `WorkBuddy` | **限免至 `2027-01-31`（媒体口径；按 `1/1` 口径距今 `30` 天）；第 `10` 天；两仓 `12,120` / `763` 与 `5,671` / `68`（合计 `17,791` / `831`）** | **产品内限免、不是 API 免费；未取到 `WorkBuddy` 官方页；`IT之家` `12/24` 两稿为唯一口径** |
| **想调 `Hy4.1 flash` API** | `openrouter.ai` 的 `tencent/hy4.1-flash` | **本期不在变动表：主行 `$0.035` / `$0.1405` / `$0.0015` 未动；`:tee` 三项仍停在 `$0.60` / `$2.40` / `$0.06`** | **`:tee` 是可信执行环境变体、不与主行相加** |
| **便宜调 DeepSeek 新 Flash** | `openrouter.ai` 的 `1214` / `1214:batch` | **本期不在变动表：`1214` 维持 `$0.15` / `$0.60` / `$0.003` + `6` 段 `overrides`；`1214:batch` 维持 `$0.05` / `$0.15` / `$0`、上限 `384,000`** | **`deepseek/deepseek-v4.1-flash` 是另一条 `id`、本期输入 `+160.0%` / 输出 `+145.8%` / 缓存 `−91.7%`，别把两条混读** |
| **要最便宜的开源 Flash API** | `qwen/qwen4-35b-a3b`（OpenRouter） | **本期不在变动表：维持 `$0.02` / `$0.15`、`context 500,000`（上期两项回退后站稳）** | **上期已把 `+200.0%` / `+140.0%` 整组撤回；缓存字段仍无** |
| **用 Gemini Flash 便宜档** | `google/gemini-3.6/3.7/3.8-flash`（含 `:batch`） | **六行八字段全 `+100.0%`：`3.6` / `3.7` 输入 `$0.75 → $1.5`、输出 `$3.75 → $7.5`；`3.8` 输入 `$0.825 → $1.65`、输出 `$4.125 → $8.25`** | **`gemma-4-*:free` 不在调价范围；`:batch` 价为其半** |
| **要降价的开源推理模型** | `openai/gpt-oss-safeguard-20b` | **输入 `$0.17 → $0.07`（`−58.8%`）/ 输出 `$0.36 → $0.2`（`−44.4%`）/ 删缓存 `$0.09`；上限 `65,536 → 117,964`、`is_moderated False → True`** | **降价同时转审核并删缓存字段；`gpt-oss-120b:batch` / `20b:batch` 本期未动** |
| **要整数级略降的 Qwen 文本档** | `qwen/qwen3.5-27b` / `qwen/qwen3.6-27b` | **`3.5` 输入 `−25.0%` / 输出 `−40.0%`；`3.6` 输入 `−28.9%` / 删缓存** | **`3.5` 上限 `81,920 → 65,536`、`3.6` `32,768 → 81,920`（一降一升）** |
| **30B 开源多模态、单卡本地跑** | `meta-models/Muse-Glimmer-1.5-30B` | **`115,570`（`+8,917`）/ `2,617` 赞（`+27`，详情与列表同值）；`GGUF` `2,640,274`（`+168,606`）/ `649`；`NVFP4` `48,823` / `598`** | **`Apache-2.0`；`OpenRouter` 本期未动** |
| **新开源、要 `:free` 同日可调** | `prime-intellect/intellect-4` / `:free` | **`6,305`（`+392`）/ `412` 赞（`+3`）；`INTELLECT-4-BF16` `1,122`（`+50`）/ `11`（`0`）；`:free` `$0`/`$0` 不变** | **`MIT`；`:free` 仍在 `:free 14` 池；`lastModified 12/24 13:24Z` 未变** |
| **半导体 IC 设计 agent** | `nex-agi/Nex-IC` | **`897`（`+61`）/ `12` 赞（`0`）；`$0.60`/`$2.40` 不变；同族 `Nex-IC-Flash` `323`（`+19`）/ `9`（`0`）** | **`MIT`；约 `749B`；`Nex-IC-Flash` 为 `license: other`** |
| **NVIDIA 新 MoE 开源** | `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` | **`29,808`（`+2,553`）/ `1,468` 赞（`+19`，详情与列表同值）；`OpenRouter` `489` 条仍无 id** | **`openmdw-1.1` 须读原文；`created 12/18 05:31Z`、`40` 文件** |
| **NVIDIA 4B 级小模型** | `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B` | **第 `11` 期：`GGUF 227,064`/`756`、`NVFP4 5,519`/`203`、`BF16 14,275`/`477`、`NVFP4-GGUF` 仅列表 `4,064`/`14`；三仓 `246,858`/`1,436`（`+23,244`/`+45`）、四仓 `250,922`/`1,450`（`+25,239`/`+48`）** | **`license: other`；`NVFP4-GGUF` 详情本抓次未单取；四仓 `lastModified` 均早于窗口** |
| **要便宜的开源 `:free` 国产档** | `z-ai/glm-5.3:free` | **仍在 `:free 14` 池内，`$0`/`$0`；主线 `z-ai/glm-5.4` 主行 `$1.4`/`$4.4` 未动，新增 `z-ai/glm-5.4:tee` 同价同上下文 `262,144`；`~z-ai/glm-latest:tee` 三项 `−22.2%`~`−42.2%`** | **`glm-5.4` 三仓 `66,023`/`1,717`（第 `9` 天）；`:tee` 行与主行不相加** |
| **监控平台侧价格 / 字段变动** | `OpenRouter` 全量 `pricing` | **`12` 行变动（全数字）、`12` 处非价格字段；Gemini Flash 六行全字段 `+100.0%`、`deepseek-v4.1-flash` `+160.0%`/`+145.8%`、三条下调；`expiration_date 19 → 24`** | **`is_open_weight 199 → 200`、`is_moderated 143 → 144`、`alias 29`；新增 5 条 `gpt-5.x` 到期日 `2027-04-01`（未来、非本期到期）** |
| **一键跑 `Qwen4`（`4-bit`）** | `unsloth/Qwen4-35B-A3B-GGUF` | **`52,172,787`（`+1,557,499`）/ `5,480` 赞（`+86`）；`GGUF` 合计 `169,523,239`（`+4,469,943`、进 `17` / 出 `17` / 留 `183`）；`81.53×`** | **`limit=200` 是下界；留榜 `common_delta 4,847,495`；官方主仓 `639,930`** |
| **搬官方权重、要可审计** | `Qwen/Qwen4-35B-A3B` | **`639,930`（`+19,724`）/ `12,725` 赞（`+124`）；`-FP8` `576,390`（`+11,794`）/ `1,193`（`+1`）** | **`downloads` 近 `30` 天口径；`?author=Qwen` 列表 `12,660` 较详情滞后 `65`，以详情为准** |
| **医疗影像/文本离线检索** | `google/embeddinggemma-biomed` | **第 `16` 天 `2,975`（`+72`）/ `506` 赞（`+2`）；`GGUF` 仓 `4,659`（`+117`）/ `4`（`0`）；`litert-lm` `74`/`4` 未动** | **`HAI-DEF Terms`（`license: other`）；分数官方自报** |
| **最强国产旗舰、但只能调 API** | **MiniMax `M4` / `H3-Image`** | **`MiniMax-M4` 官方仓仍无；`www.minimaxi.com/pricing` `289,188` 同字节、`md5 1d251ba2`、文本零 diff、第二版第 `45` 天无日期；`MiniMax-H3-Image` 列表 `1,175,350`（`+20,862`）/ `1,726`（`+3`）** | **第三方仓是社区蒸馏；`?author=MiniMaxAI` 仍 `24` 仓** |
| **要一个 `$0` 的浏览器 agent 额度** | `Google Antigravity` 个人免费档 | **`/pricing` `310,376` 同字节、可见文本零 diff（`md5 e80686b5`）；`ag_home` `245,956` 同字节、零 diff（`md5 485b4e4b`）** | **Pro `$19.99`、Ultra `From $99.99`；周配额仍无数字（第 `40` 期）** |
| **要一个「替你在电脑上点」的免费时长** | `OpenAI Skydive` 假期促销 | **`ChatGPT Plus`（EEA / 英国 / 瑞士除外）或 `Business` 标准席每周 `60` 分钟 `Default` 速度免费，到 `2027-01-02 10:00 PT`（第 `14` 天、距今 `2` 天）** | **自动灰度、无需报名；帮助页 / 促销页可见 diff 仅 `14 hours ago` / `13 hours ago → yesterday`** |
| **写代码、要平台内免费模型** | `OpenCode` `-free` 池 | **`-free` 唯一 id 仍 `11` 条不变；页 `136,055`（`−1,143`）系删 `GLM 5.3 Fast` / `Kimi K3.1 Pro Fast` 付费条目与 `Prices double` 兑现** | **`Crux-Alpha Free` 限时试用、禁敏感数据、美国不可用；付费区 `50% off` 句已到期删除** |
| **国内免费额度、要一页看全** | `AIHOT` Token 羊毛 | **`49` 项（`−4`）/ `¥686`（`−65`）/ 页 `186,283`（`−10,119`）/ `28` 项 API（`−5`）；`Offer` 进 `3` 出 `7`；核实日 `1/1` `32` 张** | **折算自报、不配平；`6` 张 `12/31` 卡已按期下架；微信小程序换「三期」两张新卡（`6/30`）；`Sybil` 卡 `1/2 01:00` 到期（距今 `1` 天）** |
| **视频/图像分发层促销** | `Runway` / `Runware` / `fal` | **`Runway` 第一份 `1,510,550` 同字节 `md5 33bb735a`、文本仅年份滚动，第二份 `1,016,624` 半截；`Runware` 两份一致 `876,697` / `876,698`、新增 `Lyria 4` 与 `Qwen-Audio-4`、删 `GPT-6.2` / `HeyGen Avatar 6`；`fal` 换 `New Year offer`（`314,888`、`−9,225`）** | **`fal` 领取 `by Jan 7, 11:59pm PT`（距今 `7` 天）、使用 `by Jan 31`、12 月已领不重复；`Runway` 第二份半截不互校；`Runware` 促销数组 `7` 条 `endsAt` 未变（避坑 `445`）** |
| **查一次性限时表 / 已过期清单** | 本期 `4.1`（`76` 行） | **`Qoder` 到期 `19` 天 `18` 小时 `7` 分；`Skydive` `1/3` 距今 `2` 天；`Anthropic` `1/4` 距今 `3` 天；`fal` `1/7` 距今 `7` 天；`Hy4.1 flash` · `WorkBuddy` 限免 `1/31` 距今 `30` 天** | **带小时短语保留上期小时位、只进天数；`Devin pricing 404` 第 `23` 期；`sf_models` 旧 Key 公告已按期消失** |

---

"""

CH8 = """## 八、本期信源体系更新

**① 本期主抓（窗口 `12/31 21:20 → 1/1 18:00`）：** `openrouter.ai/api/v1/models` 全量 `489` ＋ 切片（`?max_price=0`、`:free` / `:batch` / `:tee` 切片、`or_all.json`）＋ 单查（`minimax-m4` / `qwen4` / `tinsel` / `ling-` / `glm-5.3` / `muse-ember` / `particle` / `glm-5.4` / `deepseek-v4.1-flash` / `qwen3.8-27b` / `kimi-k3`）；`hf-mirror.com` 的 `27` 单位详情（全 `200`、无补抓）＋ `Qwen4` GGUF `limit=200` ＋ `?author=` 列表（`Qwen` `40`、`openbmb`、`MiniMaxAI`、`baidu` `43`、`tencent` `25`、`nvidia` `25`、`moonshotai`、`deepseek-ai` `15` / `30`、`zai` `30`、`meta-models` `14`、`inclusionAI` `20`、`tmlab` `12`、`google`、`perplexity`、`primeintellect`、`nex-agi`、`amazon`、`mistralai`、`xingchen` `19`、`river`、`phanes` 等）＋ `?search=GLM-5.4`（`30`）＋ `?search=River-1-Base`；`aihot.news/free-tokens`（`186,283`）＋ 首页（`308,121`）；`freellm.net`（`150,316`）；`runway.com/pricing` 两份（`1,510,550` / `1,016,624`）＋ `runway.com/news` 三份（`0`）；`runware.ai/pricing` 两份（`876,697` / `876,698`）；`fal.ai/happy-wan`（`314,888`）；`opencode.ai/docs/zen`（`136,055`）；`docs.qoder.com/zh/events/minimax-m4-discount` / `docs.qoder.cn/events/minimax-m4-discount`（`302,085` / `292,881`）；`antigravity.google/pricing`（`310,376`）＋ `antigravity.google/`（`245,956`）；`openai.com/index/introducing-gpt-6-3-astra/`（`584,038`）＋ `openai.com/pricing`（`864,825`）；`docs.devin.ai/desktop/models`（`746,611`）；`windsurf.com/pricing` 两份（`0`）；`autoclaw.zhipuai.cn/blog/news`（`72,494`）；`www.minimaxi.com/pricing`（`289,188`）；`deepseek.com` 价目（`29,632`）；`OpenAI` `Skydive` 三页（`431,292` / `115,988` / `75,562`）；`anthropic.com/pricing`（`1,490,893`）＋ `anthropic.com/news/claude-opus-5-6`（`554,476`）＋ 新闻列表（`349,863`）＋ 工程页（`349,163`）；`moonshot.html`（`368,157`）＋ `kimi.com` 博客列表（`301,775`）＋ 首页（`80,035`）；`volcengine.html`（`1,088,948`，JS 骨架） / `volcengine_free.html`（`1,973,723`，完整）；`sf_models`（`545,223`）、`bailian_models`（`148,885`）、`glm54.html` / `zhipu_models`（`239,286`）、`hf_papers`（`194,163`，半截）、`gh_trending`（`552,761`）、`gblog_ai`（`475,085`）、`deepmind_blog`（`29,496` gzip）。

**② 端点清单：** 本期 **`248` 个端点**（与 `116` 期**逐行相同**、无新增无删除）；按 URL 分组：`or` `19` / `hf` `90` / 站点 `139`；`248` 行 ＝ `246` 个唯一文件名 ＋ `mistral_news.html` / `xai_news.html` 各重复 `1` 行。**`HF` `90` 端点全 `200`（上期首轮 `429` `20` 行本期全 `200`、无补抓）、`or` `19` 端点全 `200`。**

**③ 本期 `000` / 缺口（`19` 个 `0` 字节文件 / `21` 行，全在站点侧）：** `aa_home`、`aihot_vx`、`cognition_blog`、`grok_pricing`、`hn_front`、`lmarena`、`meta_ai_blog`、`meta_blog`、`mistral_news`（`×2`）、`mistral_news2`、`openai_chatgpt_pricing`（`301`）、`papers_hf`、`perplexity_blog`、`runway_news`、`runway_news2`、`runway_news3`、`windsurf_pricing`、`windsurf_pricing2`、`xai_news`（`×2`）＝ `000` `18` 文件 / `20` 行 ＋ `301` `1` 文件 / `1` 行（无 `200` 空体）。**本期零字节清单与 `116` 期逐个相同：无恢复、无新归零。** 载荷类型：`deepmind_blog` 仍 `29,496` gzip（`md5 042f57c8`）；`gblog_ai` `475,085` 同字节。**半截 / 异形**：`runway_pricing2` `1,016,624`、`hf_papers` `194,163`、`swebench` `97,569`（只写「本抓次未取全」）。`leiphone` 为 `404`（`1,289` 字节响应体、非 `0` 字节）；`devin_pricing` / `devin_changelog` 仍 `404`。**长期缺口**：`lmarena`（第 `48` 期）、`grok.com/pricing`（第 `36` 期）。

**④ `404` / `403` / `412` / `301`：** `404` ＝ `autoclaw_m11w5`–`m11w9`（各 `19,028` 字节）、`devin_changelog`（`583,444`）、`devin_pricing`（`505,627`）、`gh_touchanything`（`132`）、`ithome_ai`（`2,192`）、`leiphone`（`1,289`）、`qoder_events`（`117,404`）；`403` ＝ `geekpark`（`110`）、`ms_ai_blog`（`5,210`）、`producthunt_ai`（`5,275`）；`412` ＝ `caict`（`2,495`）；`301` ＝ `openai_chatgpt_pricing`（`0` 字节）。

**⑤ 新信源抽样（用户 `T0–T4` 清单）：** 本期未扩大抽样，沿用 `098` 的 `27` 个抽样结论（`11` 个 `200`、`16` 个 `000`/`403`/`404`）；`aihot.news` 主站可读；本期新读 / 复读的页面：`zai-org/GLM-5.4` 三仓详情、`nvidia` `Dory2.0-4B` 三仓详情 + 第四仓列表、`inclusionAI` `Ling-3.3-flash` 与 `?author=inclusionAI` 列表、`riverai-org/River-1-Base` 与 `?search=River-1-Base`、`openbmb/MiniCPM-o-5_5` 与 `?author=openbmb` 列表、`?author=xingchen` 列表（`Xing4.1-Flash` 第 `2` 天）、`?search=GLM-5.4`、`glm54.html` / `zhipu_models`。

---

"""

CH9 = """## 九、来源与核查说明

**本期一手来源（按引用顺序）**：`openrouter.ai/api/v1/models`（全量 `489` 与 `max_price=0` / `:free` / `:batch` / `:tee` 子集，`id` 已落盘）；`hf-mirror.com/api/models/` 的 `27` 个跟踪单位与 `Qwen/Qwen4-35B-A3B` 与 `-FP8`、`openbmb/MiniCPM5-15B-A2.5B` 与 `-GGUF`、`moonshotai/Kimi-K3.1-Pro`、`Amazon-FMR/Ergo` 系（`Ergo` / `-bf16` / `-mxfp8`）、`baidu/Unlimited-SVG`、`LumineResearch/Lumine2`、`tencent/Hy4` / `Hy4-base` / `Hy4-flash` / `Hy4-flash-base` / `Hy4-flash-FP8`、`meituan-longcat/LongCat-2.5` 与 `-2.0`、`baidu/ERNIE-5.5-Flash-Preview` / `-BF16` / `-FP8` / `-Base` / `-Base-BF16`、`inclusionAI/Ming-Image-0.2-Design`、`PhaiModelLab/Phai-M1`、`XingChen-AGI/Xing4.1-Preview`、`thinkingmachines/Inkling-2-Mini` 与 `-Base`、`prism-ml/Ternary-Bonsai-2.5-27B-GGUF`、`zai-org/GLM-5.4`（含 `-BF16` / `-FP8`）、`nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-{GGUF,NVFP4,BF16}`、`nvidia/Amazon-FMR-Ergo-NVFP4`、`nvidia/Qwen4-35B-A3B-NVFP4`、`nvidia/Nemotron-Labs-Cascade-3-30B-A3B`、`tencent/Hy4.1-flash` 与 `-INT4`、`deepseek-ai/DeepSeek-V4.1-Flash-1214`、`meta-models/Muse-Glimmer-1.5-30B`、`PrimeIntellect/INTELLECT-4` 与 `-BF16`、`nex-agi/Nex-IC` 与 `-Flash`、`mistralai/NemoChonk-Nano-95B-A7B-Preview` 与 `-Flash-422B-A24B-Preview`、`google/embeddinggemma-biomed` 三仓、`perplexity-ai/hydra-1-flash`、`PHANES-AI/TouchAnything-v2` 与 `TouchWAM-Pretrain`、`tencent/LIVoice-Simul-4B`、`XingChen-AGI/Xing-VL2.0-Decision-20261215`、`inclusionAI/Ling-3.3-flash`、`riverai-org/River-1-Base`、`openbmb/MiniCPM-o-5_5`，以及 `?author=` 列表与 `?search=Qwen4-35B-A3B-GGUF&limit=200` / `?search=GLM-5.4` / `?search=River-1-Base`；`aihot.news/free-tokens`（`186,283`）＋ 首页（`308,121`）；`freellm.net`（`150,316`）；`runway.com/pricing`（`1,510,550` 完整 / `1,016,624` 半截）＋ `runway.com/news`（`0`）；`runware.ai/pricing`（`876,697` / `876,698`）；`fal.ai/happy-wan`（`314,888`）；`opencode.ai/docs/zen`（`136,055`）；`docs.qoder.com/zh/events/minimax-m4-discount` / `docs.qoder.cn/events/minimax-m4-discount`（`302,085` / `292,881`）；`antigravity.google/pricing`（`310,376`）＋ `antigravity.google/`（`245,956`）；`openai.com/index/introducing-gpt-6-3-astra/`（`584,038`）＋ `openai.com/pricing`（`864,825`）；`docs.devin.ai/desktop/models`（`746,611`）；`autoclaw.zhipuai.cn/blog/news`（`72,494`）；`www.minimaxi.com/pricing`（`289,188`）；`deepseek.com` 价目（`29,632`）；`OpenAI` `Skydive` 三页（`431,292` / `115,988` / `75,562`）；`anthropic.com/pricing`（`1,490,893`）＋ `anthropic.com/news/claude-opus-5-6`（`554,476`）＋ 新闻列表（`349,863`）＋ 工程页（`349,163`）；`moonshot.html`（`368,157`）＋ `kimi.com` 博客列表（`301,775`）＋ 首页（`80,035`）；`volcengine.html`（`1,088,948`，JS 骨架） / `volcengine_free.html`（`1,973,723`，完整）；`sf_models`（`545,223`）、`bailian_models`（`148,885`）、`glm54.html` / `zhipu_models`（`239,286`）、`hf_papers`（`194,163`）、`gh_trending`（`552,761`）、`gblog_ai`（`475,085`）、`deepmind_blog`（`29,496` gzip）。

**二手/聚合来源（已标注）**：`AIHOT`（羊毛页、首页，只作线索与转引）；`freellm.net`（第三方名录）；`IT之家` / `量子位` / `TechCrunch` / `The Verge` 等媒体索引（只作线索）；`WorkBuddy` 限免与 `Hy4.1 flash` 规格仍为 `IT之家` `12/24` 两条转述（媒体口径、未见官方页）；外部检索到的第三方讨论**未落盘、未直抓，本期不据此改写一手数字**。

**核查纪律**：① 每个数字都来自当次抓取的原文，**不做跨期相加、不做跨名单相减**；② `HF` 读数来自镜像（`huggingface.co` 本机 `000`，本期 `90` 端点一次全 `200`）；③ `downloads` 为近 `30` 天口径、**可负增长、可整批刷新、可整月冻结**；④ 聚合器**只作方向证据，不作官方口径**；⑤ **页字节一律 `wc -c`、同抓次配对**；⑥ **「公告日」「仓的 `createdAt`」「上架日」三件事分开写**；⑦ **没取到的页写「未复核」，不写「没变化」**；⑧ **半截响应整次作废、半截页不作改版依据**（避坑 `468` / `489` / `492` / `501`）；⑨ **`200` 空体按 `0` 字节记**（避坑 `479`）；⑩ **`pricing` 字典变动先拆「数字变动 / 仅增删字段」；非价格字段再单列**（避坑 `459` / `481`）；⑪ **平台价与官方价分列**；⑫ **开源权重与免费 API 分四层核**；⑬ **同字节看 `md5`，同 `md5` 才写逐字节未变；同长换 `md5` 写「换文件」**（避坑 `493`）；⑭ **`?author=` 列表与详情冲突以详情为准，并把接口名写出来**（避坑 `482`）；⑮ **免费池每期做集合 `in` / `out`**（避坑 `463`）；⑯ **`:batch` / `:tee` / `:free` / `~` 先归一化到主线再数模型**（避坑 `464` / `476` / `480`）；⑰ **聚合页总数变化拆「改名同卡 / 改价同卡 / 真实下架 / 换新卡」**（避坑 `483` / `502`）；⑱ **页面变小先看模板行减少、活动撤下、文案改写、还是 JS 骨架壳**（避坑 `485` / `491` / `495` / `496`）；⑲ **同字节 + `md5` 变只写文件换过**（避坑 `484`）；⑳ **权威仓 / API 目录 / 下游平台三处分开写、不互证「免费」**（避坑 `473`）；㉑ **`expiration_date` 新增 / 摘除 / 改期分三栏、与字段计数对账**（避坑 `487` / `499`）；㉒ **gzip 魔数页先解压再判读、不按普通文本计入 diff**（避坑 `488` / `498`）；㉓ **聚合器四格逐项写差值、新增付费模型不进免费池**（避坑 `490`）；㉔ **付费条目删除 / 涨价兑现 / 免费池缩水三件事分开写**（避坑 `500`）；㉕ **`0` 字节 / `404` / `301` 三种状态分开数**（避坑 `494`）；㉖ **每行「已过 / 距今」天数 = 基准日与截止日的日历差，出刊前逐行必检**（接 `113` 期纠错）；㉗ **换期促销连「是否重复给」与「使用截止」一起抄**（避坑 `502`）；㉘ **`-free` 新条目读全描述与免责声明，写清限时 / 敏感数据 / 地区限制**（避坑 `497`）；㉙ **「`A → B`（`±N`）」差值当场脚本复算，不手填**（接 `116` 期第五章第 `1` 条）；㉚ **`license` 顶层为空时补看 `tags` / `cardData` 再下结论**（接 `117` 期第五章第 `1` 条）。

**已知限制**：① `Hy4.1 flash` 的 `WorkBuddy` 限免仍只读到 `IT之家` `12/24` 两条转述，**未取到 `WorkBuddy` 官方页**；② `volcengine.html` 连续第 `2` 期为 JS 骨架壳，条款读数只来自原始脚本与同 URL 的 `volcengine_free.html`（`1,973,723` 完整），**未从浏览器渲染态复核**；③ `ag_home` 的 `/pricing` 周配额仍只写 `Baseline agent quota refreshed weekly`、无数字（第 `40` 期）；④ `Ling-3.3-flash` 已补看 `tags` / `cardData` 的 `MIT`，但**未读模型卡正文**；⑤ `Dory2.0-4B` 第 `4` 仓 `NVFP4-GGUF` 详情本抓次未单取、`TouchWAM` 等只读到详情 / 列表行、**未读 `README`**；⑥ `GLM-5.4` 的 `license: other` 未读 `LICENSE` 原文；⑦ `?author=` 列表与详情点赞滞后本期仍多处存在（`zai` 主仓 `1,453` vs `1,460`、`tencent` `759` vs `763`、`deepseek` `5,743` vs `5,750`、`Qwen` `12,660` vs `12,725`、`inclusionAI` `667` vs `674`、`mistralai` `3,311` / `1,207` vs `3,317` / `1,210`、`google` `504` vs `506`），正文以详情为准；⑧ `runway_news` / `windsurf_pricing` / `aa_home` / `cognition_blog` 本期仍归零；`runway_pricing2` 本期半截、`hf_papers` / `swebench` 亦半截，均不作内容依据；⑨ `Devin` `pricing` / `changelog` 均 `404`，仍不可作条款依据；⑩ `meta-models/Muse-Ember` 仓仍取不到（`MISSING`）；⑪ 带小时的倒计时**保留上期小时位、只进天数**，不足一天的部分未逐行重算；⑫ `Skydive` / `Anthropic` 两页相对时间 `Updated` 为渲染值、未作条款证据；⑬ `AIHOT` 的折算额逐条未逐一核、核实日按卡片字符串计数；⑭ `huggingface.co` 本机仍 `000`、`HF` 全部走 `hf-mirror.com`；⑮ `deepmind_blog` 为 gzip 载荷，可见文本按解压后计数。

---

"""

FOOT = """### ④ 本期第四章脚注

**① 三态分布（按 `CSV` 逐行实算；`CSV` 本期已重跑，`@@TOTAL@@` 条与表体一致）**：

- **【A】已过期但状态仍非收口态：`@@A@@` 条（`116` 期 `44`，`@@D_A@@`）** —— 桶内最老的仍是 `腾讯老混元` 停服（`09-30`，**已过 `93` 天**，`Q04` 连续第 `87` 期未决，本期已与 `4.1` 第 `4` 行对齐）；`豆包工作 30 天订阅`（`10-17`，已过 `76` 天）、`腾讯智能体平台元器`（`10-29`，已过 `64` 天）；本期新入 `3` 行均为 `12/31` 到期、状态未收口：`Moonshot K2`（`12/31`，`crit`）、`Runway 企业版`（`12/31`，`switch`）、`七牛云 Conatus`（`12/31`，`switch`）；最年轻的非当日行仍是 `杭州全城 Coding`（`12-09`，已过 `23` 天）。
- **【B】14 天内到期：`@@B@@` 条（`116` 期 `11`，`@@D_B@@`）** —— 只剩 `4` 行：`OpenAI Skydive` 假期促销（`1/3`，距今 `2` 天）、`Anthropic` 假期用量翻倍（`1/4 08:00` 北京，距今 `3` 天）、`fal` `HappyWan`（`1/7 23:59 PT`＝北京 `1/8 15:59`，距今 `7` 天；`New Year offer` 领取期）、`火山引擎` `Seedance 2.6 flash` 限时 `8` 折（`1/14`，距今 `13` 天）。**`116` 期 `12/31` 当日到期行本期移出 `B`（进 `A` / `C`），`B` 桶净 `−7`。**
- **【C】已结束：`@@C@@` 条（`116` 期 `9`，`@@D_C@@`）** —— `Qoder MiniMax M4`、`电信星辰 MaaS`、`Cognition Devin` 试用档、`MiniMax H3-Image` 旧版、`ERNIE 5.5 Flash Preview`、`AutoClaw` `M11W3` / `M11W4`、`Antigravity` 三个第三方模型 `11/30`、`腾讯混元` `Hy4` / `Hy4 flash` `AMA` 等；**本期新入 `3` 行**：`Gemini 3.8 Flash` 促销价（`12/31`，`live → over`、🟢 → ⚪）、`腾讯云 TokenHub` 等多条同批（`12/31`，`live → over`、🟢 → ⚪）、`Hy4 flash` · `WorkBuddy` 限时免费（`12/31` 期满、状态列转 ⚪）。
- **【D】无截止日：`@@D@@` 条（`116` 期 `233`，`@@D_D@@`）** —— `4.2` 补入 `0` 行（`80 → 80`）；无旧名归并。
- **【E】窗口外（>14 天）：`@@E@@` 条（`116` 期 `1`，`@@D_E@@`）** —— `腾讯混元` `Hy4.1 flash` · `WorkBuddy` 限时免费（`1/31`，距今 `30` 天）＋本期由 `B` 移入的 `微信小程序`（换「成长计划三期」新卡后截止顺延至 `6/30 23:59`，距今 `180` 天）。
  **对账：`A@@A@@ + B@@B@@ + C@@C@@ + D@@D@@ + E@@E@@ = @@TOTAL@@`。** ✅ **`CSV` 按 `117` 表体重建，`@@TOTAL@@` 条与表体一致**；**`@@TOTAL@@ = 4.1 的 76 + 4.2 的 80 + 总账并入的 142`**；**`298 → @@TOTAL@@`（`4.1` 补入 `0`、`4.2` 补入 `0`，无删行）**。

**② 色标与状态双口径（按 `CSV` 实算，共 `@@TOTAL@@`）**：

- **色标（状态列行首）**：🟢`@@GREEN@@`（`116` 期实取 `223`，`@@GDIFF_P1@@`）/ 🟡`@@YELLOW@@` / ⚠`@@WARN@@` / 🟠`@@ORANGE@@` / ⚪`@@WHITE@@` / 🔴`@@RED@@` / 空`@@EMPTY@@` ＝ **`@@TOTAL@@`**
- **`classify()`（状态列语义）**：`live @@LIVE@@`（`116` 期实取 `222`，`@@LDIF_P1@@`）/ `pending @@PENDING@@` / `unclear @@UNCLEAR@@` / `switch @@SWITCH@@` / `over @@OVER@@` / `crit @@CRIT@@` ＝ **`@@TOTAL@@`**

**本期净变化：`4` 处状态改档、`4` 处色标改档（`4.1` 的 `3` 行 `12/31` 到期转 ⚪ 并 `live → over`、`七牛云` `live → switch` 且 🟢 → 🟠；`4.2` 行只改读数与数字）；`0` 归档 / `0` 改期 / `0` 补入 / `0` 移出。**

**⚠️ `🟢` 与 `live` 差 `@@GDIFF@@`，第 `29` 期仍在 —— 结构性差额，不是错误。** 差额出在 `OpenCode DeepSeek V4.1 Flash` 那一行（状态列同时含「口径」与「存疑」，`classify()` 先命中 `unclear`，色标却是 `🟢`）。**处置：差额每期实跑、不当常数、不追改历史。**

**③ 逐行 diff（按行名对齐）**：

- **`4.1` 共 `76` 行（`76 → 76`，补入 `0` 行）**：**实质改写 `@@S41_SUB@@` 行**；**仅换数字 `@@S41_NUM@@` 行**（天数 `±1`、期数推进等）；**一字未动 `@@S41_SAME@@` 行**。**口径：带小时的短语保留上期小时位，只进天数**（第九章已知限制第 `11` 条）。
- **`4.2` 共 `80` 行（`80 → 80`，补入 `0` 行）**：**实质改写 `@@S42_SUB@@` 行**；**仅换数字 `@@S42_NUM@@` 行**；**一字未动 `@@S42_SAME@@` 行**。
- **`0` 归档 / `0` 改期 / `0` 补入 / `0` 移出**：**`4.1` `76 → 76`、`4.2` `80 → 80` → 总账 `222 → 222`、`CSV` `298 → 298`**。`OpenRouter` 免费档行读数 `489/17/14/18`（`116` 期 `488/17/14/18`）。

**④ `118` 期强制动作（`12` 条）**

1. **`489` 后是否续增**：`expiration_date 24` 中 `ling-3.2-flash`（`2027-01-04`）是否按期摘除；`claude-opus-4.1`（`1/8`）、`lingsante-3.1-air-vl`（`1/10`）、`gpt-4o-2024-05-13`（`1/13`）、`gpt-4.1-mini` 两条（`1/14`）是否临近；`:free 14` 与零价 `18` 是否仍逐条不变；`:tee 28` 是否再增；`is_open_weight 200`、`is_moderated 144`、`alias 29` 是否再动。
2. **Gemini Flash 六行翻倍后**：`google/gemini-3.6/3.7/3.8-flash` 及 `:batch` 是否站稳翻倍价或回吐；`deepseek/deepseek-v4.1-flash` 输入 `$0.13` / 输出 `$0.59` / 缓存 `$0.000000002` 是否续调、`1214` 是否被带动；`~z-ai/glm-latest:tee` 三项下调后是否与主行同价；`gpt-oss-safeguard-20b` / `qwen3.5-27b` / `qwen3.6-27b` 的下调与删缓存是否延续；`amazon/ergo-1.0:batch` `−12.6%` 是否延续。
3. **`AIHOT` `49` / `¥686` / `28`**：`Sybil`（`validThrough 2027-01-01T17:00:00Z`，北京 `1/2 01:00`）是否按到期下架；两张微信小程序「三期」新卡是否留到 `6/30`；`华为云码道` `2027-02-28`、`阿里云百炼学生` `2027-03-31`、`七牛云 Conatus` `2027-01-31` 是否变动；`1/1` `32` 张核实卡下期是否整批转 `1/2`；首页 `308,121` 是否续跌。
4. **`freellm.net` `494/253/31/428`**：`Models` / `Free & Online` / `No Credit Card` 是否续涨、`Providers 31` 是否变；`196 verified via live API` 是否推进；`Compare 494+` 与 `Last updated` 是否转 `Jan 2, 2027`。
5. **`HF` `27` 单位 `−7,461` 后**：下载是否反弹；`Qwen4 +19,724`、`MiniCPM5-GGUF +16,627`、`Qwen4-FP8 +11,794`、`MiniCPM5 +8,556` 是否续涨；`Ternary −50,848` 与 `Inkling-2-Mini −9,187` 是否续跌；`River-1-Base` `downloads 0` / `282` 赞是否起量、`?search=River-1-Base` 六条是否扩围；`MiniCPM-o-5_5` `3,182` / `991` 走势。
6. **`Qwen4` `GGUF` `169,523,239`**：是否继续逼近 `170M`；`unsloth` `52,172,787` 与倍数 `81.53×`、官方主仓 `639,930`；进 / 出 `17` / `17`、`common_delta 4,847,495` 是否再变。
7. **`Dory2.0-4B` 第 `12` 期**：三仓 `246,858` / `1,436` 与四仓 `250,922` / `1,450` 是否续涨；第 `4` 仓 `NVFP4-GGUF` `4,064` / `14` 详情是否补取；`?author=nvidia` 是否出现新滞后；`OpenRouter` 是否出现 `id`。
8. **`GLM-5.4` 第 `10` 天 / `Hy4.1 flash` 第 `11` 天**：`GLM-5.4` 三仓 `66,023` / `1,717` 走势、`lastModified` 是否进窗口、`z-ai/glm-5.4:tee` 是否留在 `489`；`Hy4.1 flash` 两仓 `17,791` / `831`、`WorkBuddy` 限免官方页是否出现。
9. **`Ling-3.3-flash` 第 `8` 期 / `Muse Glimmer` / `EmbeddingGemma` / `NemoChonk`**：`Ling-3.3` `7,607` / `674` 与 `Ling-3.3-flash-mxfp4`（`0` / `2`）是否起量；`Muse Glimmer` `115,570` / `2,617` 与 `GGUF 2,640,274`；`EmbeddingGemma` `2,975` / `506`；`NemoChonk Nano` `63,506` / `3,317`、`Flash` `15,021` / `1,210`。
10. **`fal` / `Runway` / `Runware` / `OpenCode` / `Qoder`**：`fal` 新条款（`Jan 7` 领取、`Jan 31` 使用、不重复给）是否留、`Meta Muse Video 2` 横幅删后是否回来；`Runway` 第二份 `pricing2` 是否恢复 `1,510,550` 完整件、`runway_news` 是否恢复；`Runware` 新增的 `Lyria 4` / `Qwen-Audio-4` / `LTX` 条目是否留、`endsAt` 七条是否变；`OpenCode` `-free` `11` 条是否变 `12`、`Prices double` 后是否再调价；`Qoder` 到期第 `12` 天、三页 `md5` 是否再动。
11. **`Skydive` / `Anthropic` / 火山 / `sf_models`**：`Skydive` 第 `15` 天（距今 `1` 天、`1/3 02:00` 北京到期）；`Anthropic` 假期第 `11` 天（距今 `2` 天）；`Seedance 2.6 flash` `8` 折第 `11` 天（个人 `1/14` 距今 `13` 天）；`volcengine.html` 是否脱离 JS 骨架壳、`volcengine_free.html` 是否仍同字节；`sf_models` 旧 Key 公告消失后是否出新公告。
12. **载荷类型 / 恢复 / 归零与长期缺口**：`deepmind_blog` `29,496` gzip 是否再转 HTML（避坑 `498`）；`gblog_ai` `475,085` 是否守住；`ag_pricing` / `ag_home` 可见文本零 diff 是否持续；`Antigravity` 周配额第 `41` 期是否仍无数字；`0` 字节文件 `19` 个 / `21` 行重数；`lmarena` 第 `49` 期 / `grok` 第 `37` 期；`autoclaw_index` `72,494` 是否续同长、`md5 1bec256a` 是否续稳。

---

"""
