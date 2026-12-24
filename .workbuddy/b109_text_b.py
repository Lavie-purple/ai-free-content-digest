# -*- coding: utf-8 -*-
"""109 期正文后部：CH5 / CH6 / CH7 / CH8 / CH9 / FOOT。"""

CH5 = """## 五、本期纠错清单（对 108 期）

1. **`108` 期 4.2「腾讯 `Hy4 flash` 进入 `OpenRouter`」行把 `109` 期的降后价写进了 `108` 期。** 该行写「标价：输入 `$0.035` / 输出 `$0.1405`；按 `7.1` 折算，正好是官方 `0.5` 元 / `2` 元的一半 → `TokenHub` 的 `5` 折被写进标价」—— 但 `108` 期同抓次 `or_all.json` 里 `tencent/hy4-flash` 实为 **`$0.07` / `$0.281` / `$0.003`**（按 `7.1` 折算 ≈ `0.5` 元 / `2` 元，**是原价**）；`109` 期同抓次才三项各 `−50.0%` 到 `$0.035` / `$0.1405` / `$0.0015`。**处置：`109` 期 4.2 行与第一章第 `2` 节都写「`109` 期降后才是官方价五折」，4.2 行注明「`108` 期曾误写」；百分比与折算一律以同抓次落盘 JSON 为准，不沿用上期结论。**
2. **`108` 期 4.2 `AIHOT` 行写「页内 `12月23日` 字符串 `47` 次 ≠ 核实日 `43` 张（差 `4`，第五章第 `3` 条）」—— 引用错位：`108` 期第五章第 `3` 条讲的是 `?author=` / `?search=` / 详情三口径，不是 AIHOT 核实日差额。** `108` 期纠错清单里没有 AIHOT 这一条。**处置：`109` 期起核实日差额直接写在第二章第 `1` 节（`12月24日核实` `45` 次 vs 逐卡 `38` 张、差 `7`），4.2 行改指「第二章第 `1` 节」，不再指向纠错编号。**
3. **`108` 期（承 `107` 期写法）第八章第 `②` 条把端点分组写成「`or` `18` / `hf` `77` / 站点 `138`」—— 按 URL 分组应为 `or` `20` / `hf` `77` / 站点 `136`。** `free_models_json.json` 与 `openrouter_prompt0.json` 两个 OpenRouter 端点文件名不带 `or_` 前缀，被前缀计数算进了站点侧；`233` 总数本身没错（`233` 行 ＝ `231` 个唯一文件名 ＋ `mistral_news` / `xai_news` 各 `1` 条重复）。**处置：`109` 期起第八章按 URL 写「`or` `20`（`18` 个 `or_` 前缀 ＋ `2` 个 OpenRouter JSON）/ `hf` `77` / 站点 `136`」，并在第 `②` 条注明重复项。**
4. **`108` 期第一章第 `5` 节把 `Skydive` 两页计数混列且未标页面。** 原文写「`January 2, 2027`（促销页 `4` 处 / 帮助页 `2` 处）、`one hour each week` `2` 处、`10 a.m. PT` `4` 处、`automatically` `2` 处、`need to sign up` `2` 处、`60 minutes` `2` 处逐项同值」—— 其中 `10 a.m. PT` `4` 处是**促销页**、`automatically` `2` 处是**促销页**（帮助页 `4` 处）、`60 minutes` `2` 处是**帮助页**（促销页 `0` 处），六个计数混了两个页面。**处置：`109` 期起两页计数逐页分列（第一章第 `5` 节、4.1 行），不再混列。**

---

"""

