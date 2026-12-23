# -*- coding: utf-8 -*-
"""108 期正文后部：CH5 / CH6 / CH7 / CH8 / CH9 / FOOT。"""

CH5 = """## 五、本期纠错清单（对 107 期）

1. **`107` 期第三章第 `1` 节写「`Hy4` 六项里四项一字不动」，跟踪清单是「五仓」——计数多算一项。** `27` 单位清单实算，`Hy4` 族只有 `tencent/Hy4`、`Hy4-base`、`Hy4-flash`、`Hy4-flash-FP8`、`Hy4-flash-base` 五仓（`107` 期同段后文也写「全族五仓合计 `54,110`」）；`108` 期逐仓（`15,326` / `2,116` / `29,549` / `3,986` / `3,239`，合计 `54,216`）逐条可对上 `hf_units.json`。**处置：`108` 期起逐仓计数一律从落盘 `hf_units.json` 实算，不再手数；`4.1` / `4.2` 与第三章第 `1` 节同改。**
2. **`107` 期第一章第 `1` 节写「零价 `18` 条（`pricing` 的 `prompt` / `completion` 同为 `0`）与 `:free 14` 同集合」——`18 ≠ 14`，不是同集合。** 实算：零价 `18` ＝ `:free 14` ＋ `lyria` 三条（`lyria-3-clip-preview` / `lyria-3-pro-preview` / `lyria-4`，按次计费、`prompt` / `completion` 记 `0`）＋ `openrouter/free` `1`（`id` 不含 `:free` 后缀）；`107` / `108` 两期逐条一致。**处置：`108` 期起写「`18 = 14 + 3 + 1`」并给差集 `id`，不再写「同集合」；`max_price=0 17 = 14 + 3`、`prompt=0 18 = 17 + 1` 同步写明。**
3. **`107` 期第一章第 `3` 节与第九章已知限制 ⑦ 只比了「`?author=` 列表 vs 详情」两个口径，漏了同一抓次第三个口径（`?search=` 列表）。** `107` 期同一轮里主仓 `Muse-Glimmer-1.5-30B` 有三个数：详情 `1,370`、`?search=Muse-Glimmer-1.5-30B` 列表 `1,370`、`?author=meta-models` 列表 `1,353`；同族 `GGUF` 两个列表也不同（`author` `344` vs `search` `347`）。`108` 期同三处为 `1,528` / `1,482` / `1,477`。**处置：`108` 期起同族合计与 `likes` 只取 `?author=` 一份清单，任一处 `likes` 冲突以详情为准，并把接口名写进同句（已同步第一章第 `3` 节、第三章第 `1` 节与 `4.2` 的 `Muse` 行）。**
4. **`107` 期第二章第 `4` 节与 `4.2` 行写「`Free models` 段 `12` 行文案」，同段标题却写「`11` 条」——`12` 是原始 HTML 里 `-free` 的出现次数、不是行数。** `opencode_zen.html` 实算：`-free` 原始 HTML `12` 次，唯一 `id` `11` 个（`jev-1.13-free` 出现 `2` 次，其余 `10` 个各 `1` 次）—— **段内只有 `11` 行**。**处置：`108` 期起只写「`11` 个唯一 `id`」＋「原始 HTML `-free` `12` 次（`jev-1.13-free` 出现 `2` 次）」，不写「`12` 行文案」（第二章第 `4` 节、`4.2` 行同改）。**

---

"""

