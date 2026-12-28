# -*- coding: utf-8 -*-
"""113 期正文后部：CH5 / CH6 / CH7 / CH8 / CH9 / FOOT。"""

CH5 = """## 五、本期纠错清单（对 112 期）

1. **`112` 期 `4.1` 第 `60` 行（`Google Antigravity` 免费档三个第三方模型移除）仍沿用 `111` 期旧句「`/pricing` 本期 `000`、连续 `11` 期 `200` 后首断」，与同表第 `61` 行、`4.2` 第 `39` 行「`/pricing` 恢复 `200`（`294,885`）」自相矛盾。** 回查 `112` 期表体：第 `60` 行未被改写、把 `111` 期的 `000` 段落原样带过来；同批 `112` 抓取 `ag_pricing.html` 实际为 `294,885` 字节完整件。**处置：`113` 期第 `60` 行改写为 `296,305` 并删去「本期 `000`」；`4.1` 行里涉及同域名页面的状态句一律按当次抓取重写，不继承上期结论。**
2. **`112` 期 `4.2` 第 `51` 行 `Hy4`（旗舰）两仓 `15,539` / `1,851`（合计 `17,390`）与同表第 `50` 行「全族五仓 `53,384`」相矛盾。** 按 `112` 期同表三仓 `36,261` 实算：`36,261 + 17,390 = 53,651 ≠ 53,384`。`113` 期抓取 `tencent/Hy4` `15,313` / `tencent/Hy4-base` `1,810`，两仓 `17,123`，`36,261 + 17,123 = 53,384` 与全族值吻合 —— 上期第 `51` 行两仓数字偏大 `267`。**处置：`113` 期第 `51` 行写 `15,313` / `1,810`（`17,123`）；「全族合计」必须与分部之和当场对账。**
3. **`112` 期 `4.1` 第 `76` 行（`Hy4.1 flash` · `WorkBuddy` 限时免费）写「距今 `34` 天」，与同期摘要 / 第七章「按 `12/27` 距今 `35` 天」相差 `1` 天。** 同期两处口径不一致（`4.1` 按逐期 −1 推进、正文按日历差直算）。**处置：`113` 期统一按 `4.1` 逐期 −1 口径写 `33` 天，摘要与第七章同写 `33` 天；「同一截止日在 `4.1` 与正文的天数差」列为出刊前必检项。**
4. **`112` 期 `4.1` 第 `5` / `70` / `72` 行（`12/31` 到期的三行）写「距今 `3` 天」，与同期摘要第五条、脚注 ① B 桶「`12/31` 距今 `4` 天」矛盾。** `112` 期基准日 `12/27` 到 `12/31` 为 `4` 天，但三行按「上期 4 天 −1」写成了 `3` 天。**处置：`113` 期三行统一写「距今 `2` 天」并在摘要、脚注 ① B 桶同写 `2` 天；`12/31` 到期行以 `4.1` 为唯一口径。**

---

"""

CH6 = """## 六、避坑提示（本期补入 4 条：483–486）

- **`483` 聚合页「总数 −N」要拆成「改名同卡」与「真实下架」两笔，不能只报净差。** 本期 `AIHOT` `57 → 54`（净 `−3`），但 `Offer` 集合比对是 `out 8 / in 5`：`5` 张是同一张卡改了标题（`TRAE 签到`、`商汤小浣熊免费版`、`商汤小浣熊新用户`、`Nace Drex` 去掉 `≈¥` 前缀），真正消失的是 `Fortytwo` / `模思 MOSS-MOVA-1.1` / `WorkBuddy Hy4 flash 限免` 三张；折算额 `¥808 → ¥703`（`−105`）与 API 项 `36 → 32`（`−4`）各自独立变动。**判据：① 先做 `Offer` 集合 `in` / `out`；② `out` 里按「标题归一化后是否与 `in` 一对一」拆同卡改名；③ 净差 = `in − out`，下架数 = `out − 改名同卡`；④ 项数、折算额、API 项三个数分别写、不互相推算（接避坑 `438`）。**
- **`484` 同字节 + `md5` 变只能写「文件换过、读数未变」，`+1` 字节也要照记。** 本期 `ag_pricing.html` `+1,420`（`294,885 → 296,305`）、`runware_pricing.html` `+1`（`880,105 → 880,106`）、`qoder` 两页各 `−3,000`（`305,085 → 302,085` / `295,881 → 292,881`）—— 四者可见文本逐字相同、`md5` 全变；`freellm.net` `147,365` 同字节但 `md5 f597f8ec → ddb58509`，四格读数全平；`runway_pricing` 两份本期同字节同 `md5 661c1741`（上期第二份还差 `115,577` 字节、是半截）。**判据：① 同字节先看 `md5`，`md5` 同才写「逐字节未变」；② `md5` 变而文本同 → 只记字节与动态头，不写「改版 / 刷新了数据」；③ 上期半截件本期转完整，要同时写「字节差」与「恢复完整」两件事；④ `+1` 字节也保留，不四舍五入成「未变」（接避坑 `421` / `454`）。**
- **`485` 页面大幅变小先看是「模板表格行减少」还是「活动文案撤下」，别把模板变动当活动变化。** 本期 `volcengine.html` / `volcengine_free.html` 同步骤减 `41,603` 字节（`1,997,550 → 1,955,947`、两份同字节不同 `md5`），但 `Seedance 2.6 flash` 的 `8折` `12` 处、`2027 年 1 月 14 日` `2` 处、活动起止逐字全未变；变的只是页面时间戳（`12/27 18:42:54 → 12/28 19:23:35`）与 `Doubao-Seed-2.0-pro` `5 → 4` / `mini` `7 → 6` 的行数。**判据：① 先对「活动关键词 + 日期逐字」做词频与文本 diff，再写字节；② 行情 / 模型表页的行数变化与活动条款分开写；③ 同域两份页同字节不同 `md5` 不互证「同步更新」（接避坑 `477`）。**
- **`486` 跨页同字节 / 同 `md5` 只是本期巧合，不能假定两页下期仍同步。** 本期 `glm54.html` 由 `0` 恢复 `239,095`，与 `zhipu_models.html` `57,344 → 239,095` **同字节同 `md5 4b6abd99`**；`runway_pricing.html` 与 `runway_pricing2.html` 也同为 `1,510,266` / `661c1741`；但 `volcengine` 两份同字节却 `md5` 不同（`81e71e60` / `da9088b3`）；`ag_home` 与 `deepmind_blog` 本期同时归零。**判据：① 两句「同源两页」本期只写「本期同字节同 `md5`」，不写「永远一致」；② 同字节不同 `md5` 的「双胞胎页」单独标注（`volcengine`）；③ 一页恢复只代表该页，`ag_home` 归零不妨碍 `/pricing` 可读（接避坑 `479`）。**

---

"""

