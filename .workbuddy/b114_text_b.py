# -*- coding: utf-8 -*-
"""114 期正文后部：CH5 / CH6 / CH7 / CH8 / CH9 / FOOT。"""

CH5 = """## 五、本期纠错清单（对 113 期）

1. **`113` 期正文与 `4.1` 表体对同一截止日的天数差一档（跨 3 组、共 19 处）**：`113` 期摘要 / 第七章多处写「`12/31` 距今 `2` 天、`Hy4.1 flash` · `WorkBuddy` 限免 `1/31` 距今 `33` 天、`fal` `12/21` 已过 `8` 天」，而同期 `4.1` 表体与脚注 ① 实为「`3` 天 / `34` 天 / `7` 天」（`13` 处「距今 `3` 天」、`6` 处「距今 `34` 天」）。按基准日 `12/28` 日历差实算：`12/28 → 12/31 = 3` 天、`12/28 → 1/31 = 34` 天、`12/21 → 12/28 = 7` 天，**表体与脚注是对的、正文预置成了 114 口径**。**处置：`114` 期全篇统一按基准日 `12/29` 实算 —— `12/31` 距今 `2` 天、`1/31` 距今 `33` 天、`fal` 已过 `8` 天（`12/29−12/21=8`），正文 / `4.1` / 第七章 / 脚注 ① 四处同源；出刊前加「同一截止日在正文与 `4.1` 的天数差 = 0」必检。**
2. **`113` 期脚注 ① A 桶与 `4.1` 第 `4` 行对「腾讯老混元停服」天数与未决期数不一致**：脚注 ① 写「`09-30`，已过 `89` 天，`Q04` 连续第 `83` 期未决」，同期 `4.1` 第 `4` 行写「已过 `90` 天，Q04 连续第 `84` 期未决」。按 `113` 期基准日 `12/28` 实算：`12/28 − 9/30 = 89` 天，**脚注是对的、`4.1` 第 `4` 行多算 1 天与 1 期**。**处置：`114` 期统一按基准日 `12/29` 实算为「已过 `90` 天、Q04 连续第 `84` 期未决」，`4.1` 第 `4` 行与脚注 ① 同值；天数与「连续第 N 期未决」一律由基准日日历差生成、不继承上期 +1。**
3. **`113` 期 `4.1` 第 `60` 行（`Google Antigravity` 免费档三个第三方模型移除）未按第五章第 `1` 条改写，仍残留「`/pricing` 本期 `000`、连续 `11` 期 `200` 后首断」旧句**，与同表第 `61` 行「`/pricing` `296,305` 字节」及第五章第 `1` 条自称「已改写第 `60` 行」直接矛盾；回查 `113` 期 `ag_pricing.html` 实抓 `296,305` 完整件。**处置：`114` 期第 `60` 行整体改写为 `311,663` 字节（`+15,358`、`md5 1ad53cfd`、可见文本含 `Get Team Standard` 与新增 `Antigravity Mobile` 段），删净「本期 `000`」；第五章自述「已改写」必须与表体逐字符对账后才可写。**
4. **`113` 期对 `Hy4.1 flash`「第 `5` 天 / 第 `6` 天」混用**：HEADER 摘要与 `4.1` 第 `76` 行写「第 `6` 天」，而 CH1 第 `5` 节标题、CH3 第 `2` 节写「第 `5` 天」（`113` 期首记 `12/24`，`12/28` 应为第 `5` 天、`12/29` 为第 `7` 天按逐期口径）；同期 CH2 第 `2` 节写 `freellm`「同字节 `md5` 变、四格全平」但 `114` 期四格已实降为 `492/251/31/426`。**处置：`114` 期 `Hy4.1 flash` 全篇统一按逐期口径「第 `7` 天」，`freellm` 按 `114` 读数写四格三降一平；「首记日后第 N 天」与「四格读数」各设唯一口径、正文不复述上期数。**

---

"""