CH6 = """## 六、避坑提示（本期补入 4 条：467–470）

- **`467` 同一 URL 同抓次两次抓取字节不同 → 该抓次页面不稳定，只写「本抓次未读到」，不写「活动下架」；同批词频一起归零，先怀疑整站改版。** 本期 `Runway` 同抓次两次抓取 `1,229,552` / `1,261,568`（差 `31,616`），`promoBanners` `1 → 0`、`Kling 4.0` `5 → 0`、`November` `8 → 0`、`25% off` `6 → 0`、`through November 30` `2 → 0`、`Sign by 12/31` `4 → 0`、`up to 2 months` `4 → 0` **同一批归零**，可见 diff 是整站导航改版。**判据：① 同抓次两次字节不同 → 本次只作「未读到」；② 同批词频一起归零 → 先当改版、不当撤活动；③ `Kling 4.5` `5` / `Seedance 2.6` `4` 仍在，说明页面本身还在；④ 活动是否结束看下期是否恢复单值 + 是否再读到。**
- **`468` `200` 不等于完整：同一页面两份抓取长度差 `90` 万字节时，以完整份为准、截断份不进计数。** 本期 `volcengine.html` `1,096,849`、`volcengine_free.html` `1,996,494`（同一页面、同抓次），差 `899,645` 字节；`volcengine.html` 状态码仍是 `200`。**`200` 只说明拿到了响应，不说明拿全了** —— 火山相关计数（`Seedance 2.6 flash` `8折` `12` 处、`2027 年 1 月 14 日` `2` 处、`1 月 31 日` `2` 处）全部取自 `volcengine_free.html`，截断份只写「读过」。**同一页面两份差异 > 10% 就按截断处理。**
- **`469` `expiration_date` 会被撤销：目录字段既能加也能删，更不能当截止日。** 本期 `OpenRouter` 的 `z-ai/glm-5.3:free` 与 `~z-ai/glm-latest:free` 在 `108` 期刚被加上 `expiration_date 2027-01-07`（当时全量 `24 → 28`），本期两条一起变 `null`（全量 **`28 → 26`**）；同时 `muse-ember` 的 `is_moderated` 由 `true → false`、`max_completion_tokens 943,718 → 524,288`。**接避坑 `465`：`expiration_date` 加了不代表要到期、撤了也不代表延期 —— 它不入 `4.1`、不写成「免费到期」，免费池是否关闭只看下一期 `:free` 集合。**
- **`470` 新开源首日 `downloads` 个位数、`likes` 已三位数：首日两字段不可互校。** 本期 `tencent/Hy4.1-flash` `downloads 6` / `likes 176`、`-INT4` `2` / `13`；`likes` 已经三位数而下载只有个位数 —— 因为 `downloads` 是 `30` 天滚动窗口（仓 `created 12/22`、首日刚开），`likes` 更接近实时（`108` 期纠错口径）。**写法：两个字段各自给数、都标「首日读数」，不写「下载少所以没人要」、不拿 `likes ÷ downloads` 算热度**（接避坑 `453`）。

---

"""

