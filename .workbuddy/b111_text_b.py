# -*- coding: utf-8 -*-
"""111 期正文后部：CH5 / CH6 / CH7 / CH8 / CH9 / FOOT。"""

CH5 = """## 五、本期纠错清单（对 110 期）

1. **`110` 期 4.1 第 `52` 行（`AutoClaw` `M11W4`）沿用了 `107` 期的读数，与同期的第三章第 `5` 节自相矛盾。** 该行写「`M11W8` 第 `3` 天 `404`」「列表 `72,494` 字节**五期同值**」「`M11W5` `404` 第 `26` 期」「连续三周缺席（`11/30`–`12/13`）」，而 `110` 期同抓次第三章第 `5` 节与 `CH7` 写的是 **`M11W8` 第 `11` 天、`M11W9` 第 `9` 天、`M11W5` 第 `34` 期、`72,494` 字节十四期同值**。**处置：`111` 期该行改为本期值（`M11W8` 第 `12` 天、`M11W9` 第 `10` 天、`M11W5` 第 `35` 期、十五期同值、`md5` 同值 `311eb250`）；`4.1` 与第三章同源计数必须同值，改行前先对齐本期 `a111_sites` 落盘。**
2. **`110` 期 4.2 第 `63` 行（`inclusionAI` `Ling` 家族）把目录条数与名单写错。** 该行写「目录仍 `5` 条（`ling-3.2-air`、`ling-3.2-flash`、`ling-3.1-flash`、`ling-3.0-flash`、`ling-3.0-flash-vl`）」。回查 `108`–`111` 四期同抓次 `or_all.json`，`inclusionai` 前缀只有 **`4` 条**：`lingsante-3.1-air-vl`、`ling-3.2-air`、`ling-3.2-flash`、`ling-3.1-flash`；**`ling-3.0-flash` / `ling-3.0-flash-vl` 四期都不在目录**，且名单漏了 `lingsante-3.1-air-vl`。**处置：`111` 期该行改写 `4` 条并逐条列价；`Ling` 家族以 `id` 全量过滤为准、不用记忆里的旧名单。**
3. **`110` 期 4.2 第 `32` 行（`ERNIE-Base`）`likes` 差额算错：写 `−17`，应为 `−18`。** 该行写「`likes` `303` + `48`（`351`，`−17`）」；同抓次落盘 `tmp_109_s/hf_ernie_base.json` / `hf_ernie_basebf16.json` 为 `319` / `50`（合计 `369`），`tmp_110_s` 为 `303` / `48`（合计 `351`）—— **`351 − 369 = −18`**；`110` 期第五章第 `4` 条自己也写「`109` 期同抓次 `likes` `319` + `50`（`369`）」。**处置：`111` 期该行写本期 `304` + `48`（`352`，`+1`），并回滚说明 `110` 期应记 `−18`；差额一律用两期落盘值相减、不在正文手算。**
4. **`110` 期 4.2 第 `78` 行（`Hy4.1 flash` 开放权重）把 `lastModified` 标成「窗口内」，与本期表头冲突。** 该行写「`lastModified 12/24 08:06:30Z`（北京 `12/24 16:06`，窗口内）」；`110` 期窗口是 `12/24 18:40 → 12/25 12:20`，`12/24 16:06` 在窗口起点的 **`2` 小时 `34` 分之前**，同期的表头也明写「`tencent/Hy4.1-flash` / `-INT4` `lastModified 12/24 08:06Z`（北京 `12/24 16:06`，**早于窗口**、本期未变）」。**处置：`111` 期该行写「`lastModified 12/24 08:06Z` 未变（早于窗口）」；`created` / `lastModified` 的窗口判断一律对当期窗口起点换算到北京时间再比，不照抄上期括注。**

---

"""