CH6 = """## 六、避坑提示（本期补入 4 条：463–466）

- **`463` 「池子总数不变」≠「成员没换」：免费池必须做集合 `diff`，只报总数会漏掉换人。** 本期 `OpenRouter` 零价 `18` 与 `:free 14` 两格总数都不变（`107` / `108` 都是 `18` / `14`），但成员首次一进一出 —— 进 `particle-ai/particle-1:free`、出 `scaledown/toolcall-fast:free`（`zero diff in/out` 与 `free diff in/out` 同一个进、同一个出）；同门 `scaledown/toolcall:free` 仍在池。**每期必跑 `in` / `out` 两个集合；`:free` 后缀id与 `openrouter/free`、`lyria` 三条分开数，别把 `18` 当 `14` 的同义词（`107` 期纠错第 `2` 条）。**
- **`464` `:batch` / `:tee` / `:free` 都是路由后缀：`:batch` 进榜不是新模型上架，也不是降价。** 本期三条 `:batch`（`claude-opus-5.6:batch` / `claude-sonnet-5.6:batch` / `gemini-nano-banana-3:batch`）全为主线 `50%`、`created` 与主线同秒（`12-21 18:22 UTC`、`12-08 17:02 UTC`，均早于窗口）。**数「新模型」要先把两侧 `id` 归一化到主线（剥 `:batch` / `:tee` / `:free` 与 `~` 前缀）再比；本期 `488 → 488` 的 `4` 进 `4` 出里没有一条是新模型。**
- **`465` `expiration_date` 是目录字段，不是本报告的截止日、更不代表免费池关闭。** 本期 `OpenRouter` 新增 `4` 条 `expiration_date`（`z-ai/glm-5.3:free` 与别名 `~z-ai/glm-latest:free` 各 `2027-01-07`；`fireworks/ember-1` 与 `qwen/qwen3.8-2.4t-a95b` 各 `2027-01-19`），全量 `24 → 28`。**它不入 `4.1`、不写成「免费到期」**（避坑 `458` 同族）；两条 `:free` 的 `2027-01-07` 只说明平台给该 `id` 标了字段，**不能写成「`glm-5.3:free` 到 `1/7` 下架」** —— 免费池是否关闭看下一期 `:free` 集合。
- **`466` 双档期活动：截止列只写最早那档，另一档用中文日期写同行，别让 `norm_date` 取到后一个 `M/D`。** `火山引擎` `Seedance 2.6 flash` 限时 `8` 折是个人档 `2027-01-14 24:00`、企业档 `2027-01-31 24:00`（UTC+8）两档；`extract_deadlines.py` 的 `norm_date` 取「最后一个 `M/D`」为截止日，**同格写 `1/14` 与 `1/31` 会被解析成 `1/31`**。本期 `4.1` 行只写 `1/14`（个人档），企业档写成「2027 年 1 月 31 日 24:00」，CSV 落 `2027-01-14`。**双档期必须写明以哪一档入表。**

---

"""