CH7 = """## 七、按任务选型速查（延续 108 期 · 本期改 `22` 行）

| 你想要 | 选这个 | 本期变化 | 边界 |
| --- | --- | --- | --- |
| **零成本调 API、要免费池** | `OpenRouter` `:free` 池 | **`14` 条逐条不变（`zero diff` / `free diff` 均空）；全量 `488 → 490`（进 `2` / 出 `0`，两条都是付费行）；五格 `17/14/18/94/21` 全平** | **`max_price=0 17` 含 `lyria` 三条；`prompt=0 18` 还含 `openrouter/free`；看同门回归先比 `id` 全文** |
| **想用混元新 Flash、要免费额度** | `腾讯混元 Hy4.1 flash` · `WorkBuddy` | **限时免费至 `2027-01-31`（媒体转述；按 `12/24` 距今 `38` 天）；已接入 `WorkBuddy` / 元宝 / `ima` / 企业微信 / `QQ` 等** | **产品内限免、不是 API 免费；未取到 `WorkBuddy` 官方页；媒体口径** |
| **想调 `Hy4.1 flash` API** | `openrouter.ai` 的 `tencent/hy4.1-flash` | **`$0.035` / `$0.1405`、缓存 `$0.0015`、`1M`、`is_open_weight true`、`19` 个参数、`created 12/24 04:01 UTC` 窗口内** | **与 `hy4-flash` 同价、`hy4-flash` 未下架；汇率 `7.1` 是本报假设** |
| **便宜调 DeepSeek 新 Flash** | `openrouter.ai` 的 `1214` / `1214:batch` / `1214:tee` | **`1214` 输入 `−41.2%` / 输出 `−78.3%` / 缓存 `+50.0%`；`:batch` `−10.3%` / `−10.7%` / 缓存 `−50.0%`；`:tee` `−61.8%` / `−21.4%` / 缓存 `−97.3%`；`1017:tee` 降到同价** | **同抓次 `19` 行里 `3` 行是别名；`1017` 主线只动缓存；平台价单期快照** |
| **按官方价核 DeepSeek** | `docs.deepseek.com` 价目页 | **`29,608` / `113,924` 两页逐字节同值（`md5` 同）** | **闲时 / 峰时价与缓存价未动** |
| **30B 开源多模态、单卡本地跑** | `meta-models/Muse-Glimmer-1.5-30B` | **`45,627`（`+9,048`）/ `1,717` 赞（`+189`）；同族 `GGUF` `1,389,125`（`+195,278`）、`8` 仓合计 `1,655,525`、`30.4×`** | **`Apache-2.0`；`OpenRouter` `$0.30`/`$1.20`；`downloads` 近 `30` 天滚动** |
| **新开源、要 `:free` 同日可调** | `prime-intellect/intellect-4` / `:free` | **`2,282`（`+646`）/ `242` 赞（`+32`）；`INTELLECT-4-BF16` `397`（`+128`）/ `6`（`+1`）；`:free` `$0`/`$0` 不变** | **`MIT`；`:free` 仍在池；两仓 `lastModified 12/22 17:26–17:27Z` 未再动** |
| **半导体 IC 设计 agent** | `nex-agi/Nex-IC` | **`404`（`+90`）/ `11` 赞（`0`）；`$0.60`/`$2.40`、`262K` 不变；同族 `Nex-IC-Flash` `178`（`+38`）/ `10`** | **`MIT`；约 `749B`；`Nex-IC-Flash` 为 `license: other`** |
| **NVIDIA 新 MoE 开源** | `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` | **`14,012`（`+2,668`）/ `971` 赞（`+111`）；`lastModified 12/23 22:19Z` 窗口内；`40` 文件（`+9`）** | **`openmdw-1.1` 须读原文；本抓次 `OpenRouter` `490` 条仍无 id；详情 `971` vs 列表 `915`** |
| **NVIDIA 4B 级小模型** | `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B` | **第 `2` 期三仓（列表口径）：`GGUF` `3,037`/`117`、`NVFP4` `339`/`23`、`BF16` `645`/`101`；合计 `4,021`/`241`** | **`license: other`；本期未补抓详情；`OpenRouter` 未见对应 id** |
| **要便宜的开源 `:free` 国产档** | `z-ai/glm-5.3:free` | **仍在 `:free 14` 池内，`$0`/`$0`、`1M`；`expiration_date 2027-01-07` 本期被撤销（全量 `28 → 26`）** | **随时可摘；目录字段能加能删、不入 `4.1`（避坑 `469`）** |
| **监控平台侧价格 / 字段变动** | `OpenRouter` 全量 `pricing` | **`18` 行数字变动 + `1` 行仅字段（`muse-ember` 删两个字段）；`12` 处非价格字段；`is_moderated` `146 → 145`、`expiration_date` `28 → 26`、`is_open_weight` `193 → 194`** | **数字 / 字段分列；`19` 行里 `3` 行是别名（避坑 `459`）** |
| **一键跑 `Qwen4`（`4-bit`）** | `unsloth/Qwen4-35B-A3B-GGUF` | **`42,293,579`（`+1,128,704`）；`GGUF` 合计 `131,584,602`（`+5,006,873`、进 `25` / 出 `25`）；`85.2×`** | **`limit=200` 是下界；三分量全正；`unsloth` 点赞 `4,735`（`+94`）** |
| **搬官方权重、要可审计** | `Qwen/Qwen4-35B-A3B` | **`496,288`（`+20,614`）/ `11,545` 赞（`+217`）；`-FP8` `481,460`（`+12,871`）/ `1,149`（`+1`）** | **`downloads` 近 `30` 天口径；主仓 `likes` 详情 `11,545` vs `?author=Qwen` 列表 `11,512`** |
| **医疗影像/文本离线检索** | `google/embeddinggemma-biomed` | **第 `7` 天 `2,017`（`+170`）/ `377` 赞（`+50`）；`GGUF` 仓 `3,386`（`+143`）；三仓续涨** | **`HAI-DEF Terms`（`license: other`）；分数官方自报** |
| **最强国产旗舰、但只能调 API** | **MiniMax `M4`** | **第 `20` 天官方仓仍无；第三方 `5` 仓 `5,697`（`+153`）/ `6` 赞（`0`）** | **第三方仓是社区蒸馏；无开源时间表** |
| **要一个 `$0` 的浏览器 agent 额度** | `Google Antigravity` 个人免费档 | **`/pricing` 第 `10` 期 `200`（`344,110`、`−685`）；免费档 `$0/month` ＋ `2` 个模型；`ag_home` 新归零** | **配额仍无数字（第 `31` 期）；可见 diff 为语言选择 / 导航** |
| **要一个「替你在电脑上点」的免费时长** | `OpenAI Skydive` 假期促销 | **`ChatGPT Plus`（EEA / 英国 / 瑞士除外）或 `Business` 标准席每周 `60` 分钟 `Default` 速度免费，到 `2027-01-02 10:00 PT`（第 `5` 天条款未改）** | **自动灰度、无需报名；`macOS 26+` / Windows；帮助页 `+697` 只改相对时间** |
| **写代码、要平台内免费模型** | `OpenCode` `-free` 池 | **唯一 `id` `11 → 10`（`subq-savant-1.4-free` 出池）；页 `135,702`（`−407`）；`hy4-flash-free` 展示名改 `Hy4.1 flash Free`（`id` 未变）** | **`limited time` 无结束日；改名不算进出池（避坑 `463` 同族）** |
| **国内免费额度、要一页看全** | `AIHOT` Token 羊毛 | **`57` 项（`0`）/ `¥811`（`0`）/ 页 `195,024`（`+455`）；`1` 进 `1` 出（同一张卡改名 `Hy4 flash → Hy4.1 flash`）；核实日 `12/24` `38` 张** | **折算自报、不配平；卡册 `57` 张；字符串 `45` 次 vs 卡 `38` 张** |
| **视频/图像分发层促销** | `Runway` / `Runware` | **`Runway` `1,229,552`（`−122,157`）：过期横幅全摘、同抓次两次字节不同（`1,229,552` / `1,261,568`）；`Runware` `881,731`（`−80`）、`461 priced models`、`pruna` `17`** | **只写「本抓次未读到」、不写活动下架（避坑 `467`）；分发层页** |
| **阿里 HappyWan 免费段** | `fal.ai/happy-wan` | **`2` 段第 `17` 次复核仍在；`250` 段领取日 `12/21` 已过第 `3` 天（文案未撤）；页 `532,728`（`+1,380`、可见文本 diff 为空）** | **`5` 折不是免费；仅 `480p`；额度不结转** |
| **查一次性限时表 / 已过期清单** | 本期 `4.1`（`76` 行） | **`Qoder` 到期第 `11` 天（`.com` `304,124` / `.cn` `294,923`）；`12/31` 距今 `7` 天；`Skydive` `1/3` 距今 `10` 天；新增 `Hy4.1 flash` · `WorkBuddy` 限免 `1/31` 距今 `38` 天** | **带小时短语保留上期小时位、只进天数；`Devin pricing 404` 第 `14` 期；`fal` 领取日 `12/21` 已过仍在 `4.1`** |

---

"""