CH6 = """## 六、避坑提示（本期补入 4 条：475–478）

- **`475` 半截响应整次作废，哪怕同一站点的另一页当次恢复完整。** 本期 `Runway` 同抓次两份 `pricing` 分别为 `1,196,167` / `1,041,312` 字节，**两份都没读到 `</html>`**（`md5 7d0a66c1` / `e0741299`）；同批 `runway_news.html` 却由 `000` 恢复为 **`1,026,927` 字节完整件**（`promoBanners 1` / `Kling 16` / `Kling 4.0 5`）。**判据：① 先看闭合标签，未到 `</html>` 的一律不进词频与结论（接避坑 `468`）；② 同站 A 页作废不等于 B 页不能读，但两页不能互证「横幅在/不在」；③ 本期 `Runway` 的横幅状态写「未复核」，不写「已撤」。**
- **`476` 后缀变体进目录：`:tee` / `:batch` 增量不算免费池增量，`is_open_weight` 也会被它带走。** 本期 `tencent/hy4.1-flash:tee` 进目录：全量 `489 → 491`、`:tee` `21 → 22`、`is_open_weight 193 → 194` 三处数字同时动，但 `:free 14` 与零价 `18` 的集合 `diff` 都是空。**判据：① 先按 `:free` / `:batch` / `:tee` / `~` 拆后缀再数池子（接避坑 `464`）；② 免费池只看 `:free` 与 `prompt=0 & completion=0` 两组集合的 `in` / `out`；③ `:tee` 与主行价差 `4.3×`（`$0.15`/`$0.60` 对 `$0.035`/`$0.1405`），不与主行相加。**
- **`477` 同一域名的不同路径要分开记：`/pricing` 归零不等于「免费档取消」，首页恢复不等于「定价表可读」。** 本期 `antigravity.google/pricing` 由 `344,110` 字节变为 **`0`（`000`，连续 `11` 期 `200` 后首断）**，同域 `antigravity.google/` 由 `000` 恢复 `217,905` 字节完整页 —— 但那是首页（`Agent Platform for Coding & Work`），页内 `Gemini Helium 2`、`$0/month 1`、`Models included 0`、`freeAndPlus 0`，**没有定价表**。**判据：① 逐路径写字节与状态码；② 未取到的页只写「本期未取到 / 未复核」，不写「下架 / 取消」（接避坑 `456`）；③ 首页恢复只能作「站点可读」的证据，不能补上一期定价页的结论。**
- **`478` 同一模型的 `downloads` / `likes` 在「详情 / `?author=` 列表 / `trending`」三处经常不同：以详情为准，把差写出来，别拿列表配平。** 本期 `Dory2.0-4B` 详情 `83,656`/`352`、`2,442`/`58`、`5,417`/`234`，`?author=nvidia` 列表 `58,433`/`330`、`1,814`/`54`、`3,866`/`228`（差 `27,402` / `32`）；`Muse-Glimmer-1.5-30B` 详情 `74,938`/`1,972`、列表 `1,934`、trending `1,939`；`Qwen4-35B-A3B` 详情 `552,260`/`11,769`、`?author=Qwen` 列表 `536,454`/`11,730`（另一次 `limit=40` 取数 likes `11,746`）。**判据：① 正文主值取详情，差值与接口名必须同句写出；② 同一接口换 `limit` 也会给不同 `likes`，注明是哪一次取数；③ 倍数 / 占比只用同一口径的分子分母（本期 `GGUF ÷ 主仓` 用详情 `1,743,989 ÷ 74,938 ≈ 23.27×`）。**

---

"""