CH6 = """## 六、避坑提示（本期补入 4 条：487–490）

- **`487` `expiration_date` 到期下架要逐条核对日期，不写成「调价」或「改名同卡」。** 本期 `OpenRouter` 全量 `496 → 491`（`out 5` / `in 0`），退出五条 `113` 期逐条核得 `expiration_date = 2026-12-28`，同时全量 `expiration_date` 计数 `26 → 21`（`−5` 与退出数吻合）。**判据：① 全量 `id` 集合先做 `in` / `out`；② 对每条 `out` 回查上期 `expiration_date`，与本期到期日一致才写「到期下架」；③ 到期字段计数变化与退出数当场对账；④ 不把 `:batch` 后缀变动算成主行下架（`anthropic/claude-opus-4.1:batch` 只是 5 条之一，`:batch` `94 → 93`）**（接避坑 `463` / `483`）。
- **`488` 文件头是 gzip 魔数 `\x1f\x8b` 的恢复页要先解压再判读，不按普通文本计入 diff。** 本期 `deepmind_blog.html` 由 `0` 恢复 `29,496` 字节，文件头为 `\x1f\x8b\x08`；`gzip.decompress` 后得 `190,067` 字节正常 HTML（`<title>News — Google DeepMind</title>`）。**判据：① 任何由 `0` 恢复的页先看前 3 字节魔数；② gzip 载荷只写「恢复为压缩包、解压后 N 字节」，不把压缩字节当正文做可见文本 diff；③ 与同批 `aa_home` / `ag_home` / `cognition_blog` 等普通 HTML 恢复分开标注**（接避坑 `479`）。
- **`489` 同域两份页「一份完整、一份半截」时整次作废半截件，只用完整件出结论。** 本期 `runway_pricing.html` `1,510,266` 完整到 `</html>`、`md5` 变 `b52469c3`、可见文本同；`runway_pricing2.html` `1,510,266 → 600,456`（`−909,810`、尾部截在 SVG path 数据中、无 `</html>`）为半截响应，**整次作废**，本行与 `4.1` 三行 `pricing` 全部只用第一份。同批 `runway_news` / `runway_news2` 两份同字节同 `md5 d5baf962` 恢复、`runway_news3` 仍 `0`。**判据：① 先看 `</html>` 结尾与字节是否骤降；② 半截件不进字节配对、不进可见文本计数；③ 同域多份页逐份标「完整 / 半截 / 0」，不写「两份同步」**（接避坑 `468` / `475` / `486`）。
- **`490` 聚合器四格同降要写清四项各自差值，新增付费模型不进免费池。** 本期 `freellm.net` `527/265/31/454 → 492/251/31/426`（`Models Tracked −35`、`Free & Online −14`、`Providers 0`、`No Credit Card −28`）、`Compare 527+ → 492+`；`OpenCode` `136,479`（`+777`）新增 `SubQ Savant 1.5 / 1.4` 两款**付费**条目而 `10` 个 `-free` id 不变。**判据：① 四格逐项写旧值 → 新值与增减，不写「整体下调」笼统句；② 聚合器四格是第三方方向证据，不用来改写 `OpenRouter` 一手免费池；③ 页面新增模型先看是否带 `-free` / `$0` 再决定是否计入免费池，付费条目单独记入条目数**（接避坑 `438` / `484`）。

---

"""