CH7 = """## 七、按任务选型速查（延续 107 期 · 本期改 `21` 行）

| 你想要 | 选这个 | 本期变化 | 边界 |
| --- | --- | --- | --- |
| **零成本调 API、要免费池** | `OpenRouter` `:free` 池 | **`14` 条总数不变但成员换 `1` 个（进 `particle-1:free` / 出 `toolcall-fast:free`）；全量 `488 → 488`（进 `4` / 出 `4`，`:batch 91 → 94`）；`17/14/18/94/21`** | **`max_price=0 17` 含 `lyria` 三条；`prompt=0 18` 还含 `openrouter/free`；只报总数会漏掉换人（避坑 `463`）** |
| **便宜调 DeepSeek 新 Flash** | `openrouter.ai` 的 `1214` / `1214:batch` | **`1214` 缓存读 `$0.009 → $0.012`（`+33.3%`）、输入 `$0.034` / 输出 `$0.46` 未动；`1214:batch` 输入 `−13.3%` / 输出 `−18.1%`；`0813` 三项 `−50.0%`（回吐）** | **同抓次 `13` 行里 `3` 行是别名、独立 `10` 条；平台价单期快照** |
| **按官方价核 DeepSeek** | `docs.deepseek.com` 价目页 | **`29,608` 字节、`md5` 同值；新闻页 `113,924` 同值** | **闲时 `$0.15`/`$0.6`、峰时 `$0.3`/`$1.2`、缓存 `$0.003`/`$0.006` 均未动** |
| **30B 开源多模态、单卡本地跑** | `meta-models/Muse-Glimmer-1.5-30B` | **`36,579`（`+12,270`）/ `1,528` 赞（`+158`）；同族 `GGUF` `1,193,847`（`+259,705`）、`8` 仓合计 `1,413,279`、`32.6×`** | **`Apache-2.0`；`OpenRouter` `$0.30`/`$1.20`；`downloads` 近 `30` 天滚动** |
| **新开源、要 `:free` 同日可调** | `prime-intellect/intellect-4` / `:free` | **`1,636`（`+537`）/ `210` 赞（`+39`）；`INTELLECT-4-BF16` `269`（`+77`）/ `5`（`+1`）；`:free` `$0`/`$0` 不变** | **`MIT`；两仓 `lastModified 12/22 17:26–17:27Z` 落在窗口内；`:free` 仍在池** |
| **半导体 IC 设计 agent** | `nex-agi/Nex-IC` | **`314`（`+104`）/ `11` 赞（`+1`）；`$0.60`/`$2.40`、`262K` 不变；同族 `Nex-IC-Flash` `140`（`+33`）/ `10`** | **`MIT`；约 `749B`；`Nex-IC-Flash` 为 `license: other`** |
| **NVIDIA 新 MoE 开源** | `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` | **`11,344`（`+3,437`）/ `860` 赞（`+95`）；`BF16 31.6B`；`lastModified 12/22 09:20Z` 窗口内** | **`openmdw-1.1` 须读原文；本抓次 `OpenRouter` `488` 条仍无 id；详情 `860` vs 列表 `858`** |
| **NVIDIA 4B 级小模型** | `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B` | **首记：三仓 `BF16` `2`/`34`、`NVFP4` `2`/`11`、`GGUF` `0`/`21`（`created 12/20` 与 `12/22 16:14Z`）** | **`license: other`；详情为补抓、`likes` 比列表多 `1`；`OpenRouter` 未见对应 id** |
| **要便宜的开源 `:free` 国产档** | `z-ai/glm-5.3:free` | **仍在 `:free 14` 池内，`$0`/`$0`、`1M`；本期新增目录字段 `expiration_date 2027-01-07`（**不是**本报告排的截止日）** | **随时可摘；`:free` 与付费档 id 不同；目录字段不入 `4.1`（避坑 `465`）** |
| **监控平台侧价格 / 字段变动** | `OpenRouter` 全量 `pricing` | **`12` 行数字变动 + `1` 行仅字段（`muse-ember`）；`10` 处非价格字段；`is_moderated` `144 → 146`、`expiration_date` `24 → 28`** | **数字 / 字段分列；`13` 行里 `3` 行是别名（避坑 `459`）** |
| **一键跑 `Qwen4`（`4-bit`）** | `unsloth/Qwen4-35B-A3B-GGUF` | **`41,164,875`（`+1,132,737`）；`GGUF` 合计 `126,577,729`（`+4,423,706`、进 `20` / 出 `20`）；`86.5×`** | **`limit=200` 是下界；三分量全正；`unsloth` 结束两期持平** |
| **搬官方权重、要可审计** | `Qwen/Qwen4-35B-A3B` | **`475,674`（`+19,884`）/ `11,328` 赞（`+176`）；`-FP8` `468,589`（`+11,838`）/ `1,148`（`+3`）** | **`downloads` 近 `30` 天口径；主仓 `likes` 详情 `11,328` vs `?author=Qwen` 列表 `11,228`** |
| **医疗影像/文本离线检索** | `google/embeddinggemma-biomed` | **第 `6` 天 `1,847`（`+259`）/ `327` 赞（`+43`）；`GGUF` 仓 `3,243`（`+199`）；三仓下载全平一期后同步转涨** | **`HAI-DEF Terms`（`license: other`）；分数官方自报** |
| **最强国产旗舰、但只能调 API** | **MiniMax `M4`** | **第 `19` 天官方仓仍无；第三方 `5` 仓 `5,544`（`+156`）/ `6` 赞（`0`）** | **第三方仓是社区蒸馏；无开源时间表** |
| **要一个 `$0` 的浏览器 agent 额度** | `Google Antigravity` 个人免费档 | **`/pricing` 第 `9` 期 `200`（`344,795`、`−324`）；免费档 `$0/month` ＋ `2` 个模型；`ag_home` 恢复 `200`（`244,683`）** | **配额仍无数字（第 `30` 期）；可见文本只改 `Start Team Standard trial → Buy Team Standard`** |
| **要一个「替你在电脑上点」的免费时长** | `OpenAI Skydive` 假期促销 | **`ChatGPT Plus`（EEA / 英国 / 瑞士除外）或 `Business` 标准席每周 `60` 分钟 `Default` 速度免费，到 `2027-01-02 10:00 PT`（第 `4` 天条款未改）** | **自动灰度、无需报名；`macOS 26+` / Windows；帮助页 `−14,080` 只改相对时间** |
| **写代码、要平台内免费模型** | `OpenCode` `-free` 池 | **`11` 个唯一 `id` 不变；页 `136,109` 逐字节未变（`md5` 同）；`limited time` `16`** | **免费段 `limited time` 无结束日；原始 HTML `-free` `12` 次（`jev-1.13-free` 出现 `2` 次，`107` 期纠错第 `4` 条）** |
| **国内免费额度、要一页看全** | `AIHOT` Token 羊毛 | **`57` 项（`+2`）/ `¥811`（`0`）/ 页 `194,569`（`+4,041`）；`12/23` 核实 `43` 张、`10` 张未动；新进 `2` 张（电信 `1` 亿 Token / 模思 `MOSS-MOVA-1.1`）** | **折算自报、不配平；新卡无 `validThrough`、不排日；卡册 `57` 张** |
| **视频/图像分发层促销** | `Runway` / `Runware` | **`Kling` 过期第 `22` 天仍挂（`Runway` `1,351,709`、`−458`、可见文本 diff 为空）；`Runware` `881,811`（`−340`）、`endsAt` `7` 条、`Showing 1 to 50 of 459 → 460 priced models`** | **分发层页；过期横幅留在数组是常态；`GPT-Image-2.6` 词频 `2 → 0`** |
| **阿里 HappyWan 免费段** | `fal.ai/happy-wan` | **`2` 段第 `16` 次复核仍在；`250` 段领取日 `12/21` 已过第 `2` 天（文案未撤）；页 `531,348`（`−523`、可见文本 diff 仅 `Get in touch → Contact Support`）** | **`5` 折不是免费；仅 `480p`；额度不结转** |
| **查一次性限时表 / 已过期清单** | 本期 `4.1`（`75` 行） | **`Qoder` 到期第 `10` 天（`.com` `300,381` / `.cn` `290,660`）；`12/31` 距今 `8` 天；`Skydive` `1/3` 距今 `11` 天；新增 `Seedance 2.6 flash` `8` 折（个人 `1/14` 距今 `22` 天、企业 `1/31`）** | **带小时短语保留上期小时位、只进天数；`Devin pricing 404` 第 `13` 期；`fal` 领取日 `12/21` 已过仍在 `4.1`；双档期见避坑 `466`** |

---

"""