CH7 = """## 七、按任务选型速查（延续 110 期 · 本期改 `22` 行）

| 你想要 | 选这个 | 本期变化 | 边界 |
| --- | --- | --- | --- |
| **零成本调 API、要免费池** | `OpenRouter` `:free` 池 | **`14` 条逐条不变（`zero diff` / `free diff` 均空）；全量 `489 → 491`（进 `2`：`kimi-k3.2-flash`、`hy4.1-flash:tee`）；五格 `17/14/18/94/22` 仅 `:tee` +1** | **`max_price=0 17` 含 `lyria` 三条；`prompt=0 18` 还含 `openrouter/free`；`:tee` 与主行不相加** |
| **想用混元新 Flash、要免费额度** | `腾讯混元 Hy4.1 flash` · `WorkBuddy` | **限时免费至 `2027-01-31`（媒体转述；按 `12/26` 距今 `36` 天）；第 `3` 天** | **产品内限免、不是 API 免费；未取到 `WorkBuddy` 官方页；媒体口径** |
| **想调 `Hy4.1 flash` API** | `openrouter.ai` 的 `tencent/hy4.1-flash` / `:tee` | **主行 `$0.035` / `$0.1405` / `$0.0015` 未动；**新增** `:tee` `$0.15` / `$0.60` / `$0.015`、`is_open_weight true`、`18` 个参数** | **`:tee` 是可信执行环境变体、价 `4.3×`；与 `hy4-flash` 同价、`hy4-flash` 未下架** |
| **便宜调 DeepSeek 新 Flash** | `openrouter.ai` 的 `1214` / `v4.1-flash` | **`1214` 输入 `+100.0%`（`$0.02`）/ 输出 `−16.7%`（`$0.10`）/ 缓存 `−80.0%`（`$0.018`）；主行 `v4.1-flash` 输入 `$0.05`（`−61.5%`）/ 输出 `$0.24` / 缓存 `+800.0%`；`v4-pro-0813` 三项 `+100.0%`** | **同抓次 `15` 行里 `2` 行是别名 → 独立 `13` 条；`1214` `max_completion_tokens` 调回 `943,718`** |
| **30B 开源多模态、单卡本地跑** | `meta-models/Muse-Glimmer-1.5-30B` | **`74,938`（`+20,637`）/ `1,972` 赞（`+155`，详情）；同族 `8` 仓 `2,107,906`、`GGUF ÷ 主仓 ≈ 23.27×`** | **`Apache-2.0`；详情 `1,972` vs 列表 `1,934`、trending `1,939`；`OpenRouter` `$0.30`/`$1.20`** |
| **新开源、要 `:free` 同日可调** | `prime-intellect/intellect-4` / `:free` | **`4,118`（`+1,205`）/ `280` 赞（`+6`）；`INTELLECT-4-BF16` `739`（`+243`）/ `6`（`0`）；`:free` `$0`/`$0` 不变** | **`MIT`；`:free` 仍在池；`lastModified 12/24 13:24Z` 未变** |
| **半导体 IC 设计 agent** | `nex-agi/Nex-IC` | **`625`（`+119`）/ `11` 赞（`0`）；`$0.60`/`$2.40`、`262K` 不变；同族 `Nex-IC-Flash` `265`（`+37`）/ `10`（`0`）** | **`MIT`；约 `749B`；`Nex-IC-Flash` 为 `license: other`** |
| **NVIDIA 新 MoE 开源** | `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` | **`20,602`（`+4,192`）/ `1,104` 赞（`+64`）；`40` 文件（`0`）、`lastModified 12/23 22:19Z` 未变** | **`openmdw-1.1` 须读原文；本抓次 `OpenRouter` `491` 条仍无 id；详情 `1,104` vs 列表 `1,094`** |
| **NVIDIA 4B 级小模型** | `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B` | **第 `4` 期补抓详情：`GGUF` `83,656`/`352`、`NVFP4` `2,442`/`58`、`BF16` `5,417`/`234`；合计 `91,515`/`644`** | **`license: other`；列表 `64,113`/`612` 与详情差 `27,402`/`32`、以详情为准；`OpenRouter` 无 id** |
| **要便宜的开源 `:free` 国产档** | `z-ai/glm-5.3:free` | **仍在 `:free 14` 池内，`$0`/`$0`、`1M`；主线 `z-ai/glm-5.4` `$1.4`/`$4.4`、`1M` 本期未动** | **随时可摘；目录字段能加能删、不入 `4.1`（避坑 `469`）** |
| **监控平台侧价格 / 字段变动** | `OpenRouter` 全量 `pricing` | **`15` 行变动（数字 `12` 行 ＋ 仅字段 `3` 行；`2` 行别名 → 独立 `13` 条）；`7` 处非价格字段；`is_open_weight 193 → 194`** | **数字 / 仅字段 / 别名分列；`1214` 与 `1017` 的 `max_completion_tokens` 调回 `943,718`** |
| **一键跑 `Qwen4`（`4-bit`）** | `unsloth/Qwen4-35B-A3B-GGUF` | **`45,416,287`（`+2,077,756`）；`GGUF` 合计 `144,590,476`（`+7,622,044`、进 `21` / 出 `21`）；`82.24×`** | **`limit=200` 是下界；三分量全正；`unsloth` 点赞 `4,831`** |
| **搬官方权重、要可审计** | `Qwen/Qwen4-35B-A3B` | **`552,260`（`+36,071`）/ `11,769` 赞（`+138`）；`-FP8` `523,159`（`+30,483`）/ `1,154`（`+5`）** | **`downloads` 近 `30` 天口径；主仓 `likes` 详情 `11,769` vs `?author=Qwen` 列表 `11,730`/`11,746`** |
| **医疗影像/文本离线检索** | `google/embeddinggemma-biomed` | **第 `9` 天 `2,461`（`+290`）/ `426` 赞（`+3`）；`GGUF` 仓 `4,005`（`+428`）；三仓续涨** | **`HAI-DEF Terms`（`license: other`）；分数官方自报** |
| **最强国产旗舰、但只能调 API** | **MiniMax `M4`** | **第 `22` 天官方仓仍无；第三方 `5` 仓 `6,060`（`+218`）/ `6` 赞（`0`）** | **第三方仓是社区蒸馏；无开源时间表** |
| **要一个 `$0` 的浏览器 agent 额度** | `Google Antigravity` 个人免费档 | **`/pricing` 由 `344,110` 归零（`000`，连 `11` 期 `200` 首断）→ 本期未复核；`ag_home` 恢复 `200`（`217,905`，仅首页）** | **状态由 `🟢` 改 `🟡`；`$0/month` 与 `2` 个模型为 `110` 期读数；配额仍无数字（第 `33` 期）** |
| **要一个「替你在电脑上点」的免费时长** | `OpenAI Skydive` 假期促销 | **`ChatGPT Plus`（EEA / 英国 / 瑞士除外）或 `Business` 标准席每周 `60` 分钟 `Default` 速度免费，到 `2027-01-02 10:00 PT`（第 `7` 天条款未改、距今 `8` 天）** | **自动灰度、无需报名；`macOS 26+` / Windows；帮助页 `Updated: 19 hours ago`、促销页 `6 days ago` 只改相对时间** |
| **写代码、要平台内免费模型** | `OpenCode` `-free` 池 | **`10` 个唯一 `id` 不变；页 `135,702`（同字节、`md5` 同值 `f071490f`）** | **`limited time` 无结束日；`hy4-flash-free` 展示名维持 `Hy4.1 flash Free`** |
| **国内免费额度、要一页看全** | `AIHOT` Token 羊毛 | **`57` 项（`0`）/ `¥808`（`0`）/ 页 `194,847`（`−251`）；`Offer` `0` 进 `0` 出；核实日 `12/26` `46` 张（字符串 `47`）** | **折算自报、不配平；`微信小程序` 卡 `12/23`、`七牛云` 卡 `12/25` 未随批** |
| **视频/图像分发层促销** | `Runway` / `Runware` | **`Runway` 两读 `1,196,167` / `1,041,312` 均半截 → 作废；`runway_news` 恢复完整 `1,026,927`；`Runware` `880,105`（`−1`）、`462 priced models`、`pruna` `17`** | **半截不进计数（避坑 `468` / `475`）；`pricing` 页本期未复核** |
| **阿里 HappyWan 免费段** | `fal.ai/happy-wan` | **`2` 段第 `19` 次复核仍在；`250` 段领取日 `12/21` 已过第 `5` 天（文案未撤）；页 `533,513`（`+39`、diff 仅模型名排序）** | **`5` 折不是免费；仅 `480p`；额度不结转** |
| **查一次性限时表 / 已过期清单** | 本期 `4.1`（`76` 行） | **`Qoder` 到期第 `13` 天（`.com` `304,193` / `.cn` `294,989` 同字节同 `md5`）；`12/31` 距今 `5` 天；`Skydive` `1/3` 距今 `8` 天；`Hy4.1 flash` · `WorkBuddy` 限免 `1/31` 距今 `36` 天** | **带小时短语保留上期小时位、只进天数；`Devin pricing 404` 第 `16` 期；`fal` 领取日 `12/21` 已过仍在 `4.1`** |

---

"""