CH7 = """## 七、按任务选型速查（延续 113 期 · 本期改 `20` 行）

| 你想要 | 选这个 | 本期变化 | 边界 |
| --- | --- | --- | --- |
| **零成本调 API、要免费池** | `OpenRouter` `:free` 池 | **全量 `496 → 491`（进 `0` / 出 `5` 全为 `12/28` 到期下架）；五格 `17/14/18/93/27`（`:batch −1`）；`:free 14` 与零价 `18` 逐条不变（`zero diff` / `free diff` 均空）** | **`max_price=0 17` 含 `lyria` 三条；`prompt=0 18` 还含 `openrouter/free`；`:tee` 与主行不相加** |
| **想用混元新 Flash、要免费额度** | `腾讯混元 Hy4.1 flash` · `WorkBuddy` | **限时免费至 `2027-01-31`（媒体转述；按 `12/29` 逐期口径距今 `33` 天）；第 `7` 天** | **产品内限免、不是 API 免费；未取到 `WorkBuddy` 官方页；`AIHOT` 的 `WorkBuddy Hy4 flash` 卡已在 `113` 期下架（与 `Hy4.1 flash` 不是同一张）** |
| **想调 `Hy4.1 flash` API** | `openrouter.ai` 的 `tencent/hy4.1-flash` | **主行 `$0.035` / `$0.1405` / `$0.0015` 未动；`:tee` 三项仍停在 `$0.60` / `$2.40` / `$0.06`** | **`:tee` 是可信执行环境变体、不与主行相加；`hy4-flash` 同价未下架** |
| **便宜调 DeepSeek 新 Flash** | `openrouter.ai` 的 `1214` / `1214:batch` | **`1214` 主行及别名三项齐降：输入 `$0.02 → $0.015`（`−25.0%`）/ 输出 `$0.10 → $0.06`（`−40.0%`）/ 缓存 `$0.018 → $0.0003`（`−98.3%`）；`1214:batch` 输入 `+58.3%` / 缓存 `+100.0%` / 输出 `−5.6%`** | **主行现价 `$0.015/$0.06` 明显低于 batch `$0.038/$0.135`；上限 `943718 → 393216`；批量前先算** |
| **30B 开源多模态、单卡本地跑** | `meta-models/Muse-Glimmer-1.5-30B` | **`90,848`（`+6,943`）/ `2,325` 赞（`+93`，详情）；`?author=meta-models` 列表追平；`OpenRouter` 三条价本期未动** | **`Apache-2.0`；同族 `GGUF` `2,177,290` / `629`、`NVFP4` `40,339` / `535`** |
| **新开源、要 `:free` 同日可调** | `prime-intellect/intellect-4` / `:free` | **`5,002`（`+412`）/ `401` 赞（`+53`）；`INTELLECT-4-BF16` `917`（`+77`）/ `10`（`0`）；`:free` `$0`/`$0` 不变** | **`MIT`；`:free` 仍在池；`lastModified 12/24 13:24Z` 未变** |
| **半导体 IC 设计 agent** | `nex-agi/Nex-IC` | **`721`（`+46`）/ `12` 赞（`0`）；`$0.60`/`$2.40`、`262K` 不变；同族 `Nex-IC-Flash` `291`（`+9`）/ `10`（`0`）** | **`MIT`；约 `749B`；`Nex-IC-Flash` 为 `license: other`** |
| **NVIDIA 新 MoE 开源** | `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` | **`23,742`（`+1,606`）/ `1,310` 赞（`+65`，详情；`?author=nvidia` 列表 `1,293` 滞后 `17`）；`OpenRouter` `491` 条仍无 id** | **`openmdw-1.1` 须读原文；第三仓文件数本期未变** |
| **NVIDIA 4B 级小模型** | `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B` | **第 `8` 期新增第 `4` 仓 `…-NVFP4-GGUF`（`0` / `3` 赞、13 文件）；三仓 `148,800`/`565`、`3,765`/`132`、`8,549`/`390`，合计 `161,114`/`1,087`（`+28,438`/`+181`）** | **`license: other`；`?author=nvidia` 列表点赞滞后 `24`/`14`/`17`/`0`；`OpenRouter` 无 id** |
| **要便宜的开源 `:free` 国产档** | `z-ai/glm-5.3:free` | **仍在 `:free 14` 池内，`$0`/`$0`、`1M` / `943,718`；主线 `z-ai/glm-5.4` `$1.4`/`$4.4`、`1M` 本期未动** | **随时可摘；目录字段能加能删、不入 `4.1`（避坑 `469`）** |
| **监控平台侧价格 / 字段变动** | `OpenRouter` 全量 `pricing` | **`9` 行变动（8 数字 + `meta/muse-wonder` 仅增 `web_search`）、`9` 处非价格字段；`expiration_date 26 → 21`、`is_open_weight 200`、`alias 29`** | **降价为主：`dolphin-mistral-24b` 各 `−50.0%`、`1214` 缓存 `−98.3%`、`qwen3-coder-30b` 各 `−53.3%`；`inkling-2-small` 输出 `+200.0%`** |
| **一键跑 `Qwen4`（`4-bit`）** | `unsloth/Qwen4-35B-A3B-GGUF` | **`47,589,146`（`+1,102,929`）/ `5,114` 赞（`+143`）；`GGUF` 合计 `151,580,506`（`+4,591,912`、进 `23` / 出 `23` / 留 `177`）；`81.675×`** | **`limit=200` 是下界；留榜 `common_delta 4,446,217`；官方主仓 `582,664`** |
| **搬官方权重、要可审计** | `Qwen/Qwen4-35B-A3B` | **`582,664`（`+15,144`）/ `12,202` 赞（`+161`）；`-FP8` 下载 `+8,003` / 点赞 `+22`** | **`downloads` 近 `30` 天口径；`?author=Qwen` 列表与详情对齐核** |
| **医疗影像/文本离线检索** | `google/embeddinggemma-biomed` | **第 `13` 天 `2,700`（`+135`）/ `500` 赞（`+13`）；`GGUF` 仓 `4,340`（`+222`）；三仓下载全涨** | **`HAI-DEF Terms`（`license: other`）；分数官方自报** |
| **最强国产旗舰、但只能调 API** | **MiniMax `M4` / `H3-Image`** | **`MiniMax-M4` 官方仓仍无；`www.minimaxi.com/pricing` 同字节 `md5` 变、第二版第 `42` 天无日期** | **第三方仓是社区蒸馏；`MiniMax-H3-Image` 列表 `1,088,057`（`+7,142`）** |
| **要一个 `$0` 的浏览器 agent 额度** | `Google Antigravity` 个人免费档 | **`/pricing` `311,663`（`+15,358`、`md5 1ad53cfd`）：`$0/month`、`Models included` `6` 处、`Gemini Helium` / `Hydrogen` 各 `7`；新增 `Antigravity Mobile` 段；`ag_home` 恢复 `247,048`** | **Pro `$19.99`、Ultra `From $99.99`；周配额仍无数字（第 `37` 期）；`Get Team Standard`/`Premium` 措辞改版** |
| **要一个「替你在电脑上点」的免费时长** | `OpenAI Skydive` 假期促销 | **`ChatGPT Plus`（EEA / 英国 / 瑞士除外）或 `Business` 标准席每周 `60` 分钟 `Default` 速度免费，到 `2027-01-02 10:00 PT`（第 `11` 天、距今 `5` 天）** | **自动灰度、无需报名；三页字节微调、`md5` 变；促销页 `Updated: 15 hours ago`** |
| **写代码、要平台内免费模型** | `OpenCode` `-free` 池 | **`10` 个唯一 `id` 不变；页 `136,479`（`+777`、`md5 f2815e69`）；新增付费 `SubQ Savant 1.5 / 1.4`** | **`limited time` 无结束日；新增两项为付费、不进免费池（避坑 `490`）** |
| **国内免费额度、要一页看全** | `AIHOT` Token 羊毛 | **`54` 项 / `¥703` / 页 `198,525`（`+1,069`）/ `32` 项 API（三项全平）；`Offer` `0` 进 `0` 出；核实日 `12/29` `40` 张** | **折算自报、不配平；未随批 `14` 张；`12/31` 到期卡距今 `2` 天** |
| **视频/图像分发层促销** | `Runway` / `Runware` / `fal` | **`Runway` 第一份 `pricing` 完整 `1,510,266`、`pricing2` `600,456` 半截作废、`runway_news` 恢复 `1,027,927`；`Runware` `881,048`（`+942`）；`fal` `530,934`（`−2,609`）、第 `22` 次复核** | **`Kling 4.0` 促销与 `Black Friday` 均已过期；`fal` `12/21` 已过第 `8` 天；半截件整次作废（避坑 `489`）** |
| **查一次性限时表 / 已过期清单** | 本期 `4.1`（`76` 行） | **`Qoder` 到期第 `16` 天（`302,085` / `292,881`）；`12/31` 距今 `2` 天；`Skydive` `1/3` 距今 `5` 天；`Hy4.1 flash` · `WorkBuddy` 限免 `1/31` 距今 `33` 天** | **带小时短语保留上期小时位、只进天数；`Devin pricing 404` 第 `20` 期；`fal` 领取日 `12/21` 已过仍在 `4.1`** |

---

"""

