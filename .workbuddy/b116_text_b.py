# -*- coding: utf-8 -*-
"""116 期正文后部：CH5 / CH6 / CH7 / CH8 / CH9 / FOOT。"""

CH5 = """## 五、本期纠错清单（对 115 期）

1. **`115` 期 `AIHOT` 首页增量差值算错：写「`272,254 → 309,746`（`+49,492`）」，实为 `+37,492`。** 按 `309,746 − 272,254 = 37,492` 复算；`115` 期 `tmp_115_s/aihot_home.html` 与 `114` 期快照字节分别为 `309,746` / `272,254`，差值与两期文件实取一致，`+49,492` 系手算/抄录错误（`115` 期 `CH2` 第 `1` 节）。**处置：`116` 期按 `309,746 → 323,441` 实算记 `+13,695`；出刊前所有「`A → B`（`±N`）」逐条用脚本复算（`B − A`），不手填差值。**
2. **`115` 期把 `deepmind_blog` 的旧值写成 `0`：`CH1` 第 `5` 节、`HEADER`、`CH8` ③ 与 `CH5` 第 `4` 条均写「`deepmind_blog` `0 → 190,067`」并列入「本期恢复 `200` 两个」，但 `114` 期该文件实际为 `29,496` 字节 gzip 载荷（非 `0` 字节、已 `200`）。** 回查 `tmp_114_s/deepmind_blog.html`：`29,496` 字节、文件头 `1f8b 0800`；`115` 期 `CH5` 第 `4` 条自己也写「由 `114` 期 `29,496` 字节 gzip 载荷转为普通 HTML」，与 `0 → 190,067` 自相矛盾。**正确写法是 `29,496 → 190,067`（gzip → 普通 HTML）；零字节恢复只有 `gblog_ai` 一个。处置：`116` 期更正为「`deepmind_blog` `190,067 → 29,496`（又回 gzip、`md5 042f57c8`、解压文本 `6,903` 字符同），非归零、非缩水」；`0` 字节清单以 `os.path.getsize == 0` 实取，不按「读不到正文」估。**
3. **（补记，同源纪律）`115` 期 `CH5` 第 `4` 条与 `CH8` ③ 把 `deepmind_blog` 计入「恢复 `200` 两个」、把 `0` 字节文件数写成 `14 → 19` 时未受影响（`14 → 19` 实算正确），但 `gblog_ai` / `deepmind_blog` 的恢复口径混写为同一类。** `116` 期起恢复 / 归零分三栏：** `200` 从无到有（`gblog_ai`）、`200` 换载荷类型（`deepmind_blog`，gzip ↔ HTML）、`0` 字节（无变化）**；不把「gzip → HTML」写「恢复 `200`」（接避坑 `488` / `494`）。

---

"""

CH6 = """## 六、避坑提示（本期补入 4 条：495–498）

- **`495` 同域同 URL 两份页，一份退化为 JS 骨架壳 ≠ 活动撤下 —— 先看「可见文本是不是只剩骨架」。** 本期 `volcengine.html` `1,973,723 → 1,088,948`（`−884,775`、`md5 7e8ce59a`），可见文本只剩 `1,546` 字符（含 `You need to enable JavaScript to run this app.`），`8折` / `2027 年 1 月 14 日` / `0.24` 在可见文本里全为 `0`；**但原始 HTML / 脚本仍含 `8折` `12`、`2027 年 1 月 14 日` `2`、`0.24` `8`、`Kimi-K3.2-Flash` `2`、`Seedance 2.6` `2`、页面时间戳 `2026.12.29 17:43:07`**；同 URL 的 `volcengine_free.html` 仍 `1,973,723` 字节、可见文本 `20,926` 零 diff。**判据：① 可见文本骤降先搜 `enable JavaScript` / `app-skeleton`；② 活动关键词要分别数「可见文本」与「原始脚本」两遍；③ 同域另一份做对照；④ 结论写「页面退化为骨架、未见条款撤下」，不写「活动结束」**（接避坑 `485`）。
- **`496` 页面文案改写不是条款变更：`fal` 连续两期被重写，条款词逐项未动。** 本期 `fal_happywan.html` `326,468 → 324,113`（`−2,355`、`md5 fae42640`）：`Alibaba's newest video model, also known as Wan 4.0:` → `Generate videos up to 45 seconds long, with sound, consistent characters…`，`HappyWan` `155 → 143`、`45 seconds` `27 → 22`、`Wan 4.0` `27 → 25`、可见文本 `28,560 → 27,364`；但 `Launch offer` `2` / `Dec 31, 11:59pm PT` `2` / `Jan 31` `2` / `Try HappyWan` `3` / `50% off` `4` / `Free generations on fal plans` `2` 全同。**判据：① 字节降幅 <2% 且无「旧段归 0」先按文案重写查；② 把「条款词」列成固定清单逐项计数；③ 只有条款词变才动 `4.1` 行，文案变只在 `4.1` 行内记「文案改写、条款未变」**（接避坑 `491`）。
- **`497` `-free` 新条目要连描述、免责声明一起吃透：免费 ≠ 无条件可用。** 本期 `opencode_zen.html` `136,479 → 137,198`（`+719`、`md5 1547609c`）新增 `crux-alpha-free`（`Crux-Alpha Free`）：描述写 `stealth model that's free on OpenCode for a limited time`、免责声明写 `Trial use only — do not submit personal or confidential data… Hosted outside the US and EU; not available in the US`，同批 `EU.` → `EU, except as noted below.`；原始计数 `-free` `11 → 12`、`limited time` `15 → 16`、`stealth model` `3 → 4`、`Trial use only` `2 → 3`、`Hosted outside the US` `0 → 1`、唯一 `-free` id `10 → 11`。**判据：① 新增免费模型先读条目全段（不只是 `id` 与价）；② 限时 / 禁敏感数据 / 地区限制三件套逐项摘录；③ 计数写「唯一 `-free` id」与「原始 `-free` 出现次数」两个口径；④ 免费池增量里要带「不可用于敏感数据 / 美国不可用」边界**（接避坑 `490` / `493`）。
- **`498` gzip 载荷来回切换是「载荷类型」不是「页面恢复 / 缩水」：文件头魔数先判。** 本期 `deepmind_blog.html` `190,067 → 29,496`（`−160,571`、`md5 042f57c8`），文件头 `1f8b 0800`（gzip），解压后可见文本 `6,903` 字符与 `115` 期 `190,067` 普通 HTML 版**逐字相同**；上期（`115`）它刚从 `114` 的 `29,496` gzip 变成 `190,067` HTML，本期又切回。**判据：① 字节骤降先读前 `4` 字节（`1f 8b 08` = gzip）再下结论；② gzip 先 `gzip.decompress` 再抽可见文本，不得按原始字节判「缩水 / 改版」；③ 同文件两态写「gzip ↔ HTML 载荷切换」，不写「恢复」或「归零」；④ `0` 字节、gzip、普通 HTML 三态分开计数，零字节数用 `getsize == 0` 实取**（接避坑 `488` / `494`）。

---

"""