CH8 = """## 八、本期信源体系更新

**① 本期主抓（窗口 `12/25 12:20 → 12/26 20:50`）：** `openrouter.ai/api/v1/models` 全量 `491` ＋ 四切片（`?max_price=0` 同抓次取三次，`md5` 同值）＋ `q=ling-` / `q=glm-5.4` / `q=qwen4` / `q=minimax-m4` / `q=glm-5.3` / `q=muse-ember` / `q=particle` 等单查；`hf-mirror.com` 的 `27` 单位详情 ＋ `inclusionAI/Ling-3.3-flash` 详情 `ling33.json` ＋ `zai-org/GLM-5.4` / `-BF16` / `-FP8` 详情 ＋ `?author=zai`（`30`）、`?search=GLM-5.4`（`30`）、社区 `GGUF`（`15`）＋ `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-{GGUF,NVFP4,BF16}` 三仓补抓详情 ＋ `tencent/Hy4.1-flash` / `-INT4` 详情 ＋ `?author=` 列表（`qwen` `50`、`tencent` `25`、`nvidia` `25`、`baidu` `43`、`tmlab` `12`、`meta-models` `14`、`deepseek` `15` / `30`、`minimax` `20` / `24`、`zai` `30`、`mistralai` `25`、`primeintellect` `30`、`nex-agi` `21`、`moonshot` `15`、`google` `25`、`perplexity` `15`）＋ `?search=Qwen4-35B-A3B-GGUF&limit=200`；`aihot.news/free-tokens`（`194,847`）＋ 首页（`232,481`）；`freellm.net`（`148,127`）；`runway.com/pricing`（两份均半截 `1,196,167` / `1,041,312`）＋ `runway.com/news`（`1,026,927`，本期恢复）；`runware.ai/pricing`（`880,105`）；`fal.ai/happy-wan`（`533,513`）；`opencode.ai/docs/zen`（`135,702`）；`docs.qoder.com/zh/events/minimax-m4-discount` / `docs.qoder.cn/events/minimax-m4-discount`（`304,193` / `294,989`）；`antigravity.google/`（`217,905`，本期恢复）＋ `/pricing`（`0`，本期归零）；`openai.com/index/introducing-gpt-6-3-astra/`（`583,856`）＋ `openai.com/pricing`（`864,697`）；`docs.devin.ai/desktop/models`（`746,611`）；`autoclaw.zhipuai.cn/blog/news`（`72,494`）；`www.minimaxi.com/pricing`（`289,188`）；`deepseek.com` 价目（`29,632`）；`OpenAI` `Skydive` 产品页（`430,522`）＋ 帮助中心（`115,858`）＋ `promo`（`75,580`）；`anthropic.com/pricing`（`1,490,893`）＋ `anthropic.com/news/claude-opus-5-6`（`554,476`）＋ 新闻列表（`349,867`）；`moonshot.html`（`367,871`）＋ `kimi.com` 博客列表（`292,818`）＋ 首页（`79,787`）；`volcengine.html` / `volcengine_free.html`（均 `1,997,096`，`md5` 不同）；`aa_home`（`925,596`，恢复）；`bailian_models`（`150,147`）、`hf_papers`（`677,103`）、`gh_trending`（`588,641`）；`IT之家` / `量子位`（`qbitai` `66,916`）等媒体索引页。

**② 端点清单：** 本期 **`238` 个端点**（`110` 期 `233`，**新增 `5` 个**：`hf_author_zai.json`、`hf_author_deepseek2.json`、`hf_author_minimax2.json`、`hf_glm54_search.json`、`or_free111.json`；**无删除**）。按 URL 分组：`or` `19` / `hf` `81` / 站点 `138`。`238` 行 ＝ `236` 个唯一文件名 ＋ `mistral_news.html` / `xai_news.html` 各重复 `1` 行。

**③ 本期 `000` / 缺口（`19` 个 `0` 字节文件 / `21` 行，全在站点侧；`HF` `81` 端点全 `200`、`or` `19` 端点全 `200`）：** `ag_pricing`、`cognition_blog`、`deepmind_blog`、`gblog_ai`、`grok_pricing`、`hn_front`、`lmarena`、`meta_ai_blog`、`meta_blog`、`mistral_news`（`×2`）、`mistral_news2`、`openai_chatgpt_pricing`（`301`）、`papers_hf`、`perplexity_blog`、`runway_news2`、`runway_news3`、`windsurf_pricing`、`windsurf_pricing2`、`xai_news`（`×2`）＝ `000` `20` 行（`18` 个文件）＋ `301` `1` 行（`1` 个文件）。**本期恢复 `200` 三个**：`aa_home`（`0 → 925,596`）、`ag_home`（`0 → 217,905`）、`runway_news`（`0 → 1,026,927`）；**本期新归零两个**：`ag_pricing`（`344,110 → 0`）、`gblog_ai`（`475,082 → 0`）；`devin_pricing` / `devin_changelog` 仍 `404`。**长期缺口**：`lmarena`（第 `42` 期）、`grok.com/pricing`（第 `30` 期）；`aa` 缺口**结束**（`110` 期为第 `8` 期）。

**④ `404` / `403` / `412` / `502` / `301`：** `404` ＝ `autoclaw_m11w5`–`m11w9`（各 `19,028` 字节）、`devin_changelog`（`581,948`）、`devin_pricing`（`504,315`）、`gh_touchanything`（`132`）、`ithome_ai`（`2,192`）、`qoder_events`；`403` ＝ `geekpark`（`110`）、`ms_ai_blog`（`5,209`）、`producthunt_ai`（`5,285`）；`412` ＝ `caict`（`2,472`）；`502` ＝ `leiphone`；`301` ＝ `openai_chatgpt_pricing`（`0` 字节）。

**⑤ 新信源抽样（用户 `T0–T4` 清单）：** 本期未扩大抽样，沿用 `098` 的 `27` 个抽样结论（`11` 个 `200`、`16` 个 `000`/`403`/`404`）；`aihot.news` 主站可读；本期新读的页面：`inclusionAI/Ling-3.3-flash` 详情、`zai-org/GLM-5.4` 三仓详情与 `?author=zai` / `?search=GLM-5.4` / 社区 `GGUF`、`nvidia` `Dory2.0-4B` 三仓详情、`tencent` `Hy4.1-flash` 两仓详情、`runway.com/news`（恢复）、`antigravity.google/`（恢复）与 `/pricing`（归零）、`aa_home`（恢复）、`deepseek` 价目页。

---

"""