CH8 = """## 八、本期信源体系更新

**① 本期主抓（窗口 `12/23 12:40 → 12/24 18:40`）：** `openrouter.ai/api/v1/models` 全量 `490` ＋ 四切片（`?max_price=0` 同抓次取两次，`md5` 同值）＋ `q=minimax-m4` / `q=muse-ember` / `q=particle` 等单查；`hf-mirror.com` 的 `27` 单位详情 ＋ `Muse-Glimmer-1.5-30B`、`INTELLECT-4`、`Nex-IC`、`Cascade 3`、`NemoChonk` 两仓、`embeddinggemma-biomed` 三仓、`DeepSeek-1214`、`hydra-1-flash` 单列仓 ＋ `?search=Qwen4-35B-A3B-GGUF&limit=200` ＋ `?author=` 列表（`meta-models` / `PrimeIntellect` / `nex-agi` / `baidu` / `nvidia` / `tencent` / `mistralai` / `tmlab`）＋ 补抓 `tencent/Hy4.1-flash` 与 `-INT4` 详情 ＋ `?search=Hy4.1`；`aihot.news/free-tokens`（`195,024`）＋ 首页（`245,893`）；`freellm.net`（`153,330`）；`runway.com/pricing`（`1,229,552`，同抓次第二次 `1,261,568`）；`runware.ai/pricing`（`881,731`）；`fal.ai/happy-wan`（`532,728`）；`opencode.ai/docs/zen`（`135,702`）；`docs.qoder.com/zh/events/minimax-m4-discount` / `docs.qoder.cn/events/minimax-m4-discount`（`304,124` / `294,923`）；`antigravity.google/pricing`（`344,110`）＋ `antigravity.google/`（`000`）；`openai.com/index/introducing-gpt-6-3-astra/`（`584,041`）＋ `openai.com/pricing`（`864,706`）；`docs.devin.ai/desktop/models`（`744,660`）；`autoclaw.zhipuai.cn/blog/news`（`72,494`）；`www.minimaxi.com/pricing`（`289,188`）；`deepseek.com` 价目与新闻页（`29,608` / `113,924`）；`OpenAI` `Skydive` 产品页（`431,246`）＋ 帮助中心 `Using Skydive on Mac and Windows`（`115,446`）＋ `Skydive holiday promo`（`75,581`）；`anthropic.com/pricing`（`1,490,893`）＋ `anthropic.com/news/claude-opus-5-6`（`554,476`）＋ 新闻列表（`349,867`）；`moonshot.html`（`367,862`）＋ `kimi.com` 博客列表（`296,816`）＋ 首页（`79,665`）；`volcengine` 方舟模型列表完整份 `volcengine_free.html`（`1,996,494`）；`IT之家` `12/24 12:49`（`ithome_hy41.html`）与 `12/24 14:44`（`ithome_wb_hy41.html`）；`qwen` / `anthropic` / `cursor` / `copilot` / `glm` / `sf` 等一手页。

**② 端点清单：** 本期 **`233` 个端点**（`108` 期同为 `233`，端点清单未增删）：按 URL 分组 **`or` `20`**（`18` 个 `or_` 前缀 ＋ `free_models_json.json` / `openrouter_prompt0.json` 两个 OpenRouter JSON）/ **`hf` `77`** / **站点 `136`**（`108` 期写的「`or` `18` / 站点 `138`」是按文件名前缀计，见第五章第 `3` 条）。`233` 行 ＝ `231` 个唯一文件名 ＋ `mistral_news.html` / `xai_news.html` 各重复 `1` 条（两条重复是 `108` 期起就有的 `mistral_news2` / `xai_news2` 之外的重复登记）。

**③ 本期 `000` / 缺口（`19` 个 `0` 字节文件，全在站点侧；`HF` `0` 个）：** 站点 `19` ＝ `aa_home`、`ag_home`、`cognition_blog`、`grok_pricing`、`hn_front`、`lmarena`、`meta_ai_blog`、`meta_blog`、`mistral_news`（`×2`）、`openai_chatgpt_pricing`（`301`）、`papers_hf`、`perplexity_blog`、`runway_news`（`×2`）、`runway_news3`、`windsurf_pricing`（`×2`）、`xai_news`。其中 `000` 状态 `20` 次 / `18` 个文件（`mistral_news` 与 `xai_news` 各重复 `1` 次）、`301` `1` 个（`openai_chatgpt_pricing`）。**本期恢复 `200` 一个**：`gblog_ai`（`475,080`）；**本期新归零两个**：`ag_home`（`244,683 → 0`）、`runway_news3`（`833,852 → 0`）；`devin_pricing` 与 `devin_changelog` 仍 `404`。**长期缺口**：`lmarena`（第 `40` 期）、`grok.com/pricing`（第 `28` 期）、`aa`（第 `7` 期缺口复核）。

**④ `404` / `403` / `412` / `429` / `301`：** `404` ＝ `autoclaw_m11w5`–`m11w9`（各 `19,028` 字节）、`devin_changelog`（`581,948`）、`devin_pricing`（`504,315`）、`gh_touchanything`（`132`）、`ithome_ai`（`2,192`）、`leiphone`（`1,289`）、`qoder_events`（`118,782`）；`403` ＝ `geekpark`（`110`）、`ms_ai_blog`（`5,209`）、`producthunt_ai`（`5,286`）；`412` ＝ `caict`（`2,424`）；`429` ＝ `hf_papers`（`59,648`）；`301` ＝ `openai_chatgpt_pricing`（`0` 字节）。

**⑤ 新信源抽样（用户 `T0–T4` 清单）：** 本期未扩大抽样，沿用 `098` 的 `27` 个抽样结论（`11` 个 `200`、`16` 个 `000`/`403`/`404`）；`aihot.news` 主站可读；本期新读的页面：`IT之家` 两条 `Hy4.1 flash` 稿（`ithome_hy41.html` `26,061`、`ithome_wb_hy41.html` `23,927`）、补抓 `hf-mirror.com/api/models/tencent/Hy4.1-flash` 与 `…-INT4` 两仓详情（`26,500` / `27,946`）、`?search=Hy4.1`（`1,580`）；`volcengine.html` 截断（避坑 `468`）。

---

"""