CH7 = """## 七、按任务选型速查（延续 115 期 · 本期改 `22` 行）

| 你想要 | 选这个 | 本期变化 | 边界 |
| --- | --- | --- | --- |
| **零成本调 API、要免费池** | `OpenRouter` `:free` 池 | **全量 `491 → 488`（出 `3` 全为 `12/31` 到期摘除）；五格 `17/14/18/92/27`（`:batch 93 → 92`）；`:free 14` 与零价 `18` 逐条不变（`zero diff` / `free diff` 均空）** | **`max_price=0 17` 含 `lyria` 三条；`prompt=0 18` 还含 `openrouter/free`；`:tee` 与主行不相加；`expiration_date 22 → 19`、`is_open_weight 200 → 199`** |
| **想用混元新 Flash、要免费额度** | `腾讯混元 Hy4.1 flash` · `WorkBuddy` | **限时免费至 `2027-01-31`（媒体转述；按 `12/31` 逐期口径距今 `31` 天）；第 `9` 天；两仓 `10,681` / `756` 与 `5,381` / `67`（合计 `16,062` / `823`）** | **产品内限免、不是 API 免费；未取到 `WorkBuddy` 官方页；`IT之家` `12/24` 两稿为唯一口径** |
| **想调 `Hy4.1 flash` API** | `openrouter.ai` 的 `tencent/hy4.1-flash` | **本期不在变动表：主行 `$0.035` / `$0.1405` / `$0.0015` 未动；`:tee` 三项仍停在 `$0.60` / `$2.40` / `$0.06`** | **`:tee` 是可信执行环境变体、不与主行相加；`hy4.1` 主行未涨、同族 `hy4-flash` 本期也未涨** |
| **便宜调 DeepSeek 新 Flash** | `openrouter.ai` 的 `1214` / `1214:batch` | **本期不在变动表：`1214` 维持 `$0.15` / `$0.60` / `$0.003` + `6` 段 `overrides`；`1214:batch` 维持 `$0.05` / `$0.15` / `$0`、上限 `384,000`** | **周末与工作日 UTC `00–01` / `04–06` / `10–24` 走基础价，工作日 UTC `01–04` / `06–10` 为 `2` 倍（`$0.30` / `$1.20` / `$0.006`）** |
| **要便宜的开源 Flash API 替代** | `tencent/hy4-flash`（OpenRouter） | **本期不在变动表：维持 `$0.05` / `$0.2` / `$0.003`、`context 1,048,576`、`max_completion 943,718`** | **上期三项齐涨后本期站稳；缓存 `$0.003` 仍为 115 期翻倍后的价** |
| **要国产开源 Flash、价格刚回落** | `qwen/qwen4-35b-a3b`（OpenRouter） | **三项回退：输入 `$0.06 → $0.02`（`−66.7%`）/ 输出 `$0.36 → $0.15`（`−58.3%`）/ 缓存 `$0.000003` 删除；`context 1,048,576 → 500,000`** | **上期 `+200.0%` / `+140.0%` 整组撤回；上下文上限同时腰斩，长文用前先量** |
| **30B 开源多模态、单卡本地跑** | `meta-models/Muse-Glimmer-1.5-30B` | **`106,653`（`+7,390`）/ `2,590` 赞（`+146`，详情）；`?author=meta-models` 列表 `2,557`（滞后 `33`）；`GGUF` `2,471,668` / `644`、`NVFP4` `46,108` / `598`** | **`Apache-2.0`；`OpenRouter` 本期未动** |
| **新开源、要 `:free` 同日可调** | `prime-intellect/intellect-4` / `:free` | **`5,913`（`+423`）/ `409` 赞（`+4`）；`INTELLECT-4-BF16` `1,072`（`+69`）/ `11`（`0`）；`:free` `$0`/`$0` 不变** | **`MIT`；`:free` 仍在 `:free 14` 池；`lastModified 12/24 13:24Z` 未变** |
| **半导体 IC 设计 agent** | `nex-agi/Nex-IC` | **`836`（`+63`）/ `12` 赞（`0`）；`$0.60`/`$2.40` 不变；同族 `Nex-IC-Flash` `304`（`+7`）/ `9`（`0`）** | **`MIT`；约 `749B`；`Nex-IC-Flash` 为 `license: other`** |
| **NVIDIA 新 MoE 开源** | `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` | **`27,255`（`+1,689`）/ `1,449` 赞（`+97`，详情；`?author=nvidia` 列表 `1,430` 滞后 `19`）；`OpenRouter` `488` 条仍无 id** | **`openmdw-1.1` 须读原文；`created 12/18 05:31Z`、`40` 文件** |
| **NVIDIA 4B 级小模型** | `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B` | **第 `10` 期四仓全涨：`GGUF 206,344`/`722`、`NVFP4 5,023`/`199`、`BF16 12,247`/`470`、`NVFP4-GGUF 2,069`/`11`；三仓合计 `223,614`/`1,391`（`+34,952`/`+148`）、四仓 `225,683`/`1,402`（`+36,463`/`+153`）** | **`license: other`；`?author=nvidia` 列表点赞滞后 `3`/`17`/`2`/`1`；`lastModified` 四仓均进窗口** |
| **要便宜的开源 `:free` 国产档** | `z-ai/glm-5.3:free` | **仍在 `:free 14` 池内，`$0`/`$0`；主线 `z-ai/glm-5.4` `$1.4`/`$4.4`、`1M` 本期未动** | **`glm-5.4` 三仓 `59,532`/`1,705`（第 `8` 天）；`glm-5.2` / `glm-5.3` 本期均不在 `pricing` 变动表** |
| **监控平台侧价格 / 字段变动** | `OpenRouter` 全量 `pricing` | **`12` 行变动（`10` 数字 + `2` 仅字段）、`8` 处非价格字段；`qwen4-35b-a3b` 整组撤回、`beam` 三项 `+108.0%`~`+166.7%`、`deepseek-v4-pro` 三项 `+25.0%`~`+52.9%`；`is_moderated 142 → 143`** | **`expiration_date 22 → 19`、`is_open_weight 200 → 199`、`alias 29`；非价格：`qwen4-35b-a3b` `context 1,048,576 → 500,000`、`glm` 无动** |
| **一键跑 `Qwen4`（`4-bit`）** | `unsloth/Qwen4-35B-A3B-GGUF` | **`50,615,288`（`+1,680,278`）/ `5,394` 赞（`+115`）；`GGUF` 合计 `165,053,296`（`+9,661,142`、进 `49` / 出 `49` / 留 `151`）；`81.61×`** | **`limit=200` 是下界；留榜 `common_delta 5,008,463`；官方主仓 `620,206`** |
| **搬官方权重、要可审计** | `Qwen/Qwen4-35B-A3B` | **`620,206`（`+19,555`）/ `12,601` 赞（`+228`）；`-FP8` `564,596`（`+12,018`）/ `1,192`（`+7`）** | **`downloads` 近 `30` 天口径；`?author=Qwen` 列表 `12,571` 较详情滞后 `30`，以详情为准** |
| **医疗影像/文本离线检索** | `google/embeddinggemma-biomed` | **第 `15` 天 `2,903`（`+99`）/ `504` 赞（`+2`）；`GGUF` 仓 `4,542`（`+113`）/ `4`（`0`）；`litert-lm` `74`/`4` 未动** | **`HAI-DEF Terms`（`license: other`）；分数官方自报** |
| **最强国产旗舰、但只能调 API** | **MiniMax `M4` / `H3-Image`** | **`MiniMax-M4` 官方仓仍无；`www.minimaxi.com/pricing` `289,188` 同字节 `md5` 变 `76f53216`、第二版第 `44` 天无日期；`MiniMax-H3-Image` 列表 `1,154,488`（`+15,938`、点赞 `1,723`）** | **第三方仓是社区蒸馏；`?author=MiniMaxAI` 仍 `24` 仓** |
| **要一个 `$0` 的浏览器 agent 额度** | `Google Antigravity` 个人免费档 | **`/pricing` `310,376` 同字节、可见文本零 diff（`md5 3f18db24`）；`$0/month`、`Models included` `6` 处、`Gemini Helium` / `Hydrogen` 各 `7`；`ag_home` `245,956` 零 diff** | **Pro `$19.99`、Ultra `From $99.99`；周配额仍无数字（第 `39` 期）；`Antigravity Mobile` `6` 处** |
| **要一个「替你在电脑上点」的免费时长** | `OpenAI Skydive` 假期促销 | **`ChatGPT Plus`（EEA / 英国 / 瑞士除外）或 `Business` 标准席每周 `60` 分钟 `Default` 速度免费，到 `2027-01-02 10:00 PT`（第 `13` 天、距今 `3` 天）** | **自动灰度、无需报名；帮助页 / 促销页可见 diff 仅相对时间 `Updated`（`2 days → 14 / 13 hours`）** |
| **写代码、要平台内免费模型** | `OpenCode` `-free` 池 | **新增 `crux-alpha-free`：唯一 `-free` id `10 → 11`；页 `137,198`（`+719`）** | **`Crux-Alpha Free` 限时试用、禁敏感数据、美国不可用；`SubQ Savant 1.5 / 1.4` 仍为付费（避坑 `490`）** |
| **国内免费额度、要一页看全** | `AIHOT` Token 羊毛 | **`53` 项（`−2`）/ `¥751`（`−1`）/ 页 `196,402`（`−4,256`）/ `33` 项 API（平）；`Offer` 进 `1` 出 `3`（真实下架 `2` 张 + 改价 `1` 张）；核实日 `12/31` `44` 张** | **折算自报、不配平；`7` 张 `12/31` 当日卡在扫描时点仍有效、约 `2` 小时 `40` 分后到期；`华为云码道` 已延至 `2027-02-28`** |
| **视频/图像分发层促销** | `Runway` / `Runware` / `fal` | **`Runway` 两份 `1,510,550` 同 `md5 5241389f`、文本零 diff；`Runware` 一涨一跌（`875,374` / `869,041`）、新增 `Qwen-Image-3.5` 与 `Topaz Hyperion 3`；`fal` `324,113`（`−2,355`）仅文案改写、条款未动** | **`Kling 4.0` 促销与 `Black Friday` 均已过期；`fal` 领取仍 `by Dec 31, 11:59pm PT`（距今 `1` 天）；`Runware` 促销数组 `7` 条 `endsAt` 未变（避坑 `445`）** |
| **查一次性限时表 / 已过期清单** | 本期 `4.1`（`76` 行） | **`Qoder` 到期 `18` 天 `18` 小时 `7` 分；`12/31` 距今 `0` 天；`fal` `12/31 23:59 PT` 距今 `1` 天；`Skydive` `1/3` 距今 `3` 天；`Anthropic` `1/4` 距今 `4` 天；`Hy4.1 flash` · `WorkBuddy` 限免 `1/31` 距今 `31` 天** | **带小时短语保留上期小时位、只进天数；`Devin pricing 404` 第 `22` 期；`火山` 页退化为 JS 骨架、条款仍以原始脚本与 `volcengine_free` 为据** |

---

"""