CH9 = """## 九、来源与核查说明

**本期一手来源（按引用顺序）**：`openrouter.ai/api/v1/models`（全量 `491` 与 `max_price=0` / `:free` / `:batch` / `:tee` 子集，`id` 已落盘，`max_price=0` 同抓次取三次 `md5` 同值）；`hf-mirror.com/api/models/` 的 `27` 个跟踪单位与 `inclusionAI/Ling-3.3-flash`、`zai-org/GLM-5.4`（含 `-BF16` / `-FP8`）、`nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-{GGUF,NVFP4,BF16}`、`tencent/Hy4.1-flash` 与 `-INT4`、`meta-models/Muse-Glimmer-1.5-30B`、`Qwen/Qwen4-35B-A3B` 与 `-FP8`、`nvidia/Qwen4-35B-A3B-NVFP4`、`PrimeIntellect/INTELLECT-4` 与 `-BF16`、`nex-agi/Nex-IC` 与 `-Flash`、`nvidia/Nemotron-Labs-Cascade-3-30B-A3B`、`mistralai/NemoChonk-Nano-95B-A7B-Preview` 与 `-Flash-422B-A24B-Preview`、`google/embeddinggemma-biomed` 三仓、`deepseek-ai/DeepSeek-V4.1-Flash-1214`、`perplexity-ai/hydra-1-flash`、`PHANES-AI/TouchAnything-v2` 与 `TouchWAM-Pretrain`、`tencent/LIVoice-Simul-4B`、`XingChen-AGI/Xing-VL2.0-Decision-20261215`、`PhaiModelLab/Phai-M1`、`meituan-longcat/LongCat-2.5` 与 `-2.0`、`thinkingmachines/Inkling-2-Mini-Base`、`Amazon-FMR/Ergo` 系、`baidu/Unlimited-SVG`、`LumineResearch/Lumine2`、`inclusionAI/Ming-Image-0.2-Design`，以及 `?author=` 列表与 `?search=Qwen4-35B-A3B-GGUF&limit=200`；`aihot.news/free-tokens`（`194,847`）＋ 首页（`232,481`）；`freellm.net`（`148,127`）；`runway.com/pricing`（`1,196,167` / `1,041,312`，均半截）＋ `runway.com/news`（`1,026,927`）；`runware.ai/pricing`（`880,105`）；`fal.ai/happy-wan`（`533,513`）；`opencode.ai/docs/zen`（`135,702`）；`docs.qoder.com/zh/events/minimax-m4-discount` / `docs.qoder.cn/events/minimax-m4-discount`（`304,193` / `294,989`）；`antigravity.google/`（`217,905`）＋ `/pricing`（`0`）；`openai.com/index/introducing-gpt-6-3-astra/`（`583,856`）＋ `openai.com/pricing`（`864,697`）；`docs.devin.ai/desktop/models`（`746,611`）；`autoclaw.zhipuai.cn/blog/news`（`72,494`）；`www.minimaxi.com/pricing`（`289,188`）；`deepseek.com` 价目（`29,632`）；`OpenAI` `Skydive` 产品页（`430,522`）＋ 帮助中心（`115,858`）＋ `promo`（`75,580`）；`anthropic.com/pricing`（`1,490,893`）＋ `anthropic.com/news/claude-opus-5-6`（`554,476`）＋ 新闻列表（`349,867`）；`volcengine.com` 方舟模型列表双份（均 `1,997,096`）；`moonshot.html`（`367,871`）＋ `kimi.com` 博客列表（`292,818`）＋ 首页（`79,787`）。

**二手/聚合来源（已标注）**：`AIHOT`（羊毛页、首页，只作线索与转引）；`freellm.net`（第三方名录）；`IT之家` / `量子位` / `TechCrunch` / `The Verge` 等媒体索引（只作线索）；`WorkBuddy` 限免与 `Hy4.1 flash` 规格仍为 `IT之家` `12/24` 两条转述（媒体口径、未见官方页）；`Ling-3.3-flash` 的「1M Token / 智能指数 30 → 41 / 560B / 25B」仅是 `AIHOT` 首页转述（未取官方页与模型卡正文）；外部检索到的第三方讨论**未落盘、未直抓，本期不据此改写一手数字**。

**核查纪律**：① 每个数字都来自当次抓取的原文，**不做跨期相加、不做跨名单相减**；② `HF` 读数来自镜像（`huggingface.co` 本机 `000`，本期 `81` 端点全 `200`）；③ `downloads` 为近 `30` 天口径、**可负增长、可整批刷新、首日 `0` 不代表没人要**；④ 聚合器**只作方向证据，不作官方口径**；⑤ **页字节一律 `wc -c`、同抓次配对**；⑥ **「公告日」「仓的 `createdAt`」「上架日」三件事分开写**；⑦ **没取到的页写「未复核」，不写「没变化」**；⑧ **半截响应整次作废**（避坑 `468` / `475`）；⑨ **`pricing` 字典变动先拆「数字变动 / 仅删字段」；非价格字段再单列；`~` 别名与主行分列计数**（避坑 `459`）；⑩ **平台价与官方价分列**；⑪ **开源权重与免费 API 分四层核**；⑫ **同字节看 `md5`，同 `md5` 才写逐字节未变**；⑬ **`?author=` 列表与详情冲突以详情为准，并把接口名写出来**（`107` 期纠错第 `3` 条、避坑 `478`）；⑭ **免费池每期做集合 `in` / `out`**（避坑 `463`）；⑮ **`:batch` / `:tee` / `:free` / `~` 先归一化到主线再数模型**（避坑 `464` / `476`）；⑯ **同抓次两次字节不同 → 只写「第几份读到」**（避坑 `467` / `472`）；⑰ **`200` 不等于完整、截断份不进计数**（避坑 `468`）；⑱ **`expiration_date` 能加能删、不当截止日、不反推移除原因**（避坑 `469` / `471`）；⑲ **权威仓 / API 目录 / 下游平台三处分开写、不互证「免费」**（避坑 `473`）；⑳ **同一域名逐路径记状态码与字节，首页恢复不等于定价页可读**（避坑 `477`）。

**已知限制**：① `Hy4.1 flash` 的 `WorkBuddy` 限免仍只读到 `IT之家` `12/24` 两条转述，**未取到 `WorkBuddy` 官方页**；② `HF` 两仓 `license: other` → `tencent-hy-license` 未读 `LICENSE` 原文；③ `Runway` 两份 `pricing` 均半截（`1,196,167` / `1,041,312`），**本期无法复核任何横幅**；④ `antigravity.google/pricing` 本期 `000`，免费档 `$0/month` / `2` 个模型只能写「`110` 期读数」；⑤ `Ling-3.3-flash` 只有仓元数据（`71` 文件 / `564.47B`），**未读模型卡正文**，「1M 上下文 / 560B / 25B」为 `AIHOT` 转述；⑥ `GLM-5.4` 的 `license: other` 未读 `LICENSE` 原文、`quantization_config.modules_to_not_convert` `893` 项未逐项核；⑦ `Dory2.0-4B` 三仓列表与详情差 `27,402` / `32`，以详情为准；⑧ `Cascade 3` 详情 `1,104` vs 列表 `1,094`；⑨ `Devin` `pricing` / `changelog` 均 `404`，仍不可作条款依据；⑩ `Muse-Glimmer-1.5-30B` 详情 `1,972` vs 列表 `1,934`、trending `1,939`，以详情为准；⑪ 带小时的倒计时**保留上期小时位、只进天数**，不足一天的部分未逐行重算；⑫ `Skydive` 两页 `Updated` 相对时间为渲染值、未作条款证据；⑬ `meta-models/Muse-Ember` 仓取不到（`[]`），但 `OpenRouter` `meta/muse-ember` / `-1.1` 仍在目录，**两处不一致本期未解释**；⑭ `huggingface.co` 本机仍 `000`、`HF` 全部走 `hf-mirror.com`。

---

"""