CH8 = """## 八、本期信源体系更新

**① 本期主抓（窗口 `12/28 20:10 → 12/29 16:40`）：** `openrouter.ai/api/v1/models` 全量 `491` ＋ 切片（`?max_price=0`、`or_free.json` 三份 `28,409`、`or_free_suffix` / `free_models_json` `24,819`、`or_batch.json`、`or_tee.json`）＋ 单查；`hf-mirror.com` 的 `27` 单位详情 ＋ 新增 `inclusionAI/Ling-3.3-flash` 详情 `ling33.json` ＋ `?author=inclusionAI`（`20`）＋ `zai-org/GLM-5.4` 三仓详情 `hf_glm54{,_bf16,_fp8}.json` ＋ `?author=zai`（`30`）、`?search=GLM-5.4`（`30`）＋ `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-{GGUF,NVFP4,BF16,NVFP4-GGUF}` 四仓详情（含新增 `hf_dory_nvfp4gguf.json`）＋ `tencent/Hy4.1-flash` / `-INT4` 详情 `hf_hy41_{flash,int4}.json` ＋ `?author=` 列表（`qwen`、`tencent`、`nvidia`、`baidu`、`meta-models`、`deepseek`、`minimax`、`zai`、`mistralai`、`primeintellect`、`nex-agi`、`moonshot`、`google`、`perplexity`）＋ `?search=Qwen4-35B-A3B-GGUF&limit=200`；`aihot.news/free-tokens`（`198,525`）＋ 首页（`272,254`）；`freellm.net`（`145,585`）；`runway.com/pricing` 两份（`1,510,266` 完整 / `600,456` 半截）＋ `runway.com/news` 三份（`1,027,927` ×2 恢复 / `0`）；`runware.ai/pricing` 两份（均 `881,048`）；`fal.ai/happy-wan`（`530,934`）；`opencode.ai/docs/zen`（`136,479`）；`docs.qoder.com/zh/events/minimax-m4-discount` / `docs.qoder.cn/events/minimax-m4-discount`（`302,085` / `292,881`）；`antigravity.google/pricing`（`311,663`）＋ `antigravity.google/`（`247,048` 恢复）；`openai.com/index/introducing-gpt-6-3-astra/`（`583,859`）＋ `openai.com/pricing`（`864,789`）；`docs.devin.ai/desktop/models`（`746,611`）；`windsurf.com/pricing` 两份（`429,736` ×2 恢复，内容与 Devin 定价相同）；`autoclaw.zhipuai.cn/blog/news`（`72,494`）；`www.minimaxi.com/pricing`（`289,188`）；`deepseek.com` 价目（`29,632`）；`OpenAI` `Skydive` 三页（`431,146` / `115,806` / `75,636`）；`anthropic.com/pricing`（`1,490,893`）＋ `anthropic.com/news/claude-opus-5-6`（`554,476`）＋ 新闻列表（`349,867`）＋ 工程页（`349,120`）；`moonshot.html`（`368,128`）＋ `kimi.com` 博客列表（`293,207`）＋ 首页（`79,909`）；`volcengine.html` / `volcengine_free.html`（均 `1,955,762`、`md5` 同变）；`sf_models`（`546,404`）、`bailian_models`（`150,147`）、`hf_papers`（`226,010`）、`gh_trending`（`546,087`）、`glm54.html` / `zhipu_models.html`（均 `239,095`）、`aa_home`（`924,928` 恢复）、`cognition_blog`（`401,606` 恢复）、`deepmind_blog`（`29,496` gzip 载荷）。

**② 端点清单：** 本期 **`248` 个端点**（较 `113` 期 `238` **新增 `10` 个、无删除**）；按 URL 分组：`or` `21` / `hf` `91` / 站点 `136`；`248` 行 ＝ `246` 个唯一文件名 ＋ `mistral_news.html` / `xai_news.html` 各重复 `1` 行。**新增 `10` 个文件名**：`ling33.json`、`hf_dory_{gguf,nvfp4,bf16}.json`、`hf_glm54{,_bf16,_fp8}.json`、`hf_hy41_{flash,int4}.json`、`hf_author_inclusion.json`。

**③ 本期 `000` / 缺口（`14` 个 `0` 字节文件 / `16` 行，全在站点侧；`HF` `91` 端点全 `200`、`or` `21` 端点全 `200`）：** `aihot_vx`、`gblog_ai`、`grok_pricing`、`hn_front`、`lmarena`、`meta_ai_blog`、`meta_blog`、`mistral_news`（`×2`）、`mistral_news2`、`openai_chatgpt_pricing`（`301`）、`papers_hf`、`perplexity_blog`、`runway_news3`、`xai_news`（`×2`）＝ `000` `13` 文件 / `15` 行 ＋ `301` `1` 文件 / `1` 行（无 `200` 空体）。**本期恢复 `200` 八个**：`aa_home`、`ag_home`、`cognition_blog`、`deepmind_blog`（gzip 载荷）、`runway_news`、`runway_news2`、`windsurf_pricing`、`windsurf_pricing2`；**本期新归零 `0` 个**。`leiphone` 为 `404`（`1,289` 字节响应体、非 `0` 字节）；`devin_pricing` / `devin_changelog` 仍 `404`。**长期缺口**：`lmarena`（第 `45` 期）、`grok.com/pricing`（第 `33` 期）。

**④ `404` / `403` / `412` / `301`：** `404` ＝ `autoclaw_m11w5`–`m11w9`（各 `19,028` 字节）、`devin_changelog`（`581,948`）、`devin_pricing`（`504,315`）、`gh_touchanything`（`132`）、`ithome_ai`（`2,192`）、`leiphone`（`1,289`）、`qoder_events`（`117,404`）；`403` ＝ `geekpark`（`110`）、`ms_ai_blog`（`5,208`）、`producthunt_ai`（`5,283`）；`412` ＝ `caict`（`2,445`）；`301` ＝ `openai_chatgpt_pricing`（`0` 字节）。

**⑤ 新信源抽样（用户 `T0–T4` 清单）：** 本期未扩大抽样，沿用 `098` 的 `27` 个抽样结论（`11` 个 `200`、`16` 个 `000`/`403`/`404`）；`aihot.news` 主站可读；本期新读 / 复读的页面：`inclusionAI/Ling-3.3-flash` 详情与 `DT-OCR-1.0` 等新仓（仅 `?author=` 列表）、`zai-org/GLM-5.4` 三仓详情、`nvidia` `Dory2.0-4B` 第 `4` 仓 `NVFP4-GGUF` 详情、`tencent` `Hy4.1-flash` 两仓详情、`antigravity.google/pricing` 与首页、`runway.com/pricing` 两份与 `news` 三份、`windsurf.com/pricing` 两份、`sf_models`（`0 点失效` 公告）。

---

"""