CH7 = """## 七、按任务选型速查（延续 112 期 · 本期改 `20` 行）

| 你想要 | 选这个 | 本期变化 | 边界 |
| --- | --- | --- | --- |
| **零成本调 API、要免费池** | `OpenRouter` `:free` 池 | **全量 `496` 持平（进 `0` / 出 `0`）；五格 `17/14/18/94/27` 全平；`:free 14` 与零价 `18` 逐条不变（`zero diff` / `free diff` 均空）** | **`max_price=0 17` 含 `lyria` 三条；`prompt=0 18` 还含 `openrouter/free`；`:tee` 与主行不相加** |
| **想用混元新 Flash、要免费额度** | `腾讯混元 Hy4.1 flash` · `WorkBuddy` | **限时免费至 `2027-01-31`（媒体转述；按 `12/28` 逐期口径距今 `33` 天）；第 `6` 天** | **产品内限免、不是 API 免费；未取到 `WorkBuddy` 官方页；`AIHOT` 的 `WorkBuddy Hy4 flash` 卡本期已下架（与 `Hy4.1 flash` 不是同一张）** |
| **想调 `Hy4.1 flash` API** | `openrouter.ai` 的 `tencent/hy4.1-flash` | **主行 `$0.035` / `$0.1405` / `$0.0015` 未动；`:tee` 三项停在 `112` 期 `+300.0%` 后的 `$0.60` / `$2.40` / `$0.06`** | **`:tee` 是可信执行环境变体、不与主行相加；`hy4-flash` 同价未下架** |
| **便宜调 DeepSeek 新 Flash** | `openrouter.ai` 的 `1214` / `1214:batch` | **`1214` 主行 `$0.02` / `$0.10` / `$0.018` 未动；`1214:batch` 输入 `$0.020 → $0.024`（`+20.0%`）/ 输出 `$0.115 → $0.143`（`+24.3%`），回收了 `112` 期的降幅大半** | **`batch` 仍贵于主行？主行 `$0.02/$0.10` 比 batch 新价 `$0.024/$0.143` 更低；批量前先算** |
| **30B 开源多模态、单卡本地跑** | `meta-models/Muse-Glimmer-1.5-30B` | **`83,905`（`0`）/ `2,232` 赞（`+125`，详情）；`OpenRouter` 输入 `$0.29 → $0.30`（`+3.4%`）、缓存 `+2.6%`；`top_provider` 上下文回弹到 `1,048,576`、输出 `943,718`** | **`Apache-2.0`；`?author=meta-models` 列表 `83,905`/`2,210` 点赞滞后 `22`** |
| **新开源、要 `:free` 同日可调** | `prime-intellect/intellect-4` / `:free` | **`4,590`（`0`）/ `310 → 348` 赞（`+38`）；`INTELLECT-4-BF16` `840`（`0`）/ `9 → 10`（`+1`）；`:free` `$0`/`$0` 不变** | **`MIT`；`:free` 仍在池；`lastModified 12/24 13:24Z` 未变** |
| **半导体 IC 设计 agent** | `nex-agi/Nex-IC` | **`675`（`0`）/ `12` 赞（`0`）；`$0.60`/`$2.40`、`262K` 不变；同族 `Nex-IC-Flash` `282`（`0`）/ `10`（`0`）** | **`MIT`；约 `749B`；`Nex-IC-Flash` 为 `license: other`** |
| **NVIDIA 新 MoE 开源** | `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` | **`22,136`（`0`）/ `1,245` 赞（`+62`）；`40` 文件（`0`）、`lastModified 12/23 22:19Z` 未变** | **`openmdw-1.1` 须读原文；`OpenRouter` `496` 条仍无 id；`?author=nvidia` 列表 `1,232` 点赞滞后 `13`** |
| **NVIDIA 4B 级小模型** | `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B` | **第 `7` 期：`GGUF` `122,439`/`483`、`NVFP4` `3,214`/`90`、`BF16` `7,023`/`333`；合计 `132,676`/`906`（`0`/`+137`）** | **`license: other`；`?author=nvidia` 列表点赞滞后 `15`/`1`/`8`；`OpenRouter` 无 id** |
| **要便宜的开源 `:free` 国产档** | `z-ai/glm-5.3:free` | **仍在 `:free 14` 池内，`$0`/`$0`、`1M` / `943,718`；主线 `z-ai/glm-5.4` `$1.4`/`$4.4`、`1M` 本期未动** | **随时可摘；目录字段能加能删、不入 `4.1`（避坑 `469`）** |
| **监控平台侧价格 / 字段变动** | `OpenRouter` 全量 `pricing` | **`9` 行变动（全数字）、`3` 处非价格字段；`expiration_date 25 → 26`、`is_open_weight 200`、`alias 29` 持平** | **`ling-3.1-flash` 三项 `+433.3%`、`nemotron-3.5-lightning` 输入 `+100.0%`、`qwen3.8-27b` 输出 `−14.8%` 但缓存 `+195.0%`** |
| **一键跑 `Qwen4`（`4-bit`）** | `unsloth/Qwen4-35B-A3B-GGUF` | **`46,486,217`（`0`）/ `4,971` 赞（`+72`）；`GGUF` 合计 `146,988,594`（`+103,114`、进 `16` / 出 `16` / 留 `184`）；`81.89×`** | **`limit=200` 是下界；留榜下载全平、增量全在进出榜；`unsloth` 倍数微降** |
| **搬官方权重、要可审计** | `Qwen/Qwen4-35B-A3B` | **`567,520`（`0`）/ `12,041` 赞（`+141`）；`-FP8` `531,937`（`0`）/ `1,159`（`+3`）** | **`downloads` 近 `30` 天口径；`?author=Qwen` 列表 `567,520` / `12,022`（点赞滞后 `19`）** |
| **医疗影像/文本离线检索** | `google/embeddinggemma-biomed` | **第 `12` 天 `2,565`（`0`）/ `487` 赞（`+33`）；`GGUF` 仓 `4,118`（`0`）；三仓下载全平** | **`HAI-DEF Terms`（`license: other`）；分数官方自报** |
| **最强国产旗舰、但只能调 API** | **MiniMax `M4` / `H3-Image`** | **`MiniMax-M4` 官方仓仍无；`www.minimaxi.com/pricing` 同字节、`md5 71c887ff`、第二版第 `41` 天无日期** | **第三方仓是社区蒸馏；`minimax_m4blog` `164,909`（`+47`）** |
| **要一个 `$0` 的浏览器 agent 额度** | `Google Antigravity` 个人免费档 | **`/pricing` `296,305`（`+1,420`、`md5 ae014e97`、可见文本同）：`$0/month`、`Models included` `6` 处、`Gemini Helium` / `Hydrogen` 各 `7`** | **`ag_home` 归零（`0` 字节）无旁证；Pro `$19.99`、Ultra `From $99.99`；周配额仍无数字（第 `36` 期）** |
| **要一个「替你在电脑上点」的免费时长** | `OpenAI Skydive` 假期促销 | **`ChatGPT Plus`（EEA / 英国 / 瑞士除外）或 `Business` 标准席每周 `60` 分钟 `Default` 速度免费，到 `2027-01-02 10:00 PT`（第 `10` 天、距今 `6` 天）** | **自动灰度、无需报名；三页字节全同、`md5` 变；`openai_index_astra` `584,074`（`+27`）** |
| **写代码、要平台内免费模型** | `OpenCode` `-free` 池 | **`10` 个唯一 `id` 不变；页 `135,702`（同字节、`md5` 同值 `f071490f`）** | **`limited time` 无结束日；`hy4-flash-free` 展示名维持 `Hy4.1 flash Free`** |
| **国内免费额度、要一页看全** | `AIHOT` Token 羊毛 | **`54` 项（`−3`）/ `¥703`（`−105`）/ 页 `197,456`（`+699`）；`32` 项 API（`−4`）；`Offer` `8` 出 `5` 进（真实下架 `3` 张）；核实日 `12/28` `46` 张（字符串 `47`）** | **折算自报、不配平；未随批 `8` 张；`12/31` 到期卡距今 `2` 天** |
| **视频/图像分发层促销** | `Runway` / `Runware` / `fal` | **`Runway` 两份 `pricing` 均完整 `1,510,266`（同 `md5 661c1741`）、`runway_news` 仍 `0`；`Runware` `880,106`（`+1`）；`fal` `533,543`（同字节、`md5 afffe471`）、第 `21` 次复核** | **`Kling 4.0` 促销与 `Black Friday` 均已过期、`44%` 命中是 CSS；`fal` `12/21` 已过第 `8` 天** |
| **查一次性限时表 / 已过期清单** | 本期 `4.1`（`76` 行） | **`Qoder` 到期第 `15` 天（`302,085` / `292,881`）；`12/31` 距今 `2` 天；`Skydive` `1/3` 距今 `6` 天；`Hy4.1 flash` · `WorkBuddy` 限免 `1/31` 距今 `33` 天** | **带小时短语保留上期小时位、只进天数；`Devin pricing 404` 第 `19` 期；`fal` 领取日 `12/21` 已过仍在 `4.1`** |

---

"""