CH8 = """## 八、本期信源体系更新

**① 本期主抓（窗口 `12/30 18:20 → 12/31 21:20`）：** `openrouter.ai/api/v1/models` 全量 `488` ＋ 切片（`?max_price=0`、`or_free.json` 三份 `28,409`、`or_free_suffix` / `free_models_json` `24,821`、`or_batch.json`、`or_tee.json`）＋ 单查（`minimax-m4` / `qwen4` / `tinsel` / `ling-` / `glm-5.3` / `muse-ember` / `particle` / `glm-5.4` / `deepseek-v4.1-flash` / `qwen3.8-27b` / `kimi-k3`）；`hf-mirror.com` 的 `27` 单位详情（`429` 串行补抓 `20` 行）＋ `Qwen4` GGUF `limit=200` ＋ `?author=` 列表（`Qwen` `40`、`openbmb`、`MiniMaxAI`、`baidu` `43`、`tencent` `25`、`nvidia` `25`、`moonshotai`、`sii-nex`、`deepseek-ai` `15` / `30`、`zai` `30`、`meta-models` `14`、`inclusionAI` `20`、`tmlab` `12`、`google`、`perplexity`、`primeintellect`、`nex-agi`、`amazon`、`mistralai`、`xingchen` `19`、`phanes` 等）＋ `?search=GLM-5.4`（`30`）；`aihot.news/free-tokens`（`196,402`）＋ 首页（`323,441`）；`freellm.net`（`150,220`）；`runway.com/pricing` 两份（均 `1,510,550`）＋ `runway.com/news` 三份（`0`）；`runware.ai/pricing` 两份（`875,374` / `869,041`）；`fal.ai/happy-wan`（`324,113`）；`opencode.ai/docs/zen`（`137,198`）；`docs.qoder.com/zh/events/minimax-m4-discount` / `docs.qoder.cn/events/minimax-m4-discount`（`302,085` / `292,881`）；`antigravity.google/pricing`（`310,376`）＋ `antigravity.google/`（`245,956`）；`openai.com/index/introducing-gpt-6-3-astra/`（`583,859`）＋ `openai.com/pricing`（`864,700`）；`docs.devin.ai/desktop/models`（`746,611`）；`windsurf.com/pricing` 两份（`0`）；`autoclaw.zhipuai.cn/blog/news`（`72,494`）；`www.minimaxi.com/pricing`（`289,188`）；`deepseek.com` 价目（`29,632`）；`OpenAI` `Skydive` 三页（`430,533` / `115,991` / `75,616`）；`anthropic.com/pricing`（`1,490,893`）＋ `anthropic.com/news/claude-opus-5-6`（`554,476`）＋ 新闻列表（`349,867`）＋ 工程页（`349,163`）；`moonshot.html`（`368,157`）＋ `kimi.com` 博客列表（`301,775`）＋ 首页（`80,035`）；`volcengine.html`（`1,088,948`，JS 骨架） / `volcengine_free.html`（`1,973,723`，完整）；`sf_models`（`546,748`）、`bailian_models`（`148,885`）、`hf_papers`（`675,666`）、`gh_trending`（`553,007`）、`gblog_ai`（`475,085`）、`deepmind_blog`（`29,496` gzip）。

**② 端点清单：** 本期 **`248` 个端点**（与 `115` 期**逐行相同**、无新增无删除）；按 URL 分组：`or` `19` / `hf` `90` / 站点 `139`；`248` 行 ＝ `246` 个唯一文件名 ＋ `mistral_news.html` / `xai_news.html` 各重复 `1` 行。**首轮 `429` `20` 行（`HF` 详情）已串行补抓，终态全部 `200`；`HF` `90` 端点全 `200`、`or` `19` 端点全 `200`。**

**③ 本期 `000` / 缺口（`19` 个 `0` 字节文件 / `21` 行，全在站点侧）：** `aa_home`、`aihot_vx`、`cognition_blog`、`grok_pricing`、`hn_front`、`lmarena`、`meta_ai_blog`、`meta_blog`、`mistral_news`（`×2`）、`mistral_news2`、`openai_chatgpt_pricing`（`301`）、`papers_hf`、`perplexity_blog`、`runway_news`、`runway_news2`、`runway_news3`、`windsurf_pricing`、`windsurf_pricing2`、`xai_news`（`×2`）＝ `000` `18` 文件 / `20` 行 ＋ `301` `1` 文件 / `1` 行（无 `200` 空体）。**本期零字节清单与 `115` 期逐个相同：无恢复、无新归零。** 载荷类型一处切换：`deepmind_blog` `190,067` HTML → `29,496` gzip（`md5 042f57c8`，解压文本 `6,903` 字符同）；`gblog_ai` `475,085` 同字节。`leiphone` 为 `404`（`1,289` 字节响应体、非 `0` 字节）；`devin_pricing` / `devin_changelog` 仍 `404`。**长期缺口**：`lmarena`（第 `47` 期）、`grok.com/pricing`（第 `35` 期）。

**④ `404` / `403` / `412` / `301`：** `404` ＝ `autoclaw_m11w5`–`m11w9`（各 `19,028` 字节）、`devin_changelog`（`581,948`）、`devin_pricing`（`504,315`）、`gh_touchanything`（`132`）、`ithome_ai`（`2,192`）、`leiphone`（`1,289`）、`qoder_events`（`117,404`）；`403` ＝ `geekpark`（`110`）、`ms_ai_blog`（`5,210`）、`producthunt_ai`（`5,283`）；`412` ＝ `caict`（`2,527`）；`301` ＝ `openai_chatgpt_pricing`（`0` 字节）。

**⑤ 新信源抽样（用户 `T0–T4` 清单）：** 本期未扩大抽样，沿用 `098` 的 `27` 个抽样结论（`11` 个 `200`、`16` 个 `000`/`403`/`404`）；`aihot.news` 主站可读；本期新读 / 复读的页面：`volcengine.html`（骨架壳）与 `volcengine_free.html`（同年份同字节的另一份）、`zai-org/GLM-5.4` 三仓详情、`nvidia` `Dory2.0-4B` 四仓详情、`inclusionAI` `Ling-3.3-flash` 与 `?author=inclusionAI` 列表、`?author=xingchen` 列表（`Xing4.1-Flash` 新仓）。

---

"""