CH9 = """## 九、来源与核查说明

**本期一手来源（按引用顺序）**：`openrouter.ai/api/v1/models`（全量 `491` 与 `max_price=0` / `:free` / `:batch` / `:tee` 子集，`id` 已落盘）；`hf-mirror.com/api/models/` 的 `27` 个跟踪单位与 `inclusionAI/Ling-3.3-flash`、`zai-org/GLM-5.4`（含 `-BF16` / `-FP8`）、`nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-{GGUF,NVFP4,BF16,NVFP4-GGUF}`、`tencent/Hy4.1-flash` 与 `-INT4`、`meta-models/Muse-Glimmer-1.5-30B`、`Qwen/Qwen4-35B-A3B` 与 `-FP8`、`nvidia/Qwen4-35B-A3B-NVFP4`、`PrimeIntellect/INTELLECT-4` 与 `-BF16`、`nex-agi/Nex-IC` 与 `-Flash`、`nvidia/Nemotron-Labs-Cascade-3-30B-A3B`、`mistralai/NemoChonk-Nano-95B-A7B-Preview` 与 `-Flash-422B-A24B-Preview`、`google/embeddinggemma-biomed` 三仓、`deepseek-ai/DeepSeek-V4.1-Flash-1214`、`perplexity-ai/hydra-1-flash`、`PHANES-AI/TouchAnything-v2` 与 `TouchWAM-Pretrain`、`tencent/LIVoice-Simul-4B`、`XingChen-AGI/Xing-VL2.0-Decision-20261215`、`PhaiModelLab/Phai-M1`、`meituan-longcat/LongCat-2.5` 与 `-2.0`、`thinkingmachines/Inkling-2-Mini` 与 `-Base`、`Amazon-FMR/Ergo` 系、`baidu/Unlimited-SVG`、`LumineResearch/Lumine2`、`inclusionAI/Ming-Image-0.2-Design`，以及 `?author=` 列表与 `?search=Qwen4-35B-A3B-GGUF&limit=200`；`aihot.news/free-tokens`（`198,525`）＋ 首页（`272,254`）；`freellm.net`（`145,585`）；`runway.com/pricing`（`1,510,266` 完整 / `600,456` 半截作废）＋ `runway.com/news`（`1,027,927` ×2 恢复）；`runware.ai/pricing`（均 `881,048`）；`fal.ai/happy-wan`（`530,934`）；`opencode.ai/docs/zen`（`136,479`）；`docs.qoder.com/zh/events/minimax-m4-discount` / `docs.qoder.cn/events/minimax-m4-discount`（`302,085` / `292,881`）；`antigravity.google/pricing`（`311,663`）＋ `antigravity.google/`（`247,048`）；`openai.com/index/introducing-gpt-6-3-astra/`（`583,859`）＋ `openai.com/pricing`（`864,789`）；`docs.devin.ai/desktop/models`（`746,611`）；`windsurf.com/pricing`（`429,736` ×2）；`autoclaw.zhipuai.cn/blog/news`（`72,494`）；`www.minimaxi.com/pricing`（`289,188`）；`deepseek.com` 价目（`29,632`）；`OpenAI` `Skydive` 三页（`431,146` / `115,806` / `75,636`）；`anthropic.com/pricing`（`1,490,893`）＋ `anthropic.com/news/claude-opus-5-6`（`554,476`）＋ 新闻列表（`349,867`）＋ 工程页（`349,120`）；`moonshot.html`（`368,128`）＋ `kimi.com` 博客列表（`293,207`）＋ 首页（`79,909`）；`volcengine.html` / `volcengine_free.html`（均 `1,955,762`、`md5` 同变）；`sf_models`（`546,404`）、`bailian_models`（`150,147`）、`hf_papers`（`226,010`）、`gh_trending`（`546,087`）、`aa_home`（`924,928`）、`cognition_blog`（`401,606`）、`deepmind_blog`（`29,496` gzip 载荷）。

**二手/聚合来源（已标注）**：`AIHOT`（羊毛页、首页，只作线索与转引）；`freellm.net`（第三方名录）；`IT之家` / `量子位` / `TechCrunch` / `The Verge` 等媒体索引（只作线索）；`WorkBuddy` 限免与 `Hy4.1 flash` 规格仍为 `IT之家` `12/24` 两条转述（媒体口径、未见官方页）；`sf_models` 的 `Hy4.1-flash` 上架条目为厂商模型站一手、具体限免起止仍以媒体口径为准；外部检索到的第三方讨论**未落盘、未直抓，本期不据此改写一手数字**。

**核查纪律**：① 每个数字都来自当次抓取的原文，**不做跨期相加、不做跨名单相减**；② `HF` 读数来自镜像（`huggingface.co` 本机 `000`，本期 `91` 端点全 `200`）；③ `downloads` 为近 `30` 天口径、**可负增长、可整批刷新、可整月冻结**；④ 聚合器**只作方向证据，不作官方口径**；⑤ **页字节一律 `wc -c`、同抓次配对**；⑥ **「公告日」「仓的 `createdAt`」「上架日」三件事分开写**；⑦ **没取到的页写「未复核」，不写「没变化」**；⑧ **半截响应整次作废**（避坑 `468` / `475` / `489`）；⑨ **`200` 空体按 `0` 字节记**（避坑 `479`）；⑩ **`pricing` 字典变动先拆「数字变动 / 仅删字段」；非价格字段再单列**（避坑 `459` / `481`）；⑪ **平台价与官方价分列**；⑫ **开源权重与免费 API 分四层核**；⑬ **同字节看 `md5`，同 `md5` 才写逐字节未变**；⑭ **`?author=` 列表与详情冲突以详情为准，并把接口名写出来**（避坑 `482`）；⑮ **免费池每期做集合 `in` / `out`**（避坑 `463`）；⑯ **`:batch` / `:tee` / `:free` / `~` 先归一化到主线再数模型**（避坑 `464` / `476` / `480`）；⑰ **聚合页总数变化拆「改名同卡 / 真实下架」**（避坑 `483`）；⑱ **页面变小先看模板行减少还是活动撤下**（避坑 `485`）；⑲ **同字节 + `md5` 变只写文件换过**（避坑 `484`）；⑳ **权威仓 / API 目录 / 下游平台三处分开写、不互证「免费」**（避坑 `473`）；㉑ **`expiration_date` 到期下架逐条按日期核、与字段计数对账**（避坑 `487`）；㉒ **gzip 魔数页先解压再判读、不按普通文本计入 diff**（避坑 `488`）；㉓ **聚合器四格逐项写差值、新增付费模型不进免费池**（避坑 `490`）。

**已知限制**：① `Hy4.1 flash` 的 `WorkBuddy` 限免仍只读到 `IT之家` `12/24` 两条转述，**未取到 `WorkBuddy` 官方页**；② `HF` 两仓 `license: other` → `tencent-hy-license`、`Dory2.0-4B` `license: other` 未读 `LICENSE` 原文；③ `ag_home` 本期恢复 `247,048`、`/pricing` 的周配额仍只写 `Baseline agent quota refreshed weekly`、无数字（第 `37` 期）；④ `Ling-3.3-flash` 只有仓元数据，**未读模型卡正文**；`Dory2.0-4B` 第 `4` 仓与 `DT-OCR-1.0` 等新仓只读到详情 / 列表行、**未读 `README`**；⑤ `GLM-5.4` 的 `license: other` 未读 `LICENSE` 原文；⑥ `?author=` 列表与详情点赞滞后本期多处仍存（如 `zai` `1,191` vs `1,255`、`nvidia` 四仓 `24`/`14`/`17`/`0`），正文以详情为准；⑦ `runway_pricing2.html` 为半截响应整次作废、`runway_news` 正文多为导航未采到文章列表；⑧ `Devin` `pricing` / `changelog` 均 `404`，仍不可作条款依据；⑨ `meta-models/Muse-Ember` 仓仍取不到（`[]`），与 `OpenRouter` 两处不一致**本期未解释**；⑩ 带小时的倒计时**保留上期小时位、只进天数**，不足一天的部分未逐行重算；⑪ `Skydive` 两页 `Updated` 相对时间为渲染值、未作条款证据；⑫ `AIHOT` 的折算额逐条未逐一核、核实日按卡片字符串计数；⑬ `swebench` 文本提取异常（`2,113,846 → 2,894`），**不作条款证据**；⑭ `huggingface.co` 本机仍 `000`、`HF` 全部走 `hf-mirror.com`；⑮ `deepmind_blog` 为 gzip 载荷，仅解压核对标题、正文未逐条采。

---

"""