CH8 = """## 八、本期信源体系更新

**① 本期主抓（窗口 `12/27 22:15 → 12/28 20:10`）：** `openrouter.ai/api/v1/models` 全量 `496` ＋ 切片（`?max_price=0` 同抓次取三次，`md5` 不一致仅因 `benchmarks` elo、`or_free.json` / `or_free108.json` 同为 `a8943770`）＋ `q=ling-` / `q=glm-5.4` / `q=qwen4` / `q=minimax-m4` / `q=glm-5.3` / `q=muse-ember` / `q=particle` / `q=deepseek-v4.1-flash` / `q=qwen3.8-27b` / `q=kimi-k3` 等单查；`hf-mirror.com` 的 `27` 单位详情 ＋ `inclusionAI/Ling-3.3-flash` 详情 `ling33.json` ＋ `?author=inclusionAI`（`20`）＋ `zai-org/GLM-5.4` / `-BF16` / `-FP8` 详情 ＋ `?author=zai`（`30`）、`?search=GLM-5.4`（`30`）＋ `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-{GGUF,NVFP4,BF16}` 三仓详情 ＋ `tencent/Hy4.1-flash` / `-INT4` 详情 ＋ `?author=` 列表（`qwen` `40`、`tencent` `25`、`nvidia` `25`、`baidu` `43`、`tmlab`、`meta-models` `14`、`deepseek` `15` / `30`、`minimax` `20` / `24`、`zai` `30`、`mistralai`、`primeintellect`、`nex-agi`、`moonshot`、`google`、`perplexity`）＋ `?search=Qwen4-35B-A3B-GGUF&limit=200`；`aihot.news/free-tokens`（`197,456`）＋ 首页（`233,838`）；`freellm.net`（`147,365`）；`runway.com/pricing` 两份（均 `1,510,266` 完整）＋ `runway.com/news`（`0`）；`runware.ai/pricing` 两份（`880,106` / `880,105`）；`fal.ai/happy-wan`（`533,543`）；`opencode.ai/docs/zen`（`135,702`）；`docs.qoder.com/zh/events/minimax-m4-discount` / `docs.qoder.cn/events/minimax-m4-discount`（`302,085` / `292,881`）；`antigravity.google/pricing`（`296,305`）＋ `antigravity.google/`（`0`）；`openai.com/index/introducing-gpt-6-3-astra/`（`584,074`）＋ `openai.com/pricing`（`864,700`）；`docs.devin.ai/desktop/models`（`746,611`）；`autoclaw.zhipuai.cn/blog/news`（`72,494`）；`www.minimaxi.com/pricing`（`289,188`）；`deepseek.com` 价目（`29,632`）；`OpenAI` `Skydive` 产品页（`431,235`）＋ 帮助中心（`115,805`）＋ `promo`（`75,581`）；`anthropic.com/pricing`（`1,490,893`）＋ `anthropic.com/news/claude-opus-5-6`（`554,476`）＋ 新闻列表（`349,910`）；`moonshot.html`（`368,128`）＋ `kimi.com` 博客列表（`292,818`）＋ 首页（`79,787`）；`volcengine.html` / `volcengine_free.html`（均 `1,955,947`、`md5` 不同）；`sf_models`（`545,638`）、`bailian_models`（`150,147`）、`hf_papers`（`282,338`）、`gh_trending`（`534,109`）、`glm54.html` / `zhipu_models.html`（均 `239,095`、`md5 4b6abd99`）、`deepmind_blog`（`0`）；`IT之家` / `量子位`（`qbitai` `67,879`）等媒体索引只作线索。

**② 端点清单：** 本期 **`238` 个端点**（与 `112` 期同一份清单，**无新增、无删除**）；按 URL 分组：`or` `21` / `hf` `81` / 站点 `136`；`238` 行 ＝ `236` 个唯一文件名 ＋ `mistral_news.html` / `xai_news.html` 各重复 `1` 行。

**③ 本期 `000` / 缺口（`22` 个 `0` 字节文件 / `24` 行，全在站点侧；`HF` `81` 端点全 `200`、`or` `21` 端点全 `200`）：** `aa_home`、`ag_home`、`aihot_vx`、`cognition_blog`、`deepmind_blog`、`gblog_ai`、`grok_pricing`、`hn_front`、`lmarena`、`meta_ai_blog`、`meta_blog`、`mistral_news`（`×2`）、`mistral_news2`、`openai_chatgpt_pricing`（`301`）、`papers_hf`、`perplexity_blog`、`runway_news`、`runway_news2`、`runway_news3`、`windsurf_pricing`、`windsurf_pricing2`、`xai_news`（`×2`）＝ `000` `20` 文件 / `22` 行 ＋ `301` `1` 文件 / `1` 行 ＋ `200` `1` 文件（`glm54` 已恢复、清单位空）。**本期恢复 `200` 两个**：`glm54`（`0 → 239,095`）、`runway_pricing2`（`1,394,689` 半截 → `1,510,266` 完整）；**本期新归零两个**：`ag_home`（`227,860 → 0`）、`deepmind_blog`（`29,864 → 0`）；`leiphone` 为 `404`（`1,289` 字节响应体、非 `0` 字节，已移出 `0` 字节清单）；`devin_pricing` / `devin_changelog` 仍 `404`。**长期缺口**：`lmarena`（第 `44` 期）、`grok.com/pricing`（第 `32` 期）。

**④ `404` / `403` / `412` / `301`：** `404` ＝ `autoclaw_m11w5`–`m11w9`（各 `19,028` 字节）、`devin_changelog`（`581,948`）、`devin_pricing`（`504,315`）、`gh_touchanything`（`132`）、`ithome_ai`（`2,192`）、`leiphone`（`1,289`）、`qoder_events`（`117,404`）；`403` ＝ `geekpark`（`110`）、`ms_ai_blog`（`5,212`）、`producthunt_ai`（`5,279`）；`412` ＝ `caict`（`2,499`）；`301` ＝ `openai_chatgpt_pricing`（`0` 字节）。

**⑤ 新信源抽样（用户 `T0–T4` 清单）：** 本期未扩大抽样，沿用 `098` 的 `27` 个抽样结论（`11` 个 `200`、`16` 个 `000`/`403`/`404`）；`aihot.news` 主站可读；本期新读 / 复读的页面：`inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1` 等 `4` 个新仓（仅 `?author=` 列表）、`zai-org/GLM-5.4` 三仓详情与 `?author=zai` / `?search=GLM-5.4`、`nvidia` `Dory2.0-4B` 三仓详情、`tencent` `Hy4.1-flash` 两仓详情、`antigravity.google/pricing`、`runway.com/pricing` 两份、`glm54.html`（恢复）、`sf_models`（新增 `Hy4.1-flash` 上架行）。

---

"""