CH9 = """## 九、来源与核查说明

**本期一手来源（按引用顺序）**：`openrouter.ai/api/v1/models`（全量 `488` 与 `max_price=0` / `:free` / `:batch` / `:tee` 子集，`id` 已落盘）；`hf-mirror.com/api/models/` 的 `27` 个跟踪单位与 `Qwen/Qwen4-35B-A3B` 与 `-FP8`、`openbmb/MiniCPM5-15B-A2.5B` 与 `-GGUF`、`moonshotai/Kimi-K3.1-Pro`、`Amazon-FMR/Ergo` 系（`Ergo` / `-bf16` / `-mxfp8`）、`baidu/Unlimited-SVG`、`LumineResearch/Lumine2`、`tencent/Hy4` / `Hy4-base` / `Hy4-flash` / `Hy4-flash-base` / `Hy4-flash-FP8`、`meituan-longcat/LongCat-2.5` 与 `-2.0`、`baidu/ERNIE-5.5-Flash-Preview` / `-BF16` / `-FP8` / `-Base` / `-Base-BF16`、`inclusionAI/Ming-Image-0.2-Design`、`PhaiModelLab/Phai-M1`、`XingChen-AGI/Xing4.1-Preview`、`thinkingmachines/Inkling-2-Mini` 与 `-Base`、`prism-ml/Ternary-Bonsai-2.5-27B-GGUF`、`zai-org/GLM-5.4`（含 `-BF16` / `-FP8`）、`nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-{GGUF,NVFP4,BF16,NVFP4-GGUF}`、`nvidia/Amazon-FMR-Ergo-NVFP4`、`nvidia/Qwen4-35B-A3B-NVFP4`、`tencent/Hy4.1-flash` 与 `-INT4`、`deepseek-ai/DeepSeek-V4.1-Flash-1214`、`meta-models/Muse-Glimmer-1.5-30B`、`PrimeIntellect/INTELLECT-4` 与 `-BF16`、`nex-agi/Nex-IC` 与 `-Flash`、`nvidia/Nemotron-Labs-Cascade-3-30B-A3B`、`mistralai/NemoChonk-Nano-95B-A7B-Preview` 与 `-Flash-422B-A24B-Preview`、`google/embeddinggemma-biomed` 三仓、`perplexity-ai/hydra-1-flash`、`PHANES-AI/TouchAnything-v2` 与 `TouchWAM-Pretrain`、`tencent/LIVoice-Simul-4B`、`XingChen-AGI/Xing-VL2.0-Decision-20261215`、`inclusionAI/Ling-3.3-flash`，以及 `?author=` 列表与 `?search=Qwen4-35B-A3B-GGUF&limit=200` / `?search=GLM-5.4`；`aihot.news/free-tokens`（`196,402`）＋ 首页（`323,441`）；`freellm.net`（`150,220`）；`runway.com/pricing`（两份 `1,510,550`）＋ `runway.com/news`（`0`）；`runware.ai/pricing`（`875,374` / `869,041`）；`fal.ai/happy-wan`（`324,113`）；`opencode.ai/docs/zen`（`137,198`）；`docs.qoder.com/zh/events/minimax-m4-discount` / `docs.qoder.cn/events/minimax-m4-discount`（`302,085` / `292,881`）；`antigravity.google/pricing`（`310,376`）＋ `antigravity.google/`（`245,956`）；`openai.com/index/introducing-gpt-6-3-astra/`（`583,859`）＋ `openai.com/pricing`（`864,700`）；`docs.devin.ai/desktop/models`（`746,611`）；`autoclaw.zhipuai.cn/blog/news`（`72,494`）；`www.minimaxi.com/pricing`（`289,188`）；`deepseek.com` 价目（`29,632`）；`OpenAI` `Skydive` 三页（`430,533` / `115,991` / `75,616`）；`anthropic.com/pricing`（`1,490,893`）＋ `anthropic.com/news/claude-opus-5-6`（`554,476`）＋ 新闻列表（`349,867`）＋ 工程页（`349,163`）；`moonshot.html`（`368,157`）＋ `kimi.com` 博客列表（`301,775`）＋ 首页（`80,035`）；`volcengine.html`（`1,088,948`，骨架壳） / `volcengine_free.html`（`1,973,723`）；`sf_models`（`546,748`）、`bailian_models`（`148,885`）、`hf_papers`（`675,666`）、`gh_trending`（`553,007`）、`gblog_ai`（`475,085`）、`deepmind_blog`（`29,496` gzip）；`AIHOT` 首页与羊毛页、`freellm.net`、`IT之家` / `量子位` / `TechCrunch` / `The Verge` 等媒体索引（只作线索）。

**二手/聚合来源（已标注）**：`AIHOT`（羊毛页、首页，只作线索与转引）；`freellm.net`（第三方名录）；`IT之家` / `量子位` / `TechCrunch` / `The Verge` 等媒体索引（只作线索）；`WorkBuddy` 限免与 `Hy4.1 flash` 规格仍为 `IT之家` `12/24` 两条转述（媒体口径、未见官方页）；`OpenCode` `Crux-Alpha Free` 的描述与免责声明为 `opencode.ai/docs/zen` 页面原文；外部检索到的第三方讨论**未落盘、未直抓，本期不据此改写一手数字**。

**核查纪律**：① 每个数字都来自当次抓取的原文，**不做跨期相加、不做跨名单相减**；② `HF` 读数来自镜像（`huggingface.co` 本机 `000`，本期 `90` 端点首轮 `429` `20` 行已串行补抓为 `200`）；③ `downloads` 为近 `30` 天口径、**可负增长、可整批刷新、可整月冻结**；④ 聚合器**只作方向证据，不作官方口径**；⑤ **页字节一律 `wc -c`、同抓次配对**；⑥ **「公告日」「仓的 `createdAt`」「上架日」三件事分开写**；⑦ **没取到的页写「未复核」，不写「没变化」**；⑧ **半截响应整次作废、但每期重抓两份复验可自愈**（避坑 `468` / `489` / `492`）；⑨ **`200` 空体按 `0` 字节记**（避坑 `479`）；⑩ **`pricing` 字典变动先拆「数字变动 / 仅增删字段」；非价格字段再单列**（避坑 `459` / `481`）；⑪ **平台价与官方价分列**；⑫ **开源权重与免费 API 分四层核**；⑬ **同字节看 `md5`，同 `md5` 才写逐字节未变；同长换 `md5` 写「换文件」**（避坑 `493`）；⑭ **`?author=` 列表与详情冲突以详情为准，并把接口名写出来**（避坑 `482`）；⑮ **免费池每期做集合 `in` / `out`**（避坑 `463`）；⑯ **`:batch` / `:tee` / `:free` / `~` 先归一化到主线再数模型**（避坑 `464` / `476` / `480`）；⑰ **聚合页总数变化拆「改名同卡 / 改价同卡 / 真实下架」**（避坑 `483`）；⑱ **页面变小先看模板行减少、活动撤下、还是 JS 骨架壳**（避坑 `485` / `491` / `495`）；⑲ **同字节 + `md5` 变只写文件换过**（避坑 `484`）；⑳ **权威仓 / API 目录 / 下游平台三处分开写、不互证「免费」**（避坑 `473`）；㉑ **`expiration_date` 到期下架逐条按日期核、与字段计数对账**（避坑 `487`）；㉒ **gzip 魔数页先解压再判读、不按普通文本计入 diff**（避坑 `488` / `498`）；㉓ **聚合器四格逐项写差值、新增付费模型不进免费池**（避坑 `490`）；㉔ **恢复与归零逐文件记账、每期重数零字节数**（避坑 `494`）；㉕ **`0` 字节 / `404` / `301` 三种状态分开数**（避坑 `494`）；㉖ **每行「已过 / 距今」天数 = 基准日与截止日的日历差，出刊前逐行必检**（接 `113` 期纠错）；㉗ **文案改写 ≠ 条款变更，条款词逐项计数后再动行**（避坑 `496`）；㉘ **`-free` 新条目读全描述与免责声明，写清限时 / 敏感数据 / 地区限制**（避坑 `497`）；㉙ **「`A → B`（`±N`）」差值当场脚本复算，不手填**（接 `116` 期第五章第 `1` 条）。

**已知限制**：① `Hy4.1 flash` 的 `WorkBuddy` 限免仍只读到 `IT之家` `12/24` 两条转述，**未取到 `WorkBuddy` 官方页**；② `volcengine.html` 在本期退化为 JS 骨架壳，条款读数只来自原始脚本与同 URL 的 `volcengine_free.html`（`1,973,723` 完整），**未从浏览器渲染态复核**；③ `ag_home` 的 `/pricing` 周配额仍只写 `Baseline agent quota refreshed weekly`、无数字（第 `39` 期）；④ `Ling-3.3-flash` 只有仓元数据与 `lastModified`，**未读模型卡正文**、`license` 字段为空；⑤ `Dory2.0-4B` 四仓与 `TouchWAM` 等只读到详情 / 列表行、**未读 `README`**；⑥ `GLM-5.4` 的 `license: other` 未读 `LICENSE` 原文；⑦ `?author=` 列表与详情点赞滞后本期仍多处存在（`zai` 主仓 `1,449` vs `1,450`、`tencent` `752` vs `756`、`nvidia` 四仓 `3`/`17`/`2`/`1`、`deepseek` `5,677` vs `5,713`、`meta-models` `2,557` vs `2,590`、`Qwen` `12,571` vs `12,601`），正文以详情为准；⑧ `runway_news` / `windsurf_pricing` / `aa_home` / `cognition_blog` 本期仍归零；`volcengine.html` 骨架壳属新形态缺口；⑨ `Devin` `pricing` / `changelog` 均 `404`，仍不可作条款依据；⑩ `meta-models/Muse-Ember` 仓仍取不到（`MISSING`），与 `OpenRouter` 两处不一致**本期未解释**；⑪ 带小时的倒计时**保留上期小时位、只进天数**，不足一天的部分未逐行重算；⑫ `Skydive` / `Anthropic` 两页相对时间 `Updated` 为渲染值、未作条款证据；⑬ `AIHOT` 的折算额逐条未逐一核、核实日按卡片字符串计数；⑭ `huggingface.co` 本机仍 `000`、`HF` 全部走 `hf-mirror.com`；⑮ `deepmind_blog` 为 gzip 载荷，可见文本按解压后计数。

---

"""