FOOT = """### ④ 本期第四章脚注

**① 三态分布（按 `CSV` 逐行实算；`CSV` 本期已重跑，`@@TOTAL@@` 条与表体一致）**：

- **【A】已过期但状态仍非收口态：`@@A@@` 条（`113` 期 `45`，`@@D_A@@`）** —— 桶内最老的仍是 `腾讯老混元` 停服（`09-30`，**已过 `90` 天**，`Q04` 连续第 `84` 期未决，本期已与 `4.1` 第 `4` 行对齐）；`豆包工作 30 天订阅`（`10-17`，已过 `73` 天）、`腾讯智能体平台元器`（`10-29`，已过 `61` 天）；`fal HappyWan` 领取日 `12/21` 已过、行仍 `🟢` 生效中（页未撤、文案未改）；最年轻的仍是 `杭州全城 Coding`（`12-09`，已过 `20` 天）。**本期 A 桶无进出。**
- **【B】14 天内到期：`@@B@@` 条（`113` 期 `9`，`@@D_B@@`）** —— 六条 `12/31`（`Gemini 3.8 Flash`、`Moonshot K2`、`腾讯云 TokenHub`、`微信小程序`、`Hy4 flash` 工作台限免、`七牛云 Conatus`）＋ `Runway` 企业版（`12/31` `Sign by 12/31`，距今 `2` 天；`promoBanners` 第一条 `expiresAt 2026-12-23` 已过 `6` 天、行仍 `🟠`）＋ `OpenAI Skydive` 假期促销（`1/3`，距今 `5` 天）＋ `Anthropic` 假期用量翻倍（`1/4 08:00` 北京，距今 `6` 天）。**`12/31` 距今 `2` 天。**
- **【C】已结束：`@@C@@` 条（`113` 期 `9`，`@@D_C@@`）** —— `Qoder MiniMax M4`、`电信星辰 MaaS`、`Cognition Devin` 试用档、`MiniMax H3-Image` 旧版仍在；**本期 C 桶无进出**。
- **【D】无截止日：`@@D@@` 条（`113` 期 `233`，`@@D_D@@`）** —— `4.2` 补入 `0` 行（`80 → 80`）；无旧名归并。
- **【E】窗口外（>14 天）：`@@E@@` 条（`113` 期 `2`，`@@D_E@@`）** —— `腾讯混元` `Hy4.1 flash` · `WorkBuddy` 限时免费（`1/31`，距今 `33` 天）＋ `火山引擎` `Seedance 2.6 flash` 限时 `8` 折（`1/14`，距今 `16` 天）。
  **对账：`A@@A@@ + B@@B@@ + C@@C@@ + D@@D@@ + E@@E@@ = @@TOTAL@@`。** ✅ **`CSV` 按 `114` 表体重建，`@@TOTAL@@` 条与表体一致**；**`@@TOTAL@@ = 4.1 的 76 + 4.2 的 80 + 总账并入的 142`**；**`298 → @@TOTAL@@`（`4.1` 补入 `0`、`4.2` 补入 `0`，无删行）**。

**② 色标与状态双口径（按 `CSV` 实算，共 `@@TOTAL@@`）**：

- **色标（状态列行首）**：🟢`@@GREEN@@`（`113` 期实取 `223`，`@@GDIFF_P1@@`）/ 🟡`@@YELLOW@@` / ⚠`@@WARN@@` / 🟠`@@ORANGE@@` / ⚪`@@WHITE@@` / 🔴`@@RED@@` / 空`@@EMPTY@@` ＝ **`@@TOTAL@@`**
- **`classify()`（状态列语义）**：`live @@LIVE@@`（`113` 期实取 `222`，`@@LDIF_P1@@`）/ `pending @@PENDING@@` / `unclear @@UNCLEAR@@` / `switch @@SWITCH@@` / `over @@OVER@@` / `crit @@CRIT@@` ＝ **`@@TOTAL@@`**

**本期净变化：`0` 状态改档、`0` 色标改档（`4.2` 全部 80 行状态列色标与 `113` 期同值；`4.1` 无色标变动）；`0` 归档 / `0` 改期 / `0` 补入 / `0` 移出。**

**⚠️ `🟢` 与 `live` 差 `@@GDIFF@@`，第 `26` 期仍在 —— 结构性差额，不是错误。** 差额出在 `OpenCode DeepSeek V4.1 Flash` 那一行（状态列同时含「口径」与「存疑」，`classify()` 先命中 `unclear`，色标却是 `🟢`）。**处置：差额每期实跑、不当常数、不追改历史。**

**③ 逐行 diff（按行名对齐）**：

- **`4.1` 共 `76` 行（`76 → 76`，补入 `0` 行）**：**实质改写 `@@S41_SUB@@` 行**；**仅换数字 `@@S41_NUM@@` 行**（天数 `±1`、期数推进等）；**一字未动 `@@S41_SAME@@` 行**。**口径：带小时的短语保留上期小时位，只进天数**（第九章已知限制第 `10` 条）。
- **`4.2` 共 `80` 行（`80 → 80`，补入 `0` 行）**：**实质改写 `@@S42_SUB@@` 行**；**仅换数字 `@@S42_NUM@@` 行**；**一字未动 `@@S42_SAME@@` 行**。
- **`0` 归档 / `0` 改期 / `0` 补入 / `0` 移出**：**`4.1` `76 → 76`、`4.2` `80 → 80` → 总账 `222 → 222`、`CSV` `298 → 298`**。`OpenRouter` 免费档行读数 `491/17/14/18`（`113` 期 `496/17/14/18`）。

**④ `115` 期强制动作（`12` 条）**

1. **`491` 持平第 `1` 期**：全量 `496 → 491` 后是否再动、进 / 出各几条；`expiration_date 21` 是否继续随到期日摘除；`:free 14` 与零价 `18` 是否仍逐条不变；`ling-3.1-flash` `$0.40` / `$1.20` / `$0.08`、`ling-3.2-flash` `expiration_date 2027-01-04` 是否保留；`12/31` 到期卡是否开始摘。
2. **`pricing` `9` 行变动第 `1` 期**：`dolphin-mistral-24b` 各 `−50.0%` 是否站稳或续降；`deepseek-v4.1-flash-1214` 主行缓存 `$0.0003` 是否归零、`:batch` 输入 `+58.3%` 是否续涨；`gemma-4-31b-it` / `qwen3-235b` / `qwen3-coder-30b` 降后是否反弹；`inkling-2-small` 输出 `+200.0%` 与上限下调是否持续；`meta/muse-wonder` `web_search $0.0025` 是否保留。
3. **`AIHOT` `54` / `¥703`**：三项全平后是否再动；`Offer` `0` 进 `0` 出是否打破（`12/31` 到期卡 `微信小程序` / `七牛云` / `ScaleDown` 是否开始撤）；核实日 `12/29` `40` 张是否整批转 `12/30`、未随批 `14` 张是否转；首页 `272,254` 是否续涨。
4. **`freellm.net` 四格全降第 `1` 期**：`492/251/31/426` 是否续降或回补、`Providers 31` 是否变、`Compare 492+` 与 `Last updated` 是否推进；与 `OpenRouter` 一手免费池方向是否一致（只作方向证据）。
5. **`HF` `27` 单位 `−17,013` 后**：下载是否反弹、`Ternary −52,617` / `Inkling-2-Mini −19,743` 是否续跌、`MiniCPM5-GGUF +19,121` / `Qwen4 +15,144` 是否续涨；`likes +338` 的 `12` 涨是否延续；`Qwen4` `GGUF` `151,580,506` 与 `unsloth` `47,589,146`、倍数 `81.675×` 走势。
6. **`Dory2.0-4B` 第 `9` 期**：新增第 `4` 仓 `NVFP4-GGUF`（`0` / `3` 赞）是否起量、四仓 `161,114` / `1,090` 是否续涨；`?author=nvidia` 点赞滞后 `24`/`14`/`17`/`0` 是否追平；`OpenRouter` 是否出现 `id`。
7. **`GLM-5.4` 第 `7` 天 / `Hy4.1 flash` 第 `8` 天**：`GLM-5.4` 三仓 `44,937` / `1,470` 走势、`?author=zai` 点赞 `1,191` 是否追上 `1,255`；`Hy4.1 flash` 两仓 `12,281` / `612` 是否续涨、`WorkBuddy` 限免官方页是否出现。
8. **`Ling-3.3-flash` 第 `5` 期 / `Muse Glimmer` / `EmbeddingGemma` / `NemoChonk`**：`Ling-3.3` `4,141` / `550`、新仓 `DT-OCR-1.0` 等是否起量；`Muse Glimmer` `90,848` / `2,325`、`EmbeddingGemma` `2,700` / `500`、`NemoChonk Nano` `55,069` / `3,111` 是否续涨。
9. **`Antigravity` / `Astra` / `Devin` / `MiniMax` / `AutoClaw`**：`/pricing` `311,663` 与 `Antigravity Mobile` 段是否保留、周配额是否出现数字（第 `38` 期）、`ag_home` `247,048` 是否稳；`Astra` 第 `20` 天 `Free` 是否出现；`Devin` `746,611` 与 `pricing 404` 第 `21` 期、`windsurf_pricing` `429,736` 是否续留；`MiniMax M4` 第 `26` 天；`AutoClaw` `M11W8` 第 `17` 天 / `M11W9` 第 `15` 天。
10. **`Runway` / `Runware` / `fal` / `OpenCode` / `Qoder`**：`Runway` 第一份 `pricing` 是否仍 `1,510,266` 完整、`pricing2` 半截是否恢复、`runway_news` `1,027,927` 是否采到文章列表；`Runware` `881,048` 是否再变；`fal` `12/21` 已过第 `9` 天、第 `23` 次复核；`OpenCode` `136,479` 与 `10` 个 `-free` id、付费 `SubQ Savant 1.5 / 1.4` 是否续留；`Qoder` 到期第 `17` 天是否摘页。
11. **`Skydive` / `Anthropic` / 火山 / `sf_models`**：`Skydive` 第 `12` 天（距今 `4` 天）；`Anthropic` 假期第 `8` 天（距今 `5` 天）；`Seedance 2.6 flash` `8` 折第 `8` 天（个人 `1/14` 距今 `15` 天）；`sf_models` `2027 年 1 月 1 日 0 点失效` 是否按期执行、`volcengine` 页是否续缩。
12. **恢复页与长期缺口**：`aa_home` `924,928` / `cognition_blog` `401,606` / `ag_home` `247,048` / `windsurf_pricing` `429,736` 是否守住；`deepmind_blog` `29,496` gzip 载荷是否转普通 HTML；`glm54.html` / `zhipu_models.html` 是否守 `239,095`；长期缺口 `lmarena`（第 `46` 期）/ `grok`（第 `34` 期）/ `0` 字节文件 `14` 个重数。

---

"""