CH8 = """## 八、本期信源体系更新

**① 本期主抓（窗口 `12/22 16:05 → 12/23 12:40`）：** `openrouter.ai/api/v1/models` 全量 `488` ＋ 四切片（`?max_price=0` 同抓次取两次，`md5` 同值）＋ `q=particle` / `q=muse-ember` 等单查；`hf-mirror.com` 的 `27` 单位详情 ＋ `Muse-Glimmer-1.5-30B`、`INTELLECT-4`、`Nex-IC`、`Cascade 3`、`NemoChonk` 两仓、`embeddinggemma-biomed` 三仓、`DeepSeek-1214`、`hydra-1-flash` 单列仓 ＋ `?search=Qwen4-35B-A3B-GGUF&limit=200` ＋ `?author=` 列表（`meta-models` / `PrimeIntellect` / `nex-agi` / `baidu` / `nvidia`）＋ 补抓 `nvidia/…Dory2.0-4B` 三仓详情；`aihot.news/free-tokens`（`194,569`）＋ 首页（`225,249`）；`freellm.net`（`153,205`）；`runway.com/pricing`（`1,351,709`）；`runware.ai/pricing`（`881,811`）；`fal.ai/happy-wan`（`531,348`）；`opencode.ai/docs/zen`（`136,109`）；`docs.qoder.com/zh/events/minimax-m4-discount` / `docs.qoder.cn/events/minimax-m4-discount`（`300,381` / `290,660`）；`antigravity.google/pricing`（`344,795`）＋ `antigravity.google/`（恢复 `200`，`244,683`）；`openai.com/index/introducing-gpt-6-3-astra/`（`583,599`）＋ `openai.com/pricing`（`864,325`）；`docs.devin.ai/desktop/models`（`744,660`）；`autoclaw.zhipuai.cn/blog/news`（`72,494`）；`www.minimaxi.com/pricing`（`289,188`）；`deepseek.com` 价目与新闻页（`29,608` / `113,924`）；`OpenAI` `Skydive` 产品页（`430,237`）＋ 帮助中心 `Using Skydive on Mac and Windows`（`114,749`）＋ `Skydive holiday promo`（`75,582`）；`anthropic.com/pricing`（`1,490,893`）＋ `anthropic.com/news/claude-opus-5-6`（`552,265`）＋ 新闻列表（`349,956`）；`moonshot.html`（`367,828`）＋ `kimi.com` 博客列表（`299,331`）＋ 首页（`79,477`）；`volcengine` 方舟模型列表（`1,995,724`，两页同字节）；`qwen` / `anthropic` / `cursor` / `copilot` / `glm` / `doubao` / `sf` 等一手页。

**② 端点清单：** 本期 **`233` 个端点**（`107` 期 `231`，**`+2`**：`anthropic_opus56.html`、`or_free108.json`）：`or` `18` / `hf` `77` / 站点 `138`。

**③ 本期 `000` / 缺口（`18` 个 `0` 字节文件，全在站点侧；`HF` `0` 个）：** 站点 `18` ＝ `aa_home`、`cognition_blog`、`gblog_ai`、`grok_pricing`、`hn_front`、`lmarena`、`meta_ai_blog`、`meta_blog`、`mistral_news`（`×2`）、`openai_chatgpt_pricing`（`301`）、`papers_hf`、`perplexity_blog`、`runway_news`（`×2`）、`windsurf_pricing`（`×2`）、`xai_news`。其中 `000` 状态 `17` 个文件（日志 `19` 次：`mistral_news` 与 `xai_news` 各重复 `1` 次）、`301` `1` 个（`openai_chatgpt_pricing`）。**本期恢复 `200` 三个**：`ag_home`（`244,683`）、`deepmind_blog`（`192,471`）、`runway_news3`（`833,852`）；`devin_pricing` 由 `000` 变 **`404`**（响应体 `504,329`）；**本期无新归零**。**长期缺口**：`lmarena`（第 `39` 期）、`grok.com/pricing`（第 `27` 期）、`aa`（第 `6` 期缺口复核）。

**④ `404` / `403` / `412` / `301`：** `404` ＝ `autoclaw_m11w5`–`m11w9`、`devin_changelog`（`581,962` 字节）、`devin_pricing`（`504,329`）、`gh_touchanything`（`132` 字节）、`ithome_ai`、`leiphone`、`qoder_events`；`403` ＝ `geekpark`、`ms_ai_blog`、`producthunt_ai`；`412` ＝ `caict`（`2,513`）；`301` ＝ `openai_chatgpt_pricing`。

**⑤ 新信源抽样（用户 `T0–T4` 清单）：** 本期未扩大抽样，沿用 `098` 的 `27` 个抽样结论（`11` 个 `200`、`16` 个 `000`/`403`/`404`）；`aihot.news` 主站可读；本期新读的官方页：`volcengine.com` 方舟模型列表（`Seedance 2.6 flash` 优惠原文，`1,995,724`）、`moonshot.html` 文档侧栏（`Kimi K3.2 Flash` quickstart 卡）；补抓 `hf-mirror.com/api/models/nvidia/…Dory2.0-4B` 三仓详情。

---

"""