FOOT = """### ④ 本期第四章脚注

**① 三态分布（按 `CSV` 逐行实算；`CSV` 本期已重跑，`@@TOTAL@@` 条与表体一致）**：

- **【A】已过期但状态仍非收口态：`@@A@@` 条（`115` 期 `44`，`@@D_A@@`）** —— 桶内最老的仍是 `腾讯老混元` 停服（`09-30`，**已过 `92` 天**，`Q04` 连续第 `86` 期未决，本期已与 `4.1` 第 `4` 行对齐）；`豆包工作 30 天订阅`（`10-17`，已过 `75` 天）、`腾讯智能体平台元器`（`10-29`，已过 `63` 天）；最年轻的仍是 `杭州全城 Coding`（`12-09`，已过 `22` 天）。**本期 A 桶无进出。**
- **【B】14 天内到期：`@@B@@` 条（`115` 期 `10`，`@@D_B@@`）** —— `12/31` 六条（`Gemini 3.8 Flash`、`Moonshot K2`、`腾讯云 TokenHub`、`微信小程序`、`Hy4 flash` 工作台限免、`七牛云 Conatus`，**距今 `0` 天、当日到期**）＋ `Runway` 企业版（`12/31` `Sign by 12/31`，距今 `0` 天；`promoBanners` 第一条 `expiresAt 2026-12-23` 已过、行仍 `🟠`）＋ `fal HappyWan`（`12/31 23:59 PT` / 北京 `1/1 15:59`，距今 `1` 天）＋ `OpenAI Skydive` 假期促销（`1/3`，距今 `3` 天）＋ `Anthropic` 假期用量翻倍（`1/4 08:00` 北京，距今 `4` 天）＋ **`火山引擎` `Seedance 2.6 flash` 限时 `8` 折（`1/14`，距今 `14` 天，由 E 桶「>14 天」随基准日推进到 `14` 天移入）**。**`12/31` 距今 `0` 天（当日）；本期 B 桶 `+1`、E 桶 `−1`，系同一行移桶、非新入表。**
- **【C】已结束：`@@C@@` 条（`115` 期 `9`，`@@D_C@@`）** —— `Qoder MiniMax M4`、`电信星辰 MaaS`、`Cognition Devin` 试用档、`MiniMax H3-Image` 旧版仍在；**本期 C 桶无进出**。
- **【D】无截止日：`@@D@@` 条（`115` 期 `233`，`@@D_D@@`）** —— `4.2` 补入 `0` 行（`80 → 80`）；无旧名归并。
- **【E】窗口外（>14 天）：`@@E@@` 条（`115` 期 `2`，`@@D_E@@`）** —— 只剩 `腾讯混元` `Hy4.1 flash` · `WorkBuddy` 限时免费（`1/31`，距今 `31` 天）；`火山引擎` `Seedance 2.6 flash`（`1/14`，距今 `14` 天）已移入 B 桶。
  **对账：`A@@A@@ + B@@B@@ + C@@C@@ + D@@D@@ + E@@E@@ = @@TOTAL@@`。** ✅ **`CSV` 按 `116` 表体重建，`@@TOTAL@@` 条与表体一致**；**`@@TOTAL@@ = 4.1 的 76 + 4.2 的 80 + 总账并入的 142`**；**`298 → @@TOTAL@@`（`4.1` 补入 `0`、`4.2` 补入 `0`，无删行）**。

**② 色标与状态双口径（按 `CSV` 实算，共 `@@TOTAL@@`）**：

- **色标（状态列行首）**：🟢`@@GREEN@@`（`115` 期实取 `223`，`@@GDIFF_P1@@`）/ 🟡`@@YELLOW@@` / ⚠`@@WARN@@` / 🟠`@@ORANGE@@` / ⚪`@@WHITE@@` / 🔴`@@RED@@` / 空`@@EMPTY@@` ＝ **`@@TOTAL@@`**
- **`classify()`（状态列语义）**：`live @@LIVE@@`（`115` 期实取 `222`，`@@LDIF_P1@@`）/ `pending @@PENDING@@` / `unclear @@UNCLEAR@@` / `switch @@SWITCH@@` / `over @@OVER@@` / `crit @@CRIT@@` ＝ **`@@TOTAL@@`**

**本期净变化：`0` 状态改档、`0` 色标改档（`4.2` 全部 80 行状态列色标与 `115` 期同值；`4.1` 无色标变动）；`0` 归档 / `0` 改期 / `0` 补入 / `0` 移出。**

**⚠️ `🟢` 与 `live` 差 `@@GDIFF@@`，第 `28` 期仍在 —— 结构性差额，不是错误。** 差额出在 `OpenCode DeepSeek V4.1 Flash` 那一行（状态列同时含「口径」与「存疑」，`classify()` 先命中 `unclear`，色标却是 `🟢`）。**处置：差额每期实跑、不当常数、不追改历史。**

**③ 逐行 diff（按行名对齐）**：

- **`4.1` 共 `76` 行（`76 → 76`，补入 `0` 行）**：**实质改写 `@@S41_SUB@@` 行**；**仅换数字 `@@S41_NUM@@` 行**（天数 `±1`、期数推进等）；**一字未动 `@@S41_SAME@@` 行**。**口径：带小时的短语保留上期小时位，只进天数**（第九章已知限制第 `11` 条）。
- **`4.2` 共 `80` 行（`80 → 80`，补入 `0` 行）**：**实质改写 `@@S42_SUB@@` 行**；**仅换数字 `@@S42_NUM@@` 行**；**一字未动 `@@S42_SAME@@` 行**。
- **`0` 归档 / `0` 改期 / `0` 补入 / `0` 移出**：**`4.1` `76 → 76`、`4.2` `80 → 80` → 总账 `222 → 222`、`CSV` `298 → 298`**。`OpenRouter` 免费档行读数 `488/17/14/18`（`115` 期 `491/17/14/18`）。

**④ `117` 期强制动作（`12` 条）**

1. **`488` 后是否继续出池**：`expiration_date 19` 中 `2027-01-04` 的 `ling-3.2-flash` 是否摘除；`claude-opus-4.1`（`1/8`）、`lingsante-3.1-air-vl`（`1/10`）、`gpt-4o-2024-05-13`（`1/13`）、`gpt-4.1-mini` 两条（`1/14`）是否临近；`:free 14` 与零价 `18` 是否仍逐条不变；`:batch 92` 是否回弹；`is_open_weight 199`、`is_moderated 143`、`alias 29` 是否再动。
2. **`qwen4-35b-a3b` 撤回后**：`$0.02` / `$0.15` 是否被重新上调、缓存 `$0.000003` 是否回填、`context 500,000` 是否保留；`deepseek-v4-pro` 三项涨后（`$1.3` / `$2.6` / `$0.1`）是否续涨或回吐；`beam-1.0-501b-a23b` `+108%`~`+166.7%` 是否站稳；`gemma-4-26b/31b` 与 `gemma-3-4b` 下调是否延续；`gpt-oss-120b/20b:batch` 新增缓存是否保留。
3. **`AIHOT` `53` / `¥751` / `33`**：`7` 张 `12/31` 当日卡（腾讯云 TokenHub 人像视频、硅基流动、超算互联网、TokenHub 语言与多模态、TokenHub 混元生 3D、微信小程序、ScaleDown）是否在 `1/1` 后批量下架；`华为云码道` 延至 `2027-02-28` 是否坐实；`Rime ≈¥333` 改价后是否再动；核实日 `12/31` `44` 张是否整批转 `1/1`；首页 `323,441` 是否续涨。
4. **`freellm.net` `493/252/31/427`**：`Models` / `Free & Online` / `No Credit Card` 是否续涨、`Providers 31` 是否变；`195 verified via live API` 是否推进；`Compare 493+` 与 `Last updated` 是否转 `Jan 1, 2027`。
5. **`HF` `27` 单位 `−52,571` 后**：下载是否反弹；`Qwen4 +19,555`、`MiniCPM5-GGUF +12,140`、`Qwen4-FP8 +12,018` 是否续涨；`Ternary −90,525` 与 `Inkling-2-Mini −13,136` 是否续跌；`likes` 本期 `0` 跌是否被打破。
6. **`Qwen4` `GGUF` `165,053,296`**：是否继续逼近 `170M`；`unsloth` `50,615,288` 与倍数 `81.61×`、官方主仓 `620,206`；进 / 出 `49` / `49`、`common_delta 5,008,463` 是否再变。
7. **`Dory2.0-4B` 第 `11` 期**：四仓 `225,683` / `1,402` 是否续涨、`NVFP4-GGUF` `2,069` / `11` 是否起量；`?author=nvidia` 点赞滞后 `3`/`17`/`2`/`1` 是否追平；`OpenRouter` 是否出现 `id`。
8. **`GLM-5.4` 第 `9` 天 / `Hy4.1 flash` 第 `10` 天**：`GLM-5.4` 三仓 `59,532` / `1,705` 走势、`lastModified` 是否再进窗口；`Hy4.1 flash` 两仓 `16,062` / `823`、`WorkBuddy` 限免官方页是否出现。
9. **`Ling-3.3-flash` 第 `7` 期 / `Muse Glimmer` / `EmbeddingGemma` / `NemoChonk`**：`Ling-3.3` `6,402` / `656` 与 `lastModified 12/29 14:01Z` 是否再动、`LLaDA3.0-Air-Preview` 等 `4` 个新仓是否起量；`Muse Glimmer` `106,653` / `2,590` 与 `GGUF 2,471,668`；`EmbeddingGemma` `2,903` / `504`；`NemoChonk Nano` `60,383` / `3,288`、`Flash` `14,269` / `1,203`。
10. **`fal` 文案 / `Runway` / `Runware` / `OpenCode` / `Qoder`**：`fal` 条款是否仍守 `Dec 31 11:59pm PT`（下期已过期、是否撤表）、文案是否再改（第 `11` 天）；`Runway` 两份是否仍 `1,510,550` 同 `md5`、`runway_news` 是否恢复；`Runware` 两份背向是否收敛、`Qwen-Image-3.5` 条目是否留；`OpenCode` `crux-alpha-free` 是否留、`-free` 唯一 id 是否变 `12`、`limited time` 是否撤；`Qoder` 到期第 `11` 天、三页 `md5` 是否再动。
11. **`Skydive` / `Anthropic` / 火山 / `sf_models`**：`Skydive` 第 `14` 天（距今 `2` 天）；`Anthropic` 假期第 `10` 天（距今 `3` 天）；`Seedance 2.6 flash` `8` 折第 `10` 天（个人 `1/14` 距今 `14` 天）；`volcengine.html` 是否脱离 JS 骨架壳、`volcengine_free.html` 是否仍同字节；`sf_models` 旧 Key `2027 年 1 月 1 日 0 点失效` 是否按期。
12. **载荷类型 / 恢复 / 归零与长期缺口**：`deepmind_blog` `29,496` gzip 是否再转 HTML（避坑 `498`）；`gblog_ai` `475,085` 是否守住；`ag_pricing` / `ag_home` 是否脱离零 diff；`Antigravity` 周配额第 `40` 期是否仍无数字；`0` 字节文件 `19` 个 / `21` 行重数；`lmarena` 第 `48` 期 / `grok` 第 `36` 期；`autoclaw_index` `72,494` 是否续同长、`md5 1bec256a` 是否续稳。

---

"""