CH9 = """## 九、来源与核查说明

**本期一手来源（按引用顺序）**：`openrouter.ai/api/v1/models`（全量 `490` 与 `max_price=0` / `:free` / `:batch` / `:tee` 四个子集，`id` 已落盘，`max_price=0` 同抓次取两次 `md5` 同值）；`hf-mirror.com/api/models/` 的 `27` 个跟踪单位与 `tencent/Hy4.1-flash`、`tencent/Hy4.1-flash-INT4`、`meta-models/Muse-Glimmer-1.5-30B`、`PrimeIntellect/INTELLECT-4`、`nex-agi/Nex-IC`、`nvidia/Nemotron-Labs-Cascade-3-30B-A3B`、`mistralai/NemoChonk-Nano-95B-A7B-Preview`、`…-Flash-422B-A24B-Preview`、`google/embeddinggemma-biomed`、`litert-community/embeddinggemma-biomed-740m-litert-lm`、`ggml-org/embeddinggemma-biomed-GGUF`、`deepseek-ai/DeepSeek-V4.1-Flash-1214`、`perplexity-ai/hydra-1-flash`、`PHANES-AI/TouchAnything-v2`、`PHANES-AI/TouchWAM-Pretrain`，以及 `?author=` 列表与 `?search=Qwen4-35B-A3B-GGUF&limit=200`；`aihot.news/free-tokens`（`195,024`）＋ 首页（`245,893`）；`freellm.net`（`153,330`）；`runway.com/pricing`（`1,229,552` / 同抓次 `1,261,568`）；`runware.ai/pricing`（`881,731`）；`fal.ai/happy-wan`（`532,728`）；`opencode.ai/docs/zen`（`135,702`）；`docs.qoder.com/zh/events/minimax-m4-discount` / `docs.qoder.cn/events/minimax-m4-discount`（`304,124` / `294,923`）；`antigravity.google/pricing`（`344,110`）；`openai.com/index/introducing-gpt-6-3-astra/`（`584,041`）＋ `openai.com/pricing`（`864,706`）；`docs.devin.ai/desktop/models`（`744,660`）；`autoclaw.zhipuai.cn/blog/news`（`72,494`）；`www.minimaxi.com/pricing`（`289,188`）；`deepseek.com` 价目页与新闻页（`29,608` / `113,924`）；`OpenAI` `Skydive` 产品页（`431,246`）＋ 帮助中心 `Using Skydive on Mac and Windows`（`115,446`）＋ `Skydive holiday promo`（`75,581`）；`anthropic.com/pricing`（`1,490,893`）＋ `anthropic.com/news/claude-opus-5-6`（`554,476`）＋ `anthropic.com/news`（`349,867`）；`volcengine.com` 方舟模型列表完整份 `volcengine_free.html`（`1,996,494`）；`moonshot.html`（`367,862`）＋ `kimi.com` 博客列表（`296,816`）＋ 首页（`79,665`）；`IT之家` 两条 `Hy4.1 flash` 稿（`12/24 12:49`、`12/24 14:44`）。

**二手/聚合来源（已标注）**：`AIHOT`（羊毛页、首页，只作线索与转引）；`freellm.net`（第三方名录）；`IT之家` / `量子位` / `TechCrunch` / `The Verge` 等媒体索引（只作线索）；`IT之家` 两条 `Hy4.1 flash` 稿是本期 `WorkBuddy` 限免与模型规格的**唯一来源（媒体转述、未见官方页）**；外部检索到的第三方讨论**未落盘、未直抓，本期不据此改写一手数字**。

**核查纪律**：① 每个数字都来自当次抓取的原文，**不做跨期相加、不做跨名单相减**；② `HF` 读数来自镜像（`huggingface.co` 本机 `000`，本期 `77` 端点全 `200`）；③ `downloads` 为近 `30` 天口径、**可负增长、可整批刷新、首日 `0` 不代表没人要**；④ 聚合器**只作方向证据，不作官方口径**；⑤ **页字节一律 `wc -c`、同抓次配对**；⑥ **「公告日」「仓的 `createdAt`」「上架日」三件事分开写**；⑦ **没取到的页写「未复核」，不写「没变化」**；⑧ **半截响应整次作废**；⑨ **`pricing` 字典变动先拆「数字变动 / 仅删字段」；非价格字段再单列；`~` 别名与主行分列计数**（避坑 `459`）；⑩ **平台价与官方价分列**；⑪ **开源权重与免费 API 分四层核**；⑫ **同字节看 `md5`，同 `md5` 才写逐字节未变**；⑬ **`?author=` 列表与详情冲突以详情为准，并把接口名写出来**（`107` 期纠错第 `3` 条）；⑭ **免费池每期做集合 `in` / `out`**（避坑 `463`）；⑮ **`:batch` / `:tee` / `:free` / `~` 先归一化到主线再数模型**（避坑 `464`）；⑯ **同抓次两次字节不同 → 只写「未读到」**（避坑 `467`）；⑰ **`200` 不等于完整、截断份不进计数**（避坑 `468`）；⑱ **`expiration_date` 能加能删、不当截止日**（避坑 `469`）；⑲ **新开源首日 `downloads` 与 `likes` 不互校**（避坑 `470`）。

**已知限制**：① `Hy4.1 flash` 的模型规格、定价与 `WorkBuddy` 限免只读到 `IT之家` 两条转述（`12:49` / `14:44`），**未取到腾讯混元官方页正文、未取到 `WorkBuddy` 官方页**（`hunyuan.html` `6,318` 字节同字节、`md5` 变）；② `HF` 两仓 `license: other` → `tencent-hy-license` 未读 `LICENSE` 原文，商用门槛未核；③ `Runway` 同抓次两次抓取字节不同（`1,229,552` / `1,261,568`），过期横幅「未读到」只代表该抓次；④ `volcengine.html` 截断（`1,096,849`），火山计数只取 `volcengine_free.html`（`1,996,494`）；⑤ `Dory2.0-4B` 三仓为 `?author=nvidia` 列表口径、本期未补抓详情；⑥ `AIHOT` 首页窗口内条目只作线索，未取一手页；⑦ `Qwen4` `GGUF` 合计为 `limit=200` 打满的下界，集合进 `25` / 出 `25`；⑧ `Muse Glimmer` 同族 `8` 仓合计取 `?author=meta-models` 一份清单逐仓相加（`1,655,525`）、`likes` 三口径不同（详情 `1,717` / `?author` `1,651`）；⑨ `Cascade 3` `likes` 详情 `971` vs 列表 `915`、`Nvidia` 列表 `trending` `954`；⑩ `Devin` `pricing` / `changelog` 均 `404`，仍不可作条款依据；⑪ 带小时的倒计时**保留上期小时位、只进天数**，不足一天的部分未逐行重算；⑫ `Skydive` 两页 `Updated` 相对时间为渲染值、未作条款证据；⑬ `huggingface.co` 本机仍 `000`、`HF` 全部走 `hf-mirror.com`；⑭ `ag_home` 本期 `000`，`Antigravity` 只有 `/pricing` 一个口径。

---

"""