FOOT = """### ④ 本期第四章脚注

**① 三态分布（按 `CSV` 逐行实算；`CSV` 本期已重跑，`@@TOTAL@@` 条与表体一致）**：

- **【A】已过期但状态仍非收口态：`@@A@@` 条（`110` 期 `45`，`@@D_A@@`）** —— 桶内最老的仍是 `腾讯老混元` 停服（`09-30`，**已过 `87` 天**，`Q04` 连续第 `81` 期未决）；`豆包工作 30 天订阅`（`10-17`，已过 `70` 天）、`腾讯智能体平台元器`（`10-29`，已过 `58` 天）；`fal HappyWan` 领取日 `12/21` 已过、行仍 `🟢` 生效中（页未撤、文案未改）；最年轻的仍是 `杭州全城 Coding`（`12-09`，已过 `17` 天）。**本期 A 桶无进出。**
- **【B】14 天内到期：`@@B@@` 条（`110` 期 `9`，`@@D_B@@`）** —— 六条 `12/31`（`Gemini 3.8 Flash`、`Moonshot K2`、`腾讯云 TokenHub`、`微信小程序`、`Hy4 flash` 工作台限免、`七牛云 Conatus`）＋ `Runway` 企业版（`1/1`，距今 `6` 天）＋ `OpenAI Skydive` 假期促销（`1/3`，距今 `8` 天）＋ `Anthropic` 假期用量翻倍（`1/4 08:00` 北京，距今 `9` 天）。**`12/31` 距今 `5` 天。**
- **【C】已结束：`@@C@@` 条（`110` 期 `9`，`@@D_C@@`）** —— `Qoder MiniMax M4`、`电信星辰 MaaS`、`Cognition Devin` 试用档、`MiniMax H3-Image` 旧版仍在；**本期 C 桶无进出**。
- **【D】无截止日：`@@D@@` 条（`110` 期 `233`，`@@D_D@@`）** —— `4.2` 补入 `0` 行（`80 → 80`）；无旧名归并。
- **【E】窗口外（>14 天）：`@@E@@` 条（`110` 期 `2`，`@@D_E@@`）** —— `腾讯混元` `Hy4.1 flash` · `WorkBuddy` 限时免费（`1/31`，距今 `36` 天）＋ `火山引擎` `Seedance 2.6 flash` 限时 `8` 折（`1/14`，距今 `19` 天）。
  **对账：`A@@A@@ + B@@B@@ + C@@C@@ + D@@D@@ + E@@E@@ = @@TOTAL@@`。** ✅ **`CSV` 按 `111` 表体重建，`@@TOTAL@@` 条与表体一致**；**`@@TOTAL@@ = 4.1 的 76 + 4.2 的 80 + 总账并入的 142`**；**`298 → @@TOTAL@@`（`4.1` 补入 `0`、`4.2` 补入 `0`，无删行）**。

**② 色标与状态双口径（按 `CSV` 实算，共 `@@TOTAL@@`）**：

- **色标（状态列行首）**：🟢`@@GREEN@@`（`110` 期 `223`，`@@GDIFF_P1@@`）/ 🟡`@@YELLOW@@` / ⚠`@@WARN@@` / 🟠`@@ORANGE@@` / ⚪`@@WHITE@@` / 🔴`@@RED@@` / 空`@@EMPTY@@` ＝ **`@@TOTAL@@`**
- **`classify()`（状态列语义）**：`live @@LIVE@@`（`110` 期 `222`，`@@LDIF_P1@@`）/ `pending @@PENDING@@` / `unclear @@UNCLEAR@@` / `switch @@SWITCH@@` / `over @@OVER@@` / `crit @@CRIT@@` ＝ **`@@TOTAL@@`**

**本期净变化：`live −1`、`🟢 −1`、`🟡 +1`（`4.2` 第 `38` 行 `Google Antigravity` 个人免费档由 `🟢` 改 `🟡`：`/pricing` 本期 `000`、未复核）；其余状态与色标全部不动。`0` 归档 / `0` 改期 / `0` 补入 / `0` 移出。**

**⚠️ `🟢` 与 `live` 差 `@@GDIFF@@`，第 `24` 期仍在 —— 结构性差额，不是错误。** 差额出在 `OpenCode DeepSeek V4.1 Flash` 那一行（状态列同时含「口径」与「存疑」，`classify()` 先命中 `unclear`，色标却是 `🟢`）。**处置：差额每期实跑、不当常数、不追改历史。**

**③ 逐行 diff（按行名对齐）**：

- **`4.1` 共 `76` 行（`76 → 76`，补入 `0` 行）**：**实质改写 `@@S41_SUB@@` 行**；**仅换数字 `@@S41_NUM@@` 行**（天数 `±1`、期数推进等）；**一字未动 `@@S41_SAME@@` 行**。**口径：带小时的短语保留上期小时位，只进天数**（第九章已知限制第 `11` 条）。
- **`4.2` 共 `80` 行（`80 → 80`，补入 `0` 行）**：**实质改写 `@@S42_SUB@@` 行**；**仅换数字 `@@S42_NUM@@` 行**；**一字未动 `@@S42_SAME@@` 行**。
- **`0` 归档 / `0` 改期 / `0` 补入 / `0` 移出**：**`4.1` `76 → 76`、`4.2` `80 → 80` → 总账 `222 → 222`、`CSV` `298 → 298`**。`OpenRouter` 免费档行读数 `491/17/14/18`（`110` 期 `489/17/14/18`）。

**④ `112` 期强制动作（`12` 条）**

1. **`491` 第 `1` 期**：全量是否再动、进 / 出各几条；`kimi-k3.2-flash` 的 `:batch` / `:tee` 是否出现、`is_open_weight` 是否仍 `false`、`hf_id` 是否补上；`hy4.1-flash:tee` 是否保留、`:tee` 是否再增（`22 → 23`）；五格（`17`/`14`/`18`/`94`/`22`）是否仍只 `:tee` 动；`:free 14` 与零价 `18` 是否仍逐条不变；`inkling` 同门六条是否仍在。
2. **同抓次 `15` 行变动第 `1` 期**：`v4-pro-0813` 三项 `+100.0%`（`$1.32` / `$3.96` / `$0.044`）与 `overrides` 被清空是否改回；`v4.1-flash` `$0.05` / `$0.24` / 缓存 `$0.018`（`+800.0%`）是否站稳；`1017` 三项再降后是否续动；`1214` `$0.02` / `$0.10` / `$0.018`；`qwen3.5-397b-a17b` `$0.5` / `$3.6` / `$0.3`；三行新增 `input_cache_read` 是否补进 `overrides` 各档；`1214` / `1017` 的 `max_completion_tokens` 是否守住 `943,718`、`muse-spark-open` 是否守住 `262,144` / `1,000,000`。
3. **`Ling-3.3-flash` 第 `1` 期**：`1,283` / `288` 是否起量、`71` 文件是否增；`license: mit` 与 `F8_E4M3` 是否不变；`OpenRouter` `inclusionai` 是否由 `4` 变 `5`（`ling-3.3` 进目录）；`?author=inclusionAI` 列表是否新增；`Ling-Harness` 是否单独建仓；`AIHOT`「1M / 30 → 41」是否被官方页证实。
4. **`HF` 回补第 `15` 期**：`27` 单位 `−158,105` 后方向；`Qwen4-35B-A3B` `+36,071`、`MiniCPM5-GGUF` `+34,176` 是否续涨；`Ternary` `−250,476` 是否续跌；`Hy4` 全族 `54,035`（`−196`）、`Hy4` 点赞 `205` 是否续涨；`ERNIE` Preview 三仓点赞 `0` 变后是否动；`likes` 零下跌是否保持。
5. **`Qwen4` 的 `GGUF`**：`144,590,476` 是否续涨；`unsloth` `45,416,287` 是否续涨、倍数 `82.24×`；`200` 条集合是否仍 `21` 进 `21` 出；主仓 `552,260` / `-FP8` `523,159` 是否续涨；主仓 `likes` 详情 `11,769` vs 列表 `11,730` / `11,746` 两口径差是否收敛。
6. **`GLM-5.4` 第 `3` 期**：主仓 `11,852` / `893`、`BF16` `15,294` / `63`、`FP8` `4,590` / `21` 走势；`?author=zai` `30` 条、`?search=GLM-5.4` `30` 条（由 `40` 回落）是否再降；社区 `GGUF` `15` 条是否续增（首位 `AtomicChat/…Uncensored-GSQ-RCO-GGUF` `37,926` / `143`）；`OpenRouter` 是否仍 `$1.4` / `$4.4`。
7. **`Dory2.0-4B` 第 `5` 期**：详情 `83,656`/`352`、`2,442`/`58`、`5,417`/`234` 是否动；列表 `58,433`/`330` 等是否追上详情（差 `27,402` / `32`）；`OpenRouter` 是否出现 `id`。
8. **`Hy4.1 flash` 第 `4` 天**：`4,769` / `376` 与 `3,444` / `38` 是否续涨；`?author=tencent` 列表 `2,967` / `2,373` 是否追上详情；`:tee` 是否带量；`WorkBuddy` 限免官方页是否出现；`OpenCode` 展示名是否再改。
9. **`AIHOT` `57` / `¥808` 第 `2` 期**：`57` / `¥808` 是否再变；`Offer` 是否再有进出；核实日是否整批转 `12/26` 后停在 `12/26`；`12/31` 六张到期卡是否开始撤；`微信小程序`（`12/23`）、`七牛云`（`12/25`）两张老核实日卡是否转；首页 `232,481` 是否续起。
10. **`freellm.net` `530/263/31/454`**：`Free & Online` `−42` 是否续跌；`Models Tracked` 是否续涨；`Providers 31` 是否破；页 `148,127` 是否续变。
11. **`Runway` / `Runware` / `fal` / `OpenCode` / `Qoder`**：`Runway` 两份 `pricing` 是否恢复完整（`1,196,167` / `1,041,312` 是否变）、`runway_news` 是否保持 `200`、`promoBanners` 是否仍 `1`；`Runware` `462` 是否再涨、`880,105` 是否续降；`fal` `12/21` 已过第 `6` 天、`2` 段第 `20` 次复核、页 `533,513`；`OpenCode` `135,702` 同字节同 `md5` 是否打破、`10` 个 `id` 是否仍不变；`Qoder` 到期第 `14` 天是否摘页。
12. **`Antigravity` / `ag_home` / `Astra` / `Devin` / `MiniMax` / `AutoClaw` / `Skydive` / 火山 + 长期缺口**：`/pricing` 是否恢复 `200`（`ag_home` 已恢复、`gblog_ai` 新归零）；`Astra` 第 `16` 天 `Free` 是否出现；`Devin` `746,611` 与 `pricing 404` 第 `17` 期；`MiniMax M4` 第 `23` 天、第三方 `6,060` 是否再涨、`clientVersion` 是否再升；`AutoClaw` `M11W8` 第 `13` 天 / `M11W9` 第 `11` 天；`Skydive` 第 `8` 天；`Seedance 2.6 flash` `8` 折第 `4` 天（个人 `1/14` 距今 `18` 天）；`volcengine` 双份同字节但 `md5` 不同是否续；长期缺口 `lmarena`（第 `43` 期）/ `grok`（第 `31` 期）/ `0` 字节文件 `19` 个重数。

---

"""