CH9 = """## 九、来源与核查说明

**本期一手来源（按引用顺序）**：`openrouter.ai/api/v1/models`（全量 `496` 与 `max_price=0` / `:free` / `:batch` / `:tee` 子集，`id` 已落盘）；`hf-mirror.com/api/models/` 的 `27` 个跟踪单位与 `inclusionAI/Ling-3.3-flash`、`zai-org/GLM-5.4`（含 `-BF16` / `-FP8`）、`nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-{GGUF,NVFP4,BF16}`、`tencent/Hy4.1-flash` 与 `-INT4`、`meta-models/Muse-Glimmer-1.5-30B`、`Qwen/Qwen4-35B-A3B` 与 `-FP8`、`nvidia/Qwen4-35B-A3B-NVFP4`、`PrimeIntellect/INTELLECT-4` 与 `-BF16`、`nex-agi/Nex-IC` 与 `-Flash`、`nvidia/Nemotron-Labs-Cascade-3-30B-A3B`、`mistralai/NemoChonk-Nano-95B-A7B-Preview` 与 `-Flash-422B-A24B-Preview`、`google/embeddinggemma-biomed` 三仓、`deepseek-ai/DeepSeek-V4.1-Flash-1214`、`perplexity-ai/hydra-1-flash`、`PHANES-AI/TouchAnything-v2` 与 `TouchWAM-Pretrain`、`tencent/LIVoice-Simul-4B`、`XingChen-AGI/Xing-VL2.0-Decision-20261215`、`PhaiModelLab/Phai-M1`、`meituan-longcat/LongCat-2.5` 与 `-2.0`、`thinkingmachines/Inkling-2-Mini` 与 `-Base`、`Amazon-FMR/Ergo` 系、`baidu/Unlimited-SVG`、`LumineResearch/Lumine2`、`inclusionAI/Ming-Image-0.2-Design`，以及 `?author=` 列表与 `?search=Qwen4-35B-A3B-GGUF&limit=200`；`aihot.news/free-tokens`（`197,456`）＋ 首页（`233,838`）；`freellm.net`（`147,365`）；`runway.com/pricing`（两份均 `1,510,266` 完整）＋ `runway.com/news`（`0`）；`runware.ai/pricing`（`880,106` / `880,105`）；`fal.ai/happy-wan`（`533,543`）；`opencode.ai/docs/zen`（`135,702`）；`docs.qoder.com/zh/events/minimax-m4-discount` / `docs.qoder.cn/events/minimax-m4-discount`（`302,085` / `292,881`）；`antigravity.google/pricing`（`296,305`）＋ `antigravity.google/`（`0`）；`openai.com/index/introducing-gpt-6-3-astra/`（`584,074`）＋ `openai.com/pricing`（`864,700`）；`docs.devin.ai/desktop/models`（`746,611`）；`autoclaw.zhipuai.cn/blog/news`（`72,494`）；`www.minimaxi.com/pricing`（`289,188`）；`deepseek.com` 价目（`29,632`）；`OpenAI` `Skydive` 产品页（`431,235`）＋ 帮助中心（`115,805`）＋ `promo`（`75,581`）；`anthropic.com/pricing`（`1,490,893`）＋ `anthropic.com/news/claude-opus-5-6`（`554,476`）＋ 新闻列表（`349,910`）；`moonshot.html`（`368,128`）＋ `kimi.com` 博客列表（`292,818`）＋ 首页（`79,787`）；`volcengine.com` 方舟模型列表双份（均 `1,955,947`、`md5` 不同）；`glm54.html` / `zhipu_models.html`（均 `239,095`、`md5 4b6abd99`）；`sf_models`（`545,638`）；`bailian_models`（`150,147`）；`hf_papers`（`282,338`）；`gh_trending`（`534,109`）。

**二手/聚合来源（已标注）**：`AIHOT`（羊毛页、首页，只作线索与转引）；`freellm.net`（第三方名录）；`IT之家` / `量子位` / `TechCrunch` / `The Verge` 等媒体索引（只作线索）；`WorkBuddy` 限免与 `Hy4.1 flash` 规格仍为 `IT之家` `12/24` 两条转述（媒体口径、未见官方页）；`sf_models` 的 `Hy4.1-flash` 上架条目为厂商模型站一手、具体限免起止仍以媒体口径为准；外部检索到的第三方讨论**未落盘、未直抓，本期不据此改写一手数字**。

**核查纪律**：① 每个数字都来自当次抓取的原文，**不做跨期相加、不做跨名单相减**；② `HF` 读数来自镜像（`huggingface.co` 本机 `000`，本期 `81` 端点全 `200`）；③ `downloads` 为近 `30` 天口径、**可负增长、可整批刷新、可整月冻结**；④ 聚合器**只作方向证据，不作官方口径**；⑤ **页字节一律 `wc -c`、同抓次配对**；⑥ **「公告日」「仓的 `createdAt`」「上架日」三件事分开写**；⑦ **没取到的页写「未复核」，不写「没变化」**；⑧ **半截响应整次作废**（避坑 `468` / `475`）；⑨ **`200` 空体按 `0` 字节记**（避坑 `479`）；⑩ **`pricing` 字典变动先拆「数字变动 / 仅删字段」；非价格字段再单列**（避坑 `459` / `481`）；⑪ **平台价与官方价分列**；⑫ **开源权重与免费 API 分四层核**；⑬ **同字节看 `md5`，同 `md5` 才写逐字节未变**；⑭ **`?author=` 列表与详情冲突以详情为准，并把接口名写出来**（避坑 `482`）；⑮ **免费池每期做集合 `in` / `out`**（避坑 `463`）；⑯ **`:batch` / `:tee` / `:free` / `~` 先归一化到主线再数模型**（避坑 `464` / `476` / `480`）；⑰ **聚合页总数变化拆「改名同卡 / 真实下架」**（避坑 `483`）；⑱ **页面变小先看模板行减少还是活动撤下**（避坑 `485`）；⑲ **同字节 + `md5` 变只写文件换过**（避坑 `484`）；⑳ **权威仓 / API 目录 / 下游平台三处分开写、不互证「免费」**（避坑 `473`）。

**已知限制**：① `Hy4.1 flash` 的 `WorkBuddy` 限免仍只读到 `IT之家` `12/24` 两条转述，**未取到 `WorkBuddy` 官方页**；② `HF` 两仓 `license: other` → `tencent-hy-license` 未读 `LICENSE` 原文；③ `ag_home` 本期归零、`/pricing` 的周配额仍只写 `Baseline agent quota refreshed weekly`、无数字（第 `36` 期）；④ `Ling-3.3-flash` 只有仓元数据，**未读模型卡正文**；`Uni-Merge` 四个新仓只读到列表行、**未取单仓详情**；⑤ `GLM-5.4` 的 `license: other` 未读 `LICENSE` 原文；⑥ `Muse-Glimmer-1.5-30B` 列表点赞 `2,210` 与详情 `2,232` 差 `22`，以详情为准；⑦ `Hy4.1-flash` / `GLM-5.4` / `Qwen4` 列表下载数本期追平详情、点赞仍滞后，正文只作滞后证据；⑧ `Devin` `pricing` / `changelog` 均 `404`，仍不可作条款依据；⑨ `meta-models/Muse-Ember` 仓仍取不到（`[]`），与 `OpenRouter` 两处不一致**本期未解释**；⑩ 带小时的倒计时**保留上期小时位、只进天数**，不足一天的部分未逐行重算；⑪ `Skydive` 两页 `Updated` 相对时间为渲染值、未作条款证据；⑫ `AIHOT` 的 `Offer` 改名前缀去 `≈¥` 为页面排版所致，**折算额逐条未逐一核**；⑬ `volcengine` 页 `−41,603` 仅从文本 diff 定位到时间戳与 `Doubao-Seed-2.0-pro` / `mini` 行数，**未逐行核对表格**；⑭ `huggingface.co` 本机仍 `000`、`HF` 全部走 `hf-mirror.com`。

---

"""