FOOT = """### ④ 本期第四章脚注

**① 三态分布（按 `CSV` 逐行实算；`CSV` 本期已重跑，`@@TOTAL@@` 条与表体一致）**：

- **【A】已过期但状态仍非收口态：`@@A@@` 条（`108` 期 `45`，`@@D_A@@`）** —— 桶内最老的仍是 `腾讯老混元` 停服（`09-30`，**已过 `85` 天**，`Q04` 连续第 `79` 期未决）；`豆包工作 30 天订阅`（`10-17`，已过 `68` 天）、`腾讯智能体平台元器`（`10-29`，已过 `56` 天）；`fal HappyWan` 领取日 `12/21` 已过、行仍 `🟢` 生效中（页未撤、文案未改）；最年轻的仍是 `杭州全城 Coding`（`12-09`，已过 `15` 天）。**本期 A 桶无进出。**
- **【B】14 天内到期：`@@B@@` 条（`108` 期 `9`，`@@D_B@@`）** —— 六条 `12/31`（`Gemini 3.8 Flash`、`Moonshot K2`、`腾讯云 TokenHub`、`微信小程序`、`Hy4 flash` 工作台限免、`七牛云 Conatus`）＋ `Runway` 企业版（`1/1`，距今 `8` 天）＋ `OpenAI Skydive` 假期促销（`1/3`，距今 `10` 天）＋ `Anthropic` 假期用量翻倍（`1/4 08:00` 北京，距今 `11` 天）。**`12/31` 距今 `7` 天。**
- **【C】已结束：`@@C@@` 条（`108` 期 `9`，`@@D_C@@`）** —— `Qoder MiniMax M4`、`电信星辰 MaaS`、`Cognition Devin` 试用档、`MiniMax H3-Image` 旧版仍在；**本期 C 桶无进出**。
- **【D】无截止日：`@@D@@` 条（`108` 期 `231`，`@@D_D@@`）** —— `4.2` 补入 `1` 行（`78 → 79`：`腾讯混元` `Hy4.1 flash` 开放权重）；无旧名归并。
- **【E】窗口外（>14 天）：`@@E@@` 条（`108` 期 `1`，`@@D_E@@`）** —— **本期新增 `1` 条：`腾讯混元` `Hy4.1 flash` · `WorkBuddy` 限时免费（`1/31`，距今 `38` 天）**；`火山引擎` `Seedance 2.6 flash` 限时 `8` 折（`1/14`，距今 `21` 天）仍在 E。
  **对账：`A@@A@@ + B@@B@@ + C@@C@@ + D@@D@@ + E@@E@@ = @@TOTAL@@`。** ✅ **`CSV` 按 `109` 表体重建，`@@TOTAL@@` 条与表体一致**；**`@@TOTAL@@ = 4.1 的 76 + 4.2 的 79 + 总账并入的 142`**；**`295 → @@TOTAL@@`（`4.1` 补入 `1`、`4.2` 补入 `1`，无删行）**。

**② 色标与状态双口径（按 `CSV` 实算，共 `@@TOTAL@@`）**：

- **色标（状态列行首）**：🟢`@@GREEN@@`（`108` 期 `220`，`@@GDIFF_P1@@`）/ 🟡`@@YELLOW@@` / ⚠`@@WARN@@` / 🟠`@@ORANGE@@` / ⚪`@@WHITE@@` / 🔴`@@RED@@` / 空`@@EMPTY@@` ＝ **`@@TOTAL@@`**
- **`classify()`（状态列语义）**：`live @@LIVE@@`（`108` 期 `219`，`@@LDIF_P1@@`）/ `pending @@PENDING@@` / `unclear @@UNCLEAR@@` / `switch @@SWITCH@@` / `over @@OVER@@` / `crit @@CRIT@@` ＝ **`@@TOTAL@@`**

**本期净变化：`live +2`、`🟢 +2`（`4.1` 补入 `1` 行、`4.2` 补入 `1` 行，均为新增 `🟢` 生效中）；其余状态与色标全部不动。`0` 归档 / `0` 改期 / `2` 补入 / `0` 移出。**

**⚠️ `🟢` 与 `live` 差 `@@GDIFF@@`，第 `22` 期仍在 —— 结构性差额，不是错误。** 差额出在 `OpenCode DeepSeek V4.1 Flash` 那一行（状态列同时含「口径」与「存疑」，`classify()` 先命中 `unclear`，色标却是 `🟢`）。**处置：差额每期实跑、不当常数、不追改历史。**

**③ 逐行 diff（按行名对齐）**：

- **`4.1` 共 `76` 行（`75 → 76`，补入 `1` 行）**：**实质改写 `@@S41_SUB@@` 行**；**仅换数字 `@@S41_NUM@@` 行**（天数 `±1`、期数推进等）；**一字未动 `@@S41_SAME@@` 行**；**补入 `1` 行**（`腾讯混元` `Hy4.1 flash` · `WorkBuddy` 限时免费，表末）。**口径：带小时的短语保留上期小时位，只进天数**（第九章已知限制第 `11` 条）。
- **`4.2` 共 `79` 行（`78 → 79`，补入 `1` 行）**：**实质改写 `@@S42_SUB@@` 行**、**补入 `1` 行**（`腾讯混元` `Hy4.1 flash` 开放权重，表末）；**仅换数字 `@@S42_NUM@@` 行**；**一字未动 `@@S42_SAME@@` 行**。
- **`0` 归档 / `0` 改期 / `2` 补入 / `0` 移出**：**`4.1` `75 → 76`、`4.2` `78 → 79` → 总账 `220 → 221`、`CSV` `295 → 297`**。`OpenRouter` 免费档行读数 `490/17/14/18`（`108` 期 `488/17/14/18`）。

**④ `110` 期强制动作（`12` 条）**

1. **`OpenRouter` `490` 第 `1` 期**：全量是否仍 `490`、进 / 出各几条；五格（`17`/`14`/`18`/`94`/`21`）是否仍全平；新进两条（`tencent/hy4.1-flash`、`scaledown/toolcall-fast`）是否留、是否调价；`hy4-flash` 降后与 `hy4.1-flash` 同价是否站稳；`:free 14` 与零价 `18` 是否仍逐条不变。
2. **同抓次 `19` 行变动第 `3` 期**：`1214` 输入 `$0.02` / 输出 `$0.10` / 缓存 `$0.018` 是否再动；`1214:batch` `$0.035`/`$0.133`；`1214:tee` 与 `1017:tee` 是否仍同价 `$0.21`/`$1.10`/`$0.0021`；`hy4-flash` 三项 `$0.035`/`$0.1405`/`$0.0015`；`kimi-k3.1-pro` `$0.30`/`$8.00`；`gemma-4-26b-a4b-it` `$0.075`/`$0.225`；`gemma-3-4b-it` 缓存字段是否补回；`llama-3.1-8b-instruct` `$0.02`/`$0.04`；`expiration_date` `26` 条与 `is_moderated` `145` 是否再变（`glm-5.3:free` 的字段是否恢复）。
3. **`Hy4.1 flash` 第 `2` 期**：`HF` 两仓 `downloads 6` / `2` 与 `likes 176` / `13` 是否起量；`?search=Hy4.1` 是否出第三方仓；`OpenRouter` 是否仍 `$0.035`/`$0.1405`、`is_open_weight true`；`OpenCode` 展示名是否再改；`AIHOT` 卡是否再改；`IT之家` / 腾讯官方页是否有正式稿。
4. **`WorkBuddy` 限免第 `2` 期**：`1/31` 到期（距今 `38` 天）；官方页是否出现（媒体转述是否被证实）；是否限模型 / 限额度；元宝 / `ima` / 企业微信 / `QQ` 是否同步限免。
5. **新开源四件第 `7` 天**：`Muse-Glimmer-1.5-30B` `45,627`/`1,717`、同族 `8` 仓 `1,655,525`、`GGUF` `1,389,125`；`INTELLECT-4` `2,282`/`242` 与 `BF16` `397`/`6`；`Nex-IC` `404`/`11` 与 `Flash` `178`/`10`；`Cascade 3` `14,012`/`971`；`NVIDIA` 是否进 `OpenRouter`。
6. **`Dory2.0-4B` 第 `3` 期**：三仓 `GGUF` `3,037`/`117`、`NVFP4` `339`/`23`、`BF16` `645`/`101` 是否动；是否补抓详情；是否出 `?search` 结果；`OpenRouter` 是否出现 `id`。
7. **`HF` 回补第 `13` 期**：`27` 单位 `+91,987` 后是否续涨、`0` 平仓是否延续；`Hy4` 全族 `53,474`（`−742`）方向；`Inkling-2-Mini` `−12,740` 是否续跌；`likes` `5` 跌是否扩。
8. **`Qwen4` 的 `GGUF`**：`131,584,602` 是否续涨；`unsloth` `42,293,579` 是否续涨、倍数 `85.2×`；`200` 条集合是否仍 `25` 进 `25` 出；主仓 `496,288` 与 `-FP8` `481,460`、主仓 `likes` 两口径差 `33`。
9. **`AIHOT` `57` / `¥811` 第 `3` 期**：改名卡（`Hy4.1 flash`）是否再变；核实日是否再整批转 `12/25`；`12/31` 九张到期卡是否开始撤；`¥811` 是否变；首页是否续涨。
10. **`freellm.net` `524/306/31/445`**：四格方向是否续分化；页 `153,330` 是否续变；`Providers 31` 是否破。
11. **`Runway` / `Runware` / `fal` / `OpenCode` / `Qoder`**：`Runway` `1,229,552` 与 `1,261,568` 差 `31,616` → 下期是否恢复单值、过期横幅是否回、`Kling` `18 → 7` 是否继续降；`Runware` `461` 是否再涨；`fal` `12/21` 已过第 `4` 天、`2` 段第 `18` 次复核、页 `532,728`；`OpenCode` `135,702` 是否再减、`10` 个 `id` 是否仍不变；`Qoder` 到期第 `12` 天 `.com` `304,124` / `.cn` `294,923` 是否摘页。
12. **`Antigravity` / `ag_home` / `Astra` / `Devin` / `MiniMax` / `AutoClaw` / `Skydive` / 火山 + 长期缺口**：`/pricing` 第 `11` 期 `200`、`344,110`、免费档是否仍 `2` 个、配额是否出现数字（第 `32` 期）；`ag_home` 是否恢复 `200`；`Astra` 第 `14` 天 `Free` 是否出现；`Devin` `744,660` 与 `pricing 404` 第 `15` 期；`MiniMax M4` 第 `21` 天；`AutoClaw` `M11W8` 第 `11` 天 / `M11W9` 第 `9` 天；`Skydive` 第 `6` 天；`Seedance 2.6 flash` `8` 折第 `3` 天（个人 `1/14`、企业 `1/31`）；`volcengine.html` 截断是否恢复完整；长期缺口 `lmarena`（第 `41` 期）/ `grok`（第 `29` 期）/ `aa`（第 `8` 期）/ `0` 字节文件 `19` 个重数。

---

"""