CH9 = """## 九、来源与核查说明

**本期一手来源（按引用顺序）**：`openrouter.ai/api/v1/models`（全量 `488` 与 `max_price=0` / `:free` / `:batch` / `:tee` 四个子集，`id` 已落盘，`max_price=0` 同抓次取两次 `md5` 同值）；`hf-mirror.com/api/models/` 的 `27` 个跟踪单位与 `meta-models/Muse-Glimmer-1.5-30B`、`PrimeIntellect/INTELLECT-4`、`nex-agi/Nex-IC`、`nvidia/Nemotron-Labs-Cascade-3-30B-A3B`、`mistralai/NemoChonk-Nano-95B-A7B-Preview`、`…-Flash-422B-A24B-Preview`、`google/embeddinggemma-biomed`、`litert-community/embeddinggemma-biomed-740m-litert-lm`、`ggml-org/embeddinggemma-biomed-GGUF`、`deepseek-ai/DeepSeek-V4.1-Flash-1214`、`perplexity-ai/hydra-1-flash`、`PHANES-AI/TouchAnything-v2`、`PHANES-AI/TouchWAM-Pretrain`、`nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16` / `-NVFP4` / `-GGUF`，以及 `?author=` 列表与 `?search=Qwen4-35B-A3B-GGUF&limit=200`；`aihot.news/free-tokens`（`194,569`）；`freellm.net`（`153,205`）；`runway.com/pricing`（`1,351,709`）；`runware.ai/pricing`（`881,811`）；`fal.ai/happy-wan`（`531,348`）；`opencode.ai/docs/zen`（`136,109`）；`docs.qoder.com/zh/events/minimax-m4-discount` / `docs.qoder.cn/events/minimax-m4-discount`（`300,381` / `290,660`）；`antigravity.google/pricing`（`344,795`）＋ `antigravity.google/`（`244,683`）；`openai.com/index/introducing-gpt-6-3-astra/`（`583,599`）＋ `openai.com/pricing`（`864,325`）；`docs.devin.ai/desktop/models`（`744,660`）；`autoclaw.zhipuai.cn/blog/news`（`72,494`）；`www.minimaxi.com/pricing`（`289,188`）；`deepseek.com` 价目页与新闻页（`29,608` / `113,924`）；`OpenAI` `Skydive` 产品页（`430,237`）＋ 帮助中心 `Using Skydive on Mac and Windows`（`114,749`）＋ `Skydive holiday promo`（`75,582`）；`anthropic.com/pricing`（`1,490,893`）＋ `anthropic.com/news/claude-opus-5-6`（`552,265`）＋ `anthropic.com/news`（`349,956`）；`volcengine.com` 方舟模型列表（`1,995,724`）；`moonshot.html`（`367,828`）＋ `kimi.com` 博客列表（`299,331`）＋ 首页（`79,477`）。

**二手/聚合来源（已标注）**：`AIHOT`（羊毛页、首页，只作线索与转引）；`freellm.net`（第三方名录）；`IT之家` / `量子位` / `TechCrunch` / `The Verge` 等媒体索引（只作线索）；外部检索到的第三方讨论**未落盘、未直抓，本期不据此改写一手数字**。

**核查纪律**：① 每个数字都来自当次抓取的原文，**不做跨期相加、不做跨名单相减**；② `HF` 读数来自镜像（`huggingface.co` 本机 `000`，本期 `77` 端点全 `200`）；③ `downloads` 为近 `30` 天口径、**可负增长、可整批刷新、首日 `0` 不代表没人要**；④ 聚合器**只作方向证据，不作官方口径**；⑤ **页字节一律 `wc -c`、同抓次配对**；⑥ **「公告日」「仓的 `createdAt`」「上架日」三件事分开写**；⑦ **没取到的页写「未复核」，不写「没变化」**；⑧ **半截响应整次作废**；⑨ **`pricing` 字典变动先拆「数字变动 / 仅删字段」；非价格字段再单列；`~` 别名与主行分列计数**（避坑 `459`）；⑩ **平台价与官方价分列**；⑪ **开源权重与免费 API 分四层核**；⑫ **同字节看 `md5`，同 `md5` 才写逐字节未变**；⑬ **`?author=` 列表与详情冲突以详情为准，并把接口名写出来**（`107` 期纠错第 `3` 条）；⑭ **免费池每期做集合 `in` / `out`**（避坑 `463`）；⑮ **`:batch` / `:tee` / `:free` / `~` 先归一化到主线再数模型**（避坑 `464`）。

**已知限制**：① `Seedance 2.6 flash` 优惠只读方舟模型列表页原文（`1,995,724`），未在账单页或计费文档复核 `8` 折基准价；② `Kimi K3.2 Flash` 只读到文档侧栏的 quickstart 卡，未读文档正文，也未实测 API（`OpenRouter` `488` 条与 `HF` 均 `0` 命中）；③ `nvidia/…Dory2.0-4B` 三仓详情为窗口外补抓（`likes` 比当轮列表多 `1`），未读模型卡正文、未取 `?search=` 列表；④ `Anthropic` 假期用量翻倍只读发布页原文与定价页，未复核 `1/3 4 p.m. PT` 之后的条款；⑤ `AIHOT` 首页窗口内三条（`ZONOS3-Small` / `METR` 报告 / `Mistral Discovery`）只作线索，未取一手页；⑥ `Qwen4` `GGUF` 合计为 `limit=200` 打满的下界，集合进 `20` / 出 `20`；⑦ `Muse Glimmer` 同族 `8` 仓合计取 `?author=meta-models` 一份清单逐仓相加（`1,413,279`）、`likes` 三口径不同（详情 `1,528` / `?search` `1,482` / `?author` `1,477`）；⑧ `Cascade 3` `likes` 详情 `860` vs 列表 `858`；⑨ `Devin` 的 `pricing` 本期由 `000` 变 `404`，响应体 `504,329`，仍不可作条款依据；⑩ 带小时的倒计时**保留上期小时位、只进天数**，不足一天的部分未逐行重算；⑪ `Skydive` 帮助页与促销页 `Updated` 相对时间为渲染值、未作条款证据；⑫ `huggingface.co` 本机仍 `000`、`HF` 全部走 `hf-mirror.com`。

---

"""