FOOT = """### ④ 本期第四章脚注

**① 三态分布（按 `CSV` 逐行实算；`CSV` 本期已重跑，`@@TOTAL@@` 条与表体一致）**：

- **【A】已过期但状态仍非收口态：`@@A@@` 条（`112` 期 `45`，`@@D_A@@`）** —— 桶内最老的仍是 `腾讯老混元` 停服（`09-30`，**已过 `89` 天**，`Q04` 连续第 `83` 期未决）；`豆包工作 30 天订阅`（`10-17`，已过 `72` 天）、`腾讯智能体平台元器`（`10-29`，已过 `60` 天）；`fal HappyWan` 领取日 `12/21` 已过、行仍 `🟢` 生效中（页未撤、文案未改）；最年轻的仍是 `杭州全城 Coding`（`12-09`，已过 `19` 天）。**本期 A 桶无进出。**
- **【B】14 天内到期：`@@B@@` 条（`112` 期 `9`，`@@D_B@@`）** —— 六条 `12/31`（`Gemini 3.8 Flash`、`Moonshot K2`、`腾讯云 TokenHub`、`微信小程序`、`Hy4 flash` 工作台限免、`七牛云 Conatus`）＋ `Runway` 企业版（`12/31` `Sign by 12/31`，距今 `2` 天；`promoBanners` 第一条 `expiresAt 2026-12-23` 已过、行仍 `🟠`）＋ `OpenAI Skydive` 假期促销（`1/3`，距今 `6` 天）＋ `Anthropic` 假期用量翻倍（`1/4 08:00` 北京，距今 `7` 天）。**`12/31` 距今 `2` 天。**
- **【C】已结束：`@@C@@` 条（`112` 期 `9`，`@@D_C@@`）** —— `Qoder MiniMax M4`、`电信星辰 MaaS`、`Cognition Devin` 试用档、`MiniMax H3-Image` 旧版仍在；**本期 C 桶无进出**。
- **【D】无截止日：`@@D@@` 条（`112` 期 `233`，`@@D_D@@`）** —— `4.2` 补入 `0` 行（`80 → 80`）；无旧名归并。
- **【E】窗口外（>14 天）：`@@E@@` 条（`112` 期 `2`，`@@D_E@@`）** —— `腾讯混元` `Hy4.1 flash` · `WorkBuddy` 限时免费（`1/31`，距今 `33` 天）＋ `火山引擎` `Seedance 2.6 flash` 限时 `8` 折（`1/14`，距今 `17` 天）。
  **对账：`A@@A@@ + B@@B@@ + C@@C@@ + D@@D@@ + E@@E@@ = @@TOTAL@@`。** ✅ **`CSV` 按 `113` 表体重建，`@@TOTAL@@` 条与表体一致**；**`@@TOTAL@@ = 4.1 的 76 + 4.2 的 80 + 总账并入的 142`**；**`298 → @@TOTAL@@`（`4.1` 补入 `0`、`4.2` 补入 `0`，无删行）**。

**② 色标与状态双口径（按 `CSV` 实算，共 `@@TOTAL@@`）**：

- **色标（状态列行首）**：🟢`@@GREEN@@`（`112` 期实取 `223`，`@@GDIFF_P1@@`）/ 🟡`@@YELLOW@@` / ⚠`@@WARN@@` / 🟠`@@ORANGE@@` / ⚪`@@WHITE@@` / 🔴`@@RED@@` / 空`@@EMPTY@@` ＝ **`@@TOTAL@@`**
- **`classify()`（状态列语义）**：`live @@LIVE@@`（`112` 期实取 `222`，`@@LDIF_P1@@`）/ `pending @@PENDING@@` / `unclear @@UNCLEAR@@` / `switch @@SWITCH@@` / `over @@OVER@@` / `crit @@CRIT@@` ＝ **`@@TOTAL@@`**

**本期净变化：`0` 状态改档、`0` 色标改档（`4.2` 全部 80 行状态列色标与 `112` 期同值；`4.1` 无色标变动）；`0` 归档 / `0` 改期 / `0` 补入 / `0` 移出。**

**⚠️ `🟢` 与 `live` 差 `@@GDIFF@@`，第 `26` 期仍在 —— 结构性差额，不是错误。** 差额出在 `OpenCode DeepSeek V4.1 Flash` 那一行（状态列同时含「口径」与「存疑」，`classify()` 先命中 `unclear`，色标却是 `🟢`）。**处置：差额每期实跑、不当常数、不追改历史。**

**③ 逐行 diff（按行名对齐）**：

- **`4.1` 共 `76` 行（`76 → 76`，补入 `0` 行）**：**实质改写 `@@S41_SUB@@` 行**；**仅换数字 `@@S41_NUM@@` 行**（天数 `±1`、期数推进等）；**一字未动 `@@S41_SAME@@` 行**。**口径：带小时的短语保留上期小时位，只进天数**（第九章已知限制第 `10` 条）。
- **`4.2` 共 `80` 行（`80 → 80`，补入 `0` 行）**：**实质改写 `@@S42_SUB@@` 行**；**仅换数字 `@@S42_NUM@@` 行**；**一字未动 `@@S42_SAME@@` 行**。
- **`0` 归档 / `0` 改期 / `0` 补入 / `0` 移出**：**`4.1` `76 → 76`、`4.2` `80 → 80` → 总账 `222 → 222`、`CSV` `298 → 298`**。`OpenRouter` 免费档行读数 `496/17/14/18`（`112` 期 `496/17/14/18`）。

**④ `114` 期强制动作（`12` 条）**

1. **`496` 持平第 `1` 期**：全量是否再动、进 / 出各几条；`:tee 27` 是否续变；`ling-3.1-flash` 三项 `+433.3%`（`$0.40` / `$1.20` / `$0.08`）是否站稳或再调；`qwen3.8-27b` 缓存 `+195.0%` 是否续动；`muse-glimmer-1.5` 上下文 / 输出上限回弹后是否再降；`ling-3.2-flash` 的 `expiration_date 2027-01-04` 是否保留；`:free 14` 与零价 `18` 是否仍逐条不变。
2. **`pricing` `9` 行变动第 `1` 期**：`nemotron-3.5-lightning` 输入 / 缓存 `+100.0%` 是否续涨；`gemma-4-26b-a4b-it` / `gemma-4-31b-it` 双涨是否并轨；`1214:batch` 回涨 `+20.0%` / `+24.3%` 是否延续、主行 `$0.02` / `$0.10` 是否跟涨；`qwen3.8-27b` 输出 `−14.8%` 与缓存 `+195.0%` 方向是否持续；`ergo-1.0:batch` 输出 `−8.8%` 是否续降。
3. **`AIHOT` `54` / `¥703`**：`54` / `¥703` 是否再降；`32` 项 API 是否续减；`Offer` 是否再有进出（`12/31` 到期卡 `微信小程序` / `七牛云` / `ScaleDown` 是否开始撤）；核实日 `12/28` `46` 张是否整批转 `12/29`、未随批 `8` 张是否转；`Fortytwo` / `MOSS-MOVA-1.1` / `WorkBuddy Hy4 flash` 三张下架是否回来；首页 `233,838` 是否回升。
4. **`HF` 冻结第 `1` 期**：`27` 单位 `+29` 后是否仍几乎全平、`LongCat-2.0` 是否续涨；`likes` `+278` 的 `13` 涨是否延续、`ERNIE-Preview` `−1` 是否扩大；`Qwen4` `GGUF` `146,988,594` 是否续涨、`unsloth` `46,486,217` 是否破、倍数 `81.89×`；`200` 条集合 `16` 进 `16` 出后是否再动。
5. **`Qwen4` 主仓点赞 `+141`**：`567,520` / `12,041`、`-FP8` `531,937` / `1,159` 是否续涨；`?author=Qwen` 列表 `12,022` 是否追上详情；`nvidia/Qwen4-35B-A3B-NVFP4` `19,945` / `498` 是否再涨。
6. **`GLM-5.4` 第 `6` 天**：主仓 `14,124` / `1,129`、`BF16` `18,256` / `131`、`FP8` `6,383` / `25` 走势；`?author=zai` 列表点赞 `1,124` 是否追上；社区首位 `AtomicChat` `59,995` / `242` 是否续涨；`OpenRouter` 是否仍 `$1.4` / `$4.4`。
7. **`Dory2.0-4B` 第 `8` 期**：三仓 `122,439` / `483`、`3,214` / `90`、`7,023` / `333` 是否动；`?author=nvidia` 点赞 `468` / `89` / `325` 是否追上详情；`OpenRouter` 是否出现 `id`。
8. **`Hy4.1 flash` 第 `7` 天**：`6,320` / `489` 与 `3,908` / `52` 是否续涨；`?author=tencent` 列表点赞 `474` / `49` 是否追上；`WorkBuddy` 限免官方页是否出现；`sf_models` 新增行是否保留。
9. **`Muse Glimmer` / `EmbeddingGemma` / `Mistral NemoChonk`**：`Muse` `83,905` / `2,232` 是否再涨、`GGUF` `2,027,049` / `573`、`NVFP4` `37,554` / `482`；`EmbeddingGemma` `2,565` / `487` 是否续涨；`Nano` `3,001` / `Flash` `1,081` 是否续涨；`OpenRouter` 三条价格是否再动。
10. **`Antigravity` / `Astra` / `Devin` / `MiniMax` / `AutoClaw`**：`/pricing` `296,305` 是否续保 `200`、`ag_home` 归零是否恢复；`Astra` 第 `19` 天 `Free` 是否出现；`Devin` `746,611` 与 `pricing 404` 第 `20` 期；`MiniMax M4` 第 `25` 天、`www.minimaxi.com/pricing` `md5 71c887ff` 是否再变；`AutoClaw` `M11W8` 第 `16` 天 / `M11W9` 第 `14` 天。
11. **`Runway` / `Runware` / `fal` / `OpenCode` / `Qoder`**：`Runway` 两份 `pricing` 是否仍同步完整 `1,510,266`、`promoBanners` `3` 条是否摘（企业版 `expiresAt 12/23` 已过 `5` 天、Kling 4.0 已过 `27` 天）、`runway_news` 是否恢复；`Runware` `880,106` 是否再变；`fal` `12/21` 已过第 `9` 天、`2` 段第 `22` 次复核；`OpenCode` `135,702` / `f071490f` 是否打破；`Qoder` 到期第 `16` 天是否摘页。
12. **`Skydive` / `Anthropic` / 火山 / `glm54` + 长期缺口**：`Skydive` 第 `11` 天（距今 `5` 天）；`Anthropic` 假期第 `7` 天（距今 `6` 天）；`Seedance 2.6 flash` `8` 折第 `7` 天（个人 `1/14` 距今 `16` 天）、火山页是否续缩；`glm54.html` 是否守 `239,095`、`zhipu_models` 是否同步；`ag_home` 与 `deepmind_blog` 归零是否恢复；长期缺口 `lmarena`（第 `45` 期）/ `grok`（第 `33` 期）/ `0` 字节文件 `22` 个重数。

---

"""