FOOT = """### ④ 本期第四章脚注

**① 三态分布（按 `CSV` 逐行实算；`CSV` 本期已重跑，`@@TOTAL@@` 条与表体一致）**：

- **【A】已过期但状态仍非收口态：`@@A@@` 条（`107` 期 `45`，`@@D_A@@`）** —— 桶内最老的仍是 `腾讯老混元` 停服（`09-30`，**已过 `84` 天**，`Q04` 连续第 `78` 期未决）；`豆包工作 30 天订阅`（`10-17`，已过 `67` 天）、`腾讯智能体平台元器`（`10-29`，已过 `55` 天）；`fal HappyWan` 领取日 `12/21` 已过、行仍 `🟢` 生效中（页未撤、文案未改）；最年轻的仍是 `杭州全城 Coding`（`12-09`，已过 `14` 天）。**本期 A 桶无进出。**
- **【B】14 天内到期：`@@B@@` 条（`107` 期 `9`，`@@D_B@@`）** —— 六条 `12/31`（`Gemini 3.8 Flash`、`Moonshot K2`、`腾讯云 TokenHub`、`微信小程序`、`Hy4 flash` 工作台限免、`七牛云 Conatus`）＋ `Runway` 企业版（`1/1`，距今 `9` 天）＋ `OpenAI Skydive` 假期促销（`1/3`，距今 `11` 天）＋ `Anthropic` 假期用量翻倍（`1/4 08:00` 北京，距今 `12` 天）。**`12/31` 距今 `8` 天。**
- **【C】已结束：`@@C@@` 条（`107` 期 `9`，`@@D_C@@`）** —— `Qoder MiniMax M4`、`电信星辰 MaaS`、`Cognition Devin` 试用档、`MiniMax H3-Image` 旧版仍在；**本期 C 桶无进出**。
- **【D】无截止日：`@@D@@` 条（`107` 期 `230`，`@@D_D@@`）** —— `4.2` 补入 `1` 行（`77 → 78`：`NVIDIA` `Nemotron-Labs-Dory2.0-4B`）；无旧名归并。
- **【E】窗口外（>14 天）：`@@E@@` 条（`107` 期 `0`，`@@D_E@@`）** —— **本期首进 `1` 条：`火山引擎` `Seedance 2.6 flash` 限时 `8` 折（个人档 `1/14`，距今 `22` 天）**。
  **对账：`A@@A@@ + B@@B@@ + C@@C@@ + D@@D@@ + E@@E@@ = @@TOTAL@@`。** ✅ **`CSV` 按 `108` 表体重建，`@@TOTAL@@` 条与表体一致**；**`@@TOTAL@@ = 4.1 的 75 + 4.2 的 78 + 总账并入的 142`**；**`293 → @@TOTAL@@`（`4.1` 补入 `1`、`4.2` 补入 `1`，无删行）**。

**② 色标与状态双口径（按 `CSV` 实算，共 `@@TOTAL@@`）**：

- **色标（状态列行首）**：🟢`@@GREEN@@`（`107` 期 `218`，`@@GDIFF_P1@@`）/ 🟡`@@YELLOW@@` / ⚠`@@WARN@@` / 🟠`@@ORANGE@@` / ⚪`@@WHITE@@` / 🔴`@@RED@@` / 空`@@EMPTY@@` ＝ **`@@TOTAL@@`**
- **`classify()`（状态列语义）**：`live @@LIVE@@`（`107` 期 `217`，`@@LDIF_P1@@`）/ `pending @@PENDING@@` / `unclear @@UNCLEAR@@` / `switch @@SWITCH@@` / `over @@OVER@@` / `crit @@CRIT@@` ＝ **`@@TOTAL@@`**

**本期净变化：`live +2`、`🟢 +2`（`4.1` 补入 `1` 行、`4.2` 补入 `1` 行，均为新增 `🟢` 生效中）；其余状态与色标全部不动。`0` 归档 / `0` 改期 / `2` 补入 / `0` 移出。**

**⚠️ `🟢` 与 `live` 差 `@@GDIFF@@`，第 `21` 期仍在 —— 结构性差额，不是错误。** 差额出在 `OpenCode DeepSeek V4.1 Flash` 那一行（状态列同时含「口径」与「存疑」，`classify()` 先命中 `unclear`，色标却是 `🟢`）。**处置：差额每期实跑、不当常数、不追改历史。**

**③ 逐行 diff（按行名对齐）**：

- **`4.1` 共 `75` 行（`74 → 75`，补入 `1` 行）**：**实质改写 `@@S41_SUB@@` 行**；**仅换数字 `@@S41_NUM@@` 行**（天数 `±1`、期数推进等）；**一字未动 `@@S41_SAME@@` 行**；**补入 `1` 行**（`火山引擎` `Seedance 2.6 flash` 限时 `8` 折，表末）。**口径：带小时的短语保留上期小时位，只进天数**（第九章已知限制第 `10` 条）。
- **`4.2` 共 `78` 行（`77 → 78`，补入 `1` 行）**：**实质改写 `@@S42_SUB@@` 行**、**补入 `1` 行**（`NVIDIA` `Nemotron-Labs-Dory2.0-4B`，表末）；**仅换数字 `@@S42_NUM@@` 行**；**一字未动 `@@S42_SAME@@` 行**。
- **`0` 归档 / `0` 改期 / `2` 补入 / `0` 移出**：**`4.1` `74 → 75`、`4.2` `77 → 78` → 总账 `219 → 220`、`CSV` `293 → 295`**。`OpenRouter` 免费档行读数 `488/17/14/18`（`107` 期 `488/17/14/18`）。

**④ `109` 期强制动作（`12` 条）**

1. **`OpenRouter` `488` 第 `3` 期**：全量是否仍 `488`、进 / 出各几条；五格（`17`/`14`/`18`/`94`/`21`）是否只有 `:batch` 动；**免费池「一进一出」后 `particle-ai/particle-1:free` 是否留、`scaledown/toolcall-fast:free` 是否回、`scaledown/toolcall:free` 是否也在**；新进 `4` 条是否调价 / 下架。
2. **同抓次 `13` 行变动第 `2` 期**：`gpt-5.6-sol` `$5.5`/`$33` 与 `overrides` `$11`/`$49.5`；`qwen3.5-35b-a3b` `$0.15`/`$1.00`、缓存 `$0.05`；`glm-5.3-flash` `$0.075`/`$0.25`；`0813` 三项 `−50.0%` 是否再动；`1214` 缓存 `$0.012` 是否站稳；`1214:batch` `$0.039`/`$0.149`；`gemma-4-26b-a4b-it` `$0.06375`/`$0.19125`；`ergo-1.0:batch` 是否续涨；`qwen3-next-80b-a3b-instruct` 缓存字段是否补回；`muse-ember` 新增 `input_cache_write`/`web_search` 是否保留；`expiration_date` `28` 条与 `is_moderated` `146` 是否再变。
3. **新开源四件第 `6` 天**：`Muse-Glimmer-1.5-30B` `36,579`/`1,528`、同族 `8` 仓 `1,413,279`、`GGUF` `1,193,847`；`INTELLECT-4` `1,636`/`210` 与 `BF16` `269`/`5`；`Nex-IC` `314`/`11` 与 `Flash` `140`/`10`；`Cascade 3` `11,344`/`860`；`NVIDIA` 是否进 `OpenRouter`。
4. **`Dory2.0-4B` 第 `2` 期**：三仓 `downloads` `2`/`2`/`0` 与 `likes` `34`/`11`/`21` 是否动；是否出模型卡 / 出 `?search` 结果；`license: other` 原文；`OpenRouter` 是否出现 `id`。
5. **`HF` 回补第 `12` 期**：`27` 单位 `+109,891` 后是否续涨、`0` 平仓是否延续；`Hy4` 五仓方向（`54,216`）；`Inkling-2-Mini` `−3,520` 是否续跌；`likes` `11` 涨 `16` 平 `0` 跌是否仍无跌仓。
6. **`Qwen4` 的 `GGUF`**：`126,577,729` 是否续涨；`unsloth` `41,164,875` 是否续涨、倍数 `86.5×`；`200` 条集合是否仍 `20` 进 `20` 出；主仓 `475,674` 与 `-FP8` `468,589`、主仓 `likes` 两口径差 `100`。
7. **`AIHOT` `57` / `¥811` 第 `2` 期**：两项新卡（`中国电信星辰 1 亿 Token`、`模思 MOSS-MOVA-1.1`）是否留页、是否补出 `validThrough`；核实日是否再整批转 `12/24`；`12/31` 六张到期卡是否开始撤；`¥811` 是否变。
8. **`freellm.net` `525/304/31/446`**：三格同涨后是否续涨；页 `153,205` 是否续变；`Providers 31` 是否破。
9. **`Runway` / `Runware` / `fal`**：`Kling` 过期第 `23` 天是否摘、`Kling 4.0` `5` 处是否清、`promoBanners` 是否仍 `1` 处；`Runway` `1,351,709` 是否再变；`Runware` `460` 是否再涨、`GPT-Image-2.6` 归零是否持续、`pruna` `17` 是否回升；`fal` `12/21` 已过第 `3` 天、`250` 段文案是否撤、`2` 段第 `17` 次复核是否仍在、`Muse Video 2` `8` 处是否续挂。
10. **`Qoder` / `OpenCode`**：`Qoder` 到期第 `11` 天 `.com` `300,381` / `.cn` `290,660` 是否再变、`md5` 是否仍变、是否摘页；`OpenCode` `136,109` 是否仍逐字节未变、`11` 个 `-free` id 是否仍不变。
11. **`Antigravity` / `ag_home` / `Astra` / `Devin`**：`/pricing` 第 `10` 期 `200`、`344,795` 是否再变、免费档是否仍 `2` 个、配额是否出现数字（第 `31` 期）；`ag_home` 是否续 `200`；`Astra` 第 `13` 天 `Free` 是否出现；`Devin` `744,660` 与 `pricing 404` 第 `14` 期。
12. **`Anthropic` / `Kimi` / `Skydive` / `火山引擎` + 长期缺口**：`Anthropic` 假期用量翻倍第 `3` 天（`1/3 4 p.m. PT` 止）条款是否改；`Kimi K3.2 Flash` API 与权重是否上线（文档卡已上线）；`Skydive` 第 `5` 天帮助页相对时间与条款；`Seedance 2.6 flash` `8` 折第 `2` 天（个人 `1/14`、企业 `1/31`，UTC+8）；长期缺口 `lmarena`（第 `40` 期）/ `grok`（第 `28` 期）/ `aa`（第 `7` 期）/ `0` 字节文件 `18` 个重数。

---

"""
