# -*- coding: utf-8 -*-
"""115 期正文后部：CH5 / CH6 / CH7 / CH8 / CH9 / FOOT。"""

CH5 = """## 五、本期纠错清单（对 114 期）

1. **`114` 期 `4.1` 第 `3` 行（`Cognition Devin` 试用档）与第 `71` 行（电信星辰 `MaaS`）「已过」天数各多算 `1` 天**：`114` 期这两行写「已过 `21` 天 `2` 小时 `8` 分」与「已过 `15` 天」，按 `114` 期基准日 `12/29` 实算应为 `20` 天 `2` 小时 `8` 分与 `14` 天（`12/9 → 12/29 = 20`、`12/15 → 12/29 = 14`）；同期 `114` 期 `4.1` 第 `1` 行 `Qoder`「`16` 天 `18` 小时 `7` 分」是对的（`12/12 24:00` 收口即 `12/13 00:00` → `16` 天）。**处置：`115` 期按基准日 `12/30` 实算回正为 `21` 天 `2` 小时 `8` 分（`12/9 15:59 → 12/30 18:07 = 21` 天 `2` 小时 `8` 分）与 `15` 天；`4.1` 与正文、脚注逐行同源，出刊前加「每行 `已过 / 距今` = 基准日 − 截止日 的日历差」必检（接 `113` 期同类错位）。**
2. **`114` 期对 `AutoClaw` 索引页「同值」自相矛盾，且 `md5` 写错**：`114` 期 `4.1` 第 `53` 行写「列表 `72,494` 字节十五期同值（`md5` 同值 `311eb250`）」，而同篇 CH3 第 `4` 节写「索引页 `72,494` 字节十七期同值、`md5 311eb250 → 1bec256a`」；回查 `114` 期同批落盘 `tmp_114_s/autoclaw_index.html` 的 `md5` 实为 `1bec256a`（`103`–`113` 期为 `311eb250`，`114`–`115` 为 `1bec256a`）。**处置：`115` 期第 `53` 行改写为「`103`–`115` 共 `13` 期同长；`md5 1bec256a` 与 `114` 同值、`103`–`113` 为 `311eb250`」；「同长」与「同 `md5`」分开计时、起点只用可回查快照（接避坑 `493`）。**
3. **`114` 期「实抓规模」按 URL 分组写错**：`114` 期 HEADER / CH8 写「`or` `21` / `hf` `91` / 站点 `136`」，按 `114` 期自身 `tmp_114_s/list.txt` 实算为 **`or` `19` / `hf` `90` / 站点 `139`**（合计仍 `248`）；`115` 期 `list.txt` 与 `114` 期逐行相同，分组数相同。**处置：`115` 期两处均按实算写 `19` / `90` / `139`；分组数由 `list.txt` 实跑、不手填。**
4. **`114` 期 `or_free_suffix.json` / `free_models_json.json` 字节数写错 `2` 字节**：`114` 期 CH1 第 `1` 节写两者均 `24,819` 字节，`114` 期实抓为 `24,821`（`or_free*.json` `28,409` 是对的）。**处置：`115` 期按实抓写 `28,405`（`−4`）/ `24,817`（`−4`），并在同处标「切片字节变、集合不变」；切片字节数一律 `wc -c` 当场取。**
5. **`114` 期 `4.1` 第 `23` 行（`MiniMax` M3 / M2 免费试用）状态列残留「本期只过 `6` 天」**：该行 `11/7` 到期、`114` 期已过 `52` 天，与同行「已过 `52` 天」直接冲突（旧期文案未随行更新）。**处置：`115` 期改写为「已过 `53` 天（`11/7` 到期，官方未给延长口径）。状态列未写收口口径，按纪律仍留在 `4.1`、不归档」，删净「只过 `6` 天」表述。**

---

"""

CH6 = """## 六、避坑提示（本期补入 4 条：491–494）

- **`491` 页面改版后旧文案会整段消失，先逐条比对新旧文案再写「未撤 / 仍在页」。** 本期 `fal_happywan.html` `530,934 → 326,468`（`−204,466`、`md5 dd645d8f`）：`Sign in for 2 free HappyWan videos in launch week` 与 `by December 21 … up to 250 more` 两段整段撤下（`December 21` `4 → 0` / `January 31` `4 → 0` / `480p` `7 → 0` / `2 free` `0`），改成 `Free generations on fal plans` 套餐表（`Starter 5` / `Standard 15` / `Pro 100` / `Max 250` 代）与 `everyone on a plan by Dec 31, 11:59pm PT`。**判据：① 页字节骤降（`−38%`）先按「改版」查、不要先写「模板行减少」；② 旧文案关键词逐条计数（撤下必须归 `0`）；③ 新表逐列读全（四档数字 + `Works on` 列 + 领取条件）；④ 领取口径变了就把 `4.1` 截止列与「第 N 天」一起改，不留旧截止日**（接避坑 `481` / `485`）。
- **`492` 半截响应会自愈，「上期半截」不是永久结论 —— 每期都要重抓两份再判。** 本期 `runway_pricing2.html` 由 `600,456` 恢复 `1,510,550`（`+910,094`、`md5 4fe8a203`，与第一份同字节同 `md5`），上期（`114`）它是无 `</html>` 的半截件、整次作废。**判据：① 同域两份页每期都抓、每期都判「完整 / 半截 / 0」；② 半截件只作废当期、不写「永久半截」；③ 两份恢复同 `md5` 时直接写「两份一致」；④ 与之相对，`runway_news` / `runway_news2`（上期刚恢复 `1,027,927`）本期又归 `0` —— 恢复与归零都逐文件记账（避坑 `489` / `494`）**。
- **`493` 「同 `md5` 未变」与「同长换文件」是两件事，都要逐期复核、不继承上期结论。** 本期 `opencode_zen.html` `136,479` 字节、`md5 f2815e69` 与 `114` 期逐字节未变（上期是 `md5` 刚变过：`f071490f → f2815e69`），不能因为上期变了就假定本期也变；反过来 `autoclaw_index.html` `72,494` 字节两期同长但 `md5` 由 `311eb250` 换 `1bec256a`（`114` 期起），不能写成「同值」。**判据：① 每期实取 `md5` 与字节数；② 同字节 + 同 `md5` 才写「逐字节未变」；③ 同字节 + `md5` 变写「同长换文件」；④ 「连续 N 期同值」只在可回查快照范围内计数（本期只能证 `103` 期起）**（接避坑 `484`）。
- **`494` `0` 字节、`000` 与恢复是流动状态，恢复一期不等于守住。** 本期 `gblog_ai`（`0 → 475,085`）与 `deepmind_blog`（`0 → 190,067`，且由 `114` 期 `29,496` 字节 gzip 载荷转为普通 HTML）恢复；同时 `aa_home`（`924,928 → 0`）、`cognition_blog`（`401,606 → 0`）、`runway_news` / `runway_news2`（`1,027,927 → 0`）、`windsurf_pricing` / `windsurf_pricing2`（`429,736 → 0`）新归零 —— 零字节文件由 `14` 个 / `16` 行涨到 `19` 个 / `21` 行。**判据：① 每期分别列「恢复 / 新归零 / 守住」，不写「已恢复稳定」；② 恢复页先看文件头魔数（`deepmind_blog` 上期 gzip、本期普通 HTML）；③ `000` 与 `404` 分开计数（`leiphone` 是 `404`、`1,289` 字节响应体，不是 `0` 字节）；④ 零字节文件数每期重数、不照抄上期数**（接避坑 `479` / `488`）。

---

"""

CH7 = """## 七、按任务选型速查（延续 114 期 · 本期改 `22` 行）

| 你想要 | 选这个 | 本期变化 | 边界 |
| --- | --- | --- | --- |
| **零成本调 API、要免费池** | `OpenRouter` `:free` 池 | **全量 `491` 持平第 `1` 期（进 `0` / 出 `0` / 留 `491`）；五格 `17/14/18/93/27` 全平；`:free 14` 与零价 `18` 逐条不变（`zero diff` / `free diff` 均空）** | **`max_price=0 17` 含 `lyria` 三条；`prompt=0 18` 还含 `openrouter/free`；`:tee` 与主行不相加；`expiration_date 21 → 22`** |
| **想用混元新 Flash、要免费额度** | `腾讯混元 Hy4.1 flash` · `WorkBuddy` | **限时免费至 `2027-01-31`（媒体转述；按 `12/30` 逐期口径距今 `32` 天）；第 `8` 天；两仓 `9,351` / `705` 与 `4,677` / `63`** | **产品内限免、不是 API 免费；未取到 `WorkBuddy` 官方页；`IT之家` `12/24` 两稿为唯一口径** |
| **想调 `Hy4.1 flash` API** | `openrouter.ai` 的 `tencent/hy4.1-flash` | **主行 `$0.035` / `$0.1405` / `$0.0015` 未动；`:tee` 三项仍停在 `$0.60` / `$2.40` / `$0.06`** | **`:tee` 是可信执行环境变体、不与主行相加；`hy4.1` 主行未涨、同族 `hy4-flash` 本期已涨** |
| **便宜调 DeepSeek 新 Flash** | `openrouter.ai` 的 `1214` / `1214:batch` | **`1214` 及别名 `~deepseek/deepseek-flash-latest` 三项各 `+900.0%`：输入 `$0.015 → $0.15` / 输出 `$0.06 → $0.60` / 缓存 `$0.0003 → $0.003`，并新增 `6` 段分时 `overrides`** | **周末与工作日 UTC `00–01` / `04–06` / `10–24` 走基础价，工作日 UTC `01–04` / `06–10` 为 `2` 倍（`$0.30` / `$1.20` / `$0.006`）；`1214:batch` 输入 `+31.6%` / 输出 `+11.1%` / 缓存 `$0.002 → $0`、上限 `943,718 → 384,000`** |
| **要便宜的开源 Flash API 替代** | `tencent/hy4-flash`（OpenRouter） | **三项齐涨：输入 `$0.035 → $0.05`（`+42.9%`）/ 输出 `$0.1405 → $0.2`（`+42.3%`）/ 缓存 `$0.0015 → $0.003`（`+100.0%`）** | **上限同时上调：`context 524,288 → 1,048,576`、`max_completion 471,859 → 943,718`；涨后不再含折扣** |
| **30B 开源多模态、单卡本地跑** | `meta-models/Muse-Glimmer-1.5-30B` | **`99,263`（`+8,415`）/ `2,444` 赞（`+119`，详情）；`?author=meta-models` `14` 条 `99,263` / `2,444` 追平；`OpenRouter` 本期未动** | **`Apache-2.0`；同族 `GGUF` `2,316,663` / `638`、`NVFP4` `43,166` / `568`** |
| **新开源、要 `:free` 同日可调** | `prime-intellect/intellect-4` / `:free` | **`5,490`（`+488`）/ `405` 赞（`+4`）；`INTELLECT-4-BF16` `1,003`（`+86`）/ `11`（`+1`）；`:free` `$0`/`$0` 不变** | **`MIT`；`:free` 仍在 `:free 14` 池；`lastModified 12/24 13:24Z` 未变** |
| **半导体 IC 设计 agent** | `nex-agi/Nex-IC` | **`773`（`+52`）/ `12` 赞（`0`）；`$0.60`/`$2.40`、`262K` 不变；同族 `Nex-IC-Flash` `297`（`+6`）/ `9`（`−1`）** | **`MIT`；约 `749B`；`Nex-IC-Flash` 为 `license: other`** |
| **NVIDIA 新 MoE 开源** | `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` | **`25,566`（`+1,824`）/ `1,352` 赞（`+42`，详情；`?author=nvidia` 列表 `1,327` 滞后 `25`）；`OpenRouter` `491` 条仍无 id** | **`openmdw-1.1` 须读原文；`created 12/18 05:31Z`、`40` 文件** |
| **NVIDIA 4B 级小模型** | `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B` | **第 `9` 期四仓全涨：`GGUF 173,946`/`648`、`NVFP4 4,408`/`165`、`BF16 10,308`/`430`、`NVFP4-GGUF 558`/`6`；三仓合计 `188,662`/`1,243`（`+27,548`/`+156`）、四仓 `189,220`/`1,249`** | **`license: other`；`?author=nvidia` 列表点赞滞后 `1`/`35`/`9`/`13`；`OpenRouter` 无 id** |
| **要便宜的开源 `:free` 国产档** | `z-ai/glm-5.3:free` | **仍在 `:free 14` 池内，`$0`/`$0`；主线 `z-ai/glm-5.4` `$1.4`/`$4.4`、`1M` 本期未动；`glm-5.3` 主线输入 `−82.8%` / 输出 `−22.3%` / 缓存 `0 → $0.0000765`** | **`glm-5.2` 同期输入 `−89.5%` 而输出 `+114.9%`（买单输出要算价）；目录字段能加能删、不入 `4.1`（避坑 `469`）** |
| **监控平台侧价格 / 字段变动** | `OpenRouter` 全量 `pricing` | **`10` 行变动（含别名行；`0` 行仅字段）、`5` 处非价格字段；`expiration_date 21 → 22`（`sonnet-4.5` 新增 `2027-03-30`）、`alias 29`、`is_open_weight 200`、`is_moderated 142`** | **`1214` 及别名各 `+900.0%` 回刊例价、`qwen4-35b-a3b` 输入 `+200.0%`、`hy4-flash` 缓存 `+100.0%`；非价格：`1214:batch` 上限 `943,718 → 384,000`** |
| **一键跑 `Qwen4`（`4-bit`）** | `unsloth/Qwen4-35B-A3B-GGUF` | **`48,935,010`（`+1,345,864`）/ `5,279` 赞（`+165`）；`GGUF` 合计 `155,392,154`（`+3,811,648`、进 `27` / 出 `27` / 留 `173`）；`81.47×`** | **`limit=200` 是下界；留榜 `common_delta 4,165,401`；官方主仓 `600,651`** |
| **搬官方权重、要可审计** | `Qwen/Qwen4-35B-A3B` | **`600,651`（`+17,987`）/ `12,373` 赞（`+171`）；`-FP8` `552,578`（`+12,638`）/ `1,185`（`+4`）** | **`downloads` 近 `30` 天口径；`?author=Qwen` 列表与详情同值** |
| **医疗影像/文本离线检索** | `google/embeddinggemma-biomed` | **第 `14` 天 `2,804`（`+104`）/ `502` 赞（`+2`）；`GGUF` 仓 `4,429`（`+89`）/ `4`（`0`）；`litert-lm` `74`/`4` 未动** | **`HAI-DEF Terms`（`license: other`）；分数官方自报** |
| **最强国产旗舰、但只能调 API** | **MiniMax `M4` / `H3-Image`** | **`MiniMax-M4` 官方仓仍无；`www.minimaxi.com/pricing` `289,188` 同字节 `md5` 变、第二版第 `43` 天无日期；`MiniMax-H3-Image` 列表 `1,138,550`（`+50,493`、点赞 `1,719`）** | **第三方仓是社区蒸馏；`?author=MiniMaxAI` 仍 `24` 仓** |
| **要一个 `$0` 的浏览器 agent 额度** | `Google Antigravity` 个人免费档 | **`/pricing` `310,376`（`−1,287`、`md5 d2d23603`）：可见文本 diff 仅新增 `Skip to content`；`$0/month`、`Models included` `6` 处、`Gemini Helium` / `Hydrogen` 各 `7`；`ag_home` `245,956`（`−1,092`）** | **Pro `$19.99`、Ultra `From $99.99`；周配额仍无数字（第 `38` 期）；`Antigravity Mobile` `6` 处** |
| **要一个「替你在电脑上点」的免费时长** | `OpenAI Skydive` 假期促销 | **`ChatGPT Plus`（EEA / 英国 / 瑞士除外）或 `Business` 标准席每周 `60` 分钟 `Default` 速度免费，到 `2027-01-02 10:00 PT`（第 `12` 天、距今 `4` 天）** | **自动灰度、无需报名；帮助页 / 促销页可见 diff 仅 `Updated: 15 hours ago → 2 days ago`；产品页同字节 `md5` 变** |
| **写代码、要平台内免费模型** | `OpenCode` `-free` 池 | **`10` 个唯一 `id` 不变；页 `136,479` 同字节同 `md5 f2815e69` 逐字节未变（`114` 期同）** | **`limited time` 无结束日；`SubQ Savant 1.5 / 1.4` 为付费、不进免费池（避坑 `490`）** |
| **国内免费额度、要一页看全** | `AIHOT` Token 羊毛 | **`55` 项（`+1`）/ `¥752`（`+49`）/ 页 `200,658`（`+2,133`）/ `33` 项 API（`+1`）；`Offer` 进 `1` 出 `0`（腾讯云 TokenHub `50` 积分人像视频卡）；核实日 `12/30` `42` 张** | **折算自报、不配平；未随批 `13` 张；`12/31` 到期卡距今 `1` 天；官方 TokenHub 页只写 `YT-Video-HumanActor 50 积分`、无「人像视频」** |
| **视频/图像分发层促销** | `Runway` / `Runware` / `fal` | **`Runway` `pricing` `1,510,550` 完整、`pricing2` 由半截恢复 `1,510,550` 同 `md5`、`runway_news` 归零；`Runware` `873,647`（`−7,401`）；`fal` `326,468`（`−204,466`）页改版、改按套餐发免费代次** | **`Kling 4.0` 促销与 `Black Friday` 均已过期；`fal` 领取改 `by Dec 31, 11:59pm PT`（距今 `2` 天）；改版后旧文案整段消失（避坑 `491`）** |
| **查一次性限时表 / 已过期清单** | 本期 `4.1`（`76` 行） | **`Qoder` 到期 `17` 天 `18` 小时 `7` 分（`302,085` / `292,881`）；`12/31` 距今 `1` 天；`fal` `12/31 23:59 PT` 距今 `2` 天；`Skydive` `1/3` 距今 `4` 天；`Hy4.1 flash` · `WorkBuddy` 限免 `1/31` 距今 `32` 天** | **带小时短语保留上期小时位、只进天数；`Devin pricing 404` 第 `21` 期；`fal` 截止列改 `12/31 23:59 PT`（＝北京 `1/1 15:59`）** |

---

"""

CH8 = """## 八、本期信源体系更新

**① 本期主抓（窗口 `12/29 16:40 → 12/30 18:20`）：** `openrouter.ai/api/v1/models` 全量 `491` ＋ 切片（`?max_price=0`、`or_free.json` 三份 `28,405`、`or_free_suffix` / `free_models_json` `24,817`、`or_batch.json`、`or_tee.json`）＋ 单查（`minimax-m4` / `qwen4` / `tinsel` / `ling-` / `glm-5.3` / `muse-ember` / `particle` / `glm-5.4` / `deepseek-v4.1-flash` / `qwen3.8-27b` / `kimi-k3`）；`hf-mirror.com` 的 `27` 单位详情 ＋ `Qwen4` GGUF `limit=200` ＋ `?author=` 列表（`Qwen` `40`、`openbmb`、`MiniMaxAI`、`baidu` `43`、`tencent` `25`、`nvidia` `25`、`moonshotai`、`sii-nex`、`deepseek-ai` `15` / `30`、`zai` `30`、`meta-models` `14`、`inclusionAI` `20`、`tmlab` `12`、`google`、`perplexity`、`primeintellect`、`nex-agi`、`amazon`、`mistralai`、`xingchen`、`phanes` 等）＋ `?search=GLM-5.4`（`30`）；`aihot.news/free-tokens`（`200,658`）＋ 首页（`309,746`）；`freellm.net`（`147,380`）；`runway.com/pricing` 两份（均 `1,510,550`）＋ `runway.com/news` 三份（`0`）；`runware.ai/pricing` 两份（均 `873,647`）；`fal.ai/happy-wan`（`326,468`）；`opencode.ai/docs/zen`（`136,479`）；`docs.qoder.com/zh/events/minimax-m4-discount` / `docs.qoder.cn/events/minimax-m4-discount`（`302,085` / `292,881`）；`antigravity.google/pricing`（`310,376`）＋ `antigravity.google/`（`245,956`）；`openai.com/index/introducing-gpt-6-3-astra/`（`583,922`）＋ `openai.com/pricing`（`864,699`）；`docs.devin.ai/desktop/models`（`746,611`）；`windsurf.com/pricing` 两份（`0`）；`autoclaw.zhipuai.cn/blog/news`（`72,494`）；`www.minimaxi.com/pricing`（`289,188`）；`deepseek.com` 价目（`29,632`）；`OpenAI` `Skydive` 三页（`431,146` / `115,804` / `75,582`）；`anthropic.com/pricing`（`1,490,893`）＋ `anthropic.com/news/claude-opus-5-6`（`554,476`）＋ 新闻列表（`349,867`）＋ 工程页（`349,163`）；`moonshot.html`（`368,128`）＋ `kimi.com` 博客列表（`301,942`）＋ 首页（`80,031`）；`volcengine.html` / `volcengine_free.html`（均 `1,973,723`、`md5` 同变）；`sf_models`（`546,748`）、`bailian_models`（`150,203`）、`hf_papers`（`462,814`）、`gh_trending`（`550,116`）、`glm54.html` / `zhipu_models.html`（`239,286`）、`gblog_ai`（`475,085` 恢复）、`deepmind_blog`（`190,067` 恢复）；新卡一手页 `cloud.tencent.com/document/product/1823/130053`（gzip 载荷、解压 `393,000` 字节）。

**② 端点清单：** 本期 **`248` 个端点**（与 `114` 期**逐行相同**、无新增无删除）；按 URL 分组：`or` `19` / `hf` `90` / 站点 `139`；`248` 行 ＝ `246` 个唯一文件名 ＋ `mistral_news.html` / `xai_news.html` 各重复 `1` 行。**无新增文件名**（`114` 期新增的 `10` 个 HF 端点沿用）。

**③ 本期 `000` / 缺口（`19` 个 `0` 字节文件 / `21` 行，全在站点侧；`HF` `90` 端点全 `200`、`or` `19` 端点全 `200`）：** `aa_home`、`aihot_vx`、`cognition_blog`、`grok_pricing`、`hn_front`、`lmarena`、`meta_ai_blog`、`meta_blog`、`mistral_news`（`×2`）、`mistral_news2`、`openai_chatgpt_pricing`（`301`）、`papers_hf`、`perplexity_blog`、`runway_news`、`runway_news2`、`runway_news3`、`windsurf_pricing`、`windsurf_pricing2`、`xai_news`（`×2`）＝ `000` `18` 文件 / `20` 行 ＋ `301` `1` 文件 / `1` 行（无 `200` 空体）。**本期恢复 `200` 两个**：`gblog_ai`（`0 → 475,085`）、`deepmind_blog`（`0 → 190,067`，普通 HTML）；**本期新归零 `6` 个文件**：`aa_home`、`cognition_blog`、`runway_news`、`runway_news2`、`windsurf_pricing`、`windsurf_pricing2`。`leiphone` 为 `404`（`1,289` 字节响应体、非 `0` 字节）；`devin_pricing` / `devin_changelog` 仍 `404`。**长期缺口**：`lmarena`（第 `46` 期）、`grok.com/pricing`（第 `34` 期）。

**④ `404` / `403` / `412` / `301`：** `404` ＝ `autoclaw_m11w5`–`m11w9`（各 `19,028` 字节）、`devin_changelog`（`581,948`）、`devin_pricing`（`504,315`）、`gh_touchanything`（`132`）、`ithome_ai`（`2,192`）、`leiphone`（`1,289`）、`qoder_events`（`117,404`）；`403` ＝ `geekpark`（`110`）、`ms_ai_blog`（`5,207`）、`producthunt_ai`（`5,287`）；`412` ＝ `caict`（`2,513`）；`301` ＝ `openai_chatgpt_pricing`（`0` 字节）。

**⑤ 新信源抽样（用户 `T0–T4` 清单）：** 本期未扩大抽样，沿用 `098` 的 `27` 个抽样结论（`11` 个 `200`、`16` 个 `000`/`403`/`404`）；`aihot.news` 主站可读；本期新读 / 复读的页面：`cloud.tencent.com/document/product/1823/130053`（腾讯云 TokenHub 新人免费包一手页，gzip 解压读）、`fal.ai/happy-wan`（改版后新版面）、`runway.com/pricing` 两份（`pricing2` 恢复）、`antigravity.google/pricing` 与首页、`zai-org/GLM-5.4` 三仓详情、`tencent/Hy4.1-flash` 两仓详情、`nvidia` `Dory2.0-4B` 四仓详情、`PHANES-AI` `?author=` 列表（`TouchWAM` 新仓）、`inclusionAI` `Ling-3.3-flash` 详情。

---

"""

CH9 = """## 九、来源与核查说明

**本期一手来源（按引用顺序）**：`openrouter.ai/api/v1/models`（全量 `491` 与 `max_price=0` / `:free` / `:batch` / `:tee` 子集，`id` 已落盘）；`hf-mirror.com/api/models/` 的 `27` 个跟踪单位与 `Qwen/Qwen4-35B-A3B` 与 `-FP8`、`openbmb/MiniCPM5-15B-A2.5B` 与 `-GGUF`、`moonshotai/Kimi-K3.1-Pro`、`Amazon-FMR/Ergo` 系（`Ergo` / `-bf16` / `-mxfp8`）、`baidu/Unlimited-SVG`、`LumineResearch/Lumine2`、`tencent/Hy4` / `Hy4-base` / `Hy4-flash` / `Hy4-flash-base` / `Hy4-flash-FP8`、`meituan-longcat/LongCat-2.5` 与 `-2.0`、`baidu/ERNIE-5.5-Flash-Preview` / `-BF16` / `-FP8` / `-Base` / `-Base-BF16`、`inclusionAI/Ming-Image-0.2-Design`、`PhaiModelLab/Phai-M1`、`XingChen-AGI/Xing4.1-Preview`、`thinkingmachines/Inkling-2-Mini` 与 `-Base`、`prism-ml/Ternary-Bonsai-2.5-27B-GGUF`、`zai-org/GLM-5.4`（含 `-BF16` / `-FP8`）、`nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-{GGUF,NVFP4,BF16,NVFP4-GGUF}`、`nvidia/Amazon-FMR-Ergo-NVFP4`、`nvidia/Qwen4-35B-A3B-NVFP4`、`tencent/Hy4.1-flash` 与 `-INT4`、`deepseek-ai/DeepSeek-V4.1-Flash-1214`、`meta-models/Muse-Glimmer-1.5-30B`、`PrimeIntellect/INTELLECT-4` 与 `-BF16`、`nex-agi/Nex-IC` 与 `-Flash`、`nvidia/Nemotron-Labs-Cascade-3-30B-A3B`、`mistralai/NemoChonk-Nano-95B-A7B-Preview` 与 `-Flash-422B-A24B-Preview`、`google/embeddinggemma-biomed` 三仓、`perplexity-ai/hydra-1-flash`、`PHANES-AI/TouchAnything-v2` 与 `TouchWAM-Pretrain`、`tencent/LIVoice-Simul-4B`、`XingChen-AGI/Xing-VL2.0-Decision-20261215`、`inclusionAI/Ling-3.3-flash`，以及 `?author=` 列表与 `?search=Qwen4-35B-A3B-GGUF&limit=200` / `?search=GLM-5.4`；`aihot.news/free-tokens`（`200,658`）＋ 首页（`309,746`）；`cloud.tencent.com/document/product/1823/130053`（`393,000`，gzip 解压）；`freellm.net`（`147,380`）；`runway.com/pricing`（两份 `1,510,550`）＋ `runway.com/news`（`0`）；`runware.ai/pricing`（`873,647`）；`fal.ai/happy-wan`（`326,468`）；`opencode.ai/docs/zen`（`136,479`）；`docs.qoder.com/zh/events/minimax-m4-discount` / `docs.qoder.cn/events/minimax-m4-discount`（`302,085` / `292,881`）；`antigravity.google/pricing`（`310,376`）＋ `antigravity.google/`（`245,956`）；`openai.com/index/introducing-gpt-6-3-astra/`（`583,922`）＋ `openai.com/pricing`（`864,699`）；`docs.devin.ai/desktop/models`（`746,611`）；`autoclaw.zhipuai.cn/blog/news`（`72,494`）；`www.minimaxi.com/pricing`（`289,188`）；`deepseek.com` 价目（`29,632`）；`OpenAI` `Skydive` 三页（`431,146` / `115,804` / `75,582`）；`anthropic.com/pricing`（`1,490,893`）＋ `anthropic.com/news/claude-opus-5-6`（`554,476`）＋ 新闻列表（`349,867`）＋ 工程页（`349,163`）；`moonshot.html`（`368,128`）＋ `kimi.com` 博客列表（`301,942`）＋ 首页（`80,031`）；`volcengine.html` / `volcengine_free.html`（均 `1,973,723`）；`sf_models`（`546,748`）、`bailian_models`（`150,203`）、`hf_papers`（`462,814`）、`gh_trending`（`550,116`）、`glm54.html` / `zhipu_models.html`（`239,286`）、`gblog_ai`（`475,085`）、`deepmind_blog`（`190,067`）、`hunyuan.html`（`6,318`）、`doubao_work`（`61,970`）；`AIHOT` 首页与羊毛页、`freellm.net`、`IT之家` / `量子位` / `TechCrunch` / `The Verge` 等媒体索引（只作线索）。

**二手/聚合来源（已标注）**：`AIHOT`（羊毛页、首页，只作线索与转引）；`freellm.net`（第三方名录）；`IT之家` / `量子位` / `TechCrunch` / `The Verge` 等媒体索引（只作线索）；`WorkBuddy` 限免与 `Hy4.1 flash` 规格仍为 `IT之家` `12/24` 两条转述（媒体口径、未见官方页）；腾讯云 TokenHub 的「`≈¥50`」「人像视频」为 `AIHOT` 卡片描述与折算，官方页只写 `YT-Video-HumanActor 50 积分`；外部检索到的第三方讨论**未落盘、未直抓，本期不据此改写一手数字**。

**核查纪律**：① 每个数字都来自当次抓取的原文，**不做跨期相加、不做跨名单相减**；② `HF` 读数来自镜像（`huggingface.co` 本机 `000`，本期 `90` 端点全 `200`）；③ `downloads` 为近 `30` 天口径、**可负增长、可整批刷新、可整月冻结**；④ 聚合器**只作方向证据，不作官方口径**；⑤ **页字节一律 `wc -c`、同抓次配对**；⑥ **「公告日」「仓的 `createdAt`」「上架日」三件事分开写**；⑦ **没取到的页写「未复核」，不写「没变化」**；⑧ **半截响应整次作废、但每期重抓两份复验可自愈**（避坑 `468` / `489` / `492`）；⑨ **`200` 空体按 `0` 字节记**（避坑 `479`）；⑩ **`pricing` 字典变动先拆「数字变动 / 仅删字段」；非价格字段再单列**（避坑 `459` / `481`）；⑪ **平台价与官方价分列**；⑫ **开源权重与免费 API 分四层核**；⑬ **同字节看 `md5`，同 `md5` 才写逐字节未变；同长换 `md5` 写「换文件」**（避坑 `493`）；⑭ **`?author=` 列表与详情冲突以详情为准，并把接口名写出来**（避坑 `482`）；⑮ **免费池每期做集合 `in` / `out`**（避坑 `463`）；⑯ **`:batch` / `:tee` / `:free` / `~` 先归一化到主线再数模型**（避坑 `464` / `476` / `480`）；⑰ **聚合页总数变化拆「改名同卡 / 真实下架」**（避坑 `483`）；⑱ **页面变小先看模板行减少还是活动撤下；改版要整段重读**（避坑 `485` / `491`）；⑲ **同字节 + `md5` 变只写文件换过**（避坑 `484`）；⑳ **权威仓 / API 目录 / 下游平台三处分开写、不互证「免费」**（避坑 `473`）；㉑ **`expiration_date` 到期下架逐条按日期核、与字段计数对账**（避坑 `487`）；㉒ **gzip 魔数页先解压再判读、不按普通文本计入 diff**（避坑 `488`）；㉓ **聚合器四格逐项写差值、新增付费模型不进免费池**（避坑 `490`）；㉔ **恢复与归零逐文件记账、每期重数零字节数**（避坑 `494`）；㉕ **`0` 字节 / `404` / `301` 三种状态分开数**（避坑 `494`）；㉖ **每行「已过 / 距今」天数 = 基准日与截止日的日历差，出刊前逐行必检**（接 `113` 期纠错）。

**已知限制**：① `Hy4.1 flash` 的 `WorkBuddy` 限免仍只读到 `IT之家` `12/24` 两条转述，**未取到 `WorkBuddy` 官方页**；② 腾讯云 TokenHub 新卡一手页为 gzip 载荷、只解压读到标题 / 时间段 / `YT-Video-HumanActor 50 积分` 与「100 万 Tokens」段落，**未逐条核 3D / 语言模型全部档位**；③ `ag_home` 的 `/pricing` 周配额仍只写 `Baseline agent quota refreshed weekly`、无数字（第 `38` 期）；④ `Ling-3.3-flash` 只有仓元数据与 `lastModified`，**未读模型卡正文**、`license` 字段为空；⑤ `Dory2.0-4B` 四仓与 `TouchWAM` 新仓（`DexJoCo-VA` / `HandsOn` / `UniVTAC` / `Bench2Dex` 等）只读到详情 / 列表行、**未读 `README`**；⑥ `GLM-5.4` 的 `license: other` 未读 `LICENSE` 原文；⑦ `?author=` 列表与详情点赞滞后本期仍多处存在（`zai` 主仓 `1,317` vs `1,372`、`tencent` `682` vs `705`、`nvidia` 四仓 `1`/`35`/`9`/`13`、`deepseek` `5,583` vs `5,596`），正文以详情为准；⑧ `runway_news` / `windsurf_pricing` / `aa_home` / `cognition_blog` 本期归零，`pricing2` 之半截可自愈见避坑 `492`；⑨ `Devin` `pricing` / `changelog` 均 `404`，仍不可作条款依据；⑩ `meta-models/Muse-Ember` 仓仍取不到（`MISSING`），与 `OpenRouter` 两处不一致**本期未解释**；⑪ 带小时的倒计时**保留上期小时位、只进天数**，不足一天的部分未逐行重算；⑫ `Skydive` 两页 `Updated` 相对时间为渲染值、未作条款证据；⑬ `AIHOT` 的折算额逐条未逐一核、核实日按卡片字符串计数；⑭ `huggingface.co` 本机仍 `000`、`HF` 全部走 `hf-mirror.com`；⑮ `swebench` 文本提取已恢复正常（`2,393,132 → 2,408,991`），上期异常解除。

---

"""

FOOT = """### ④ 本期第四章脚注

**① 三态分布（按 `CSV` 逐行实算；`CSV` 本期已重跑，`@@TOTAL@@` 条与表体一致）**：

- **【A】已过期但状态仍非收口态：`@@A@@` 条（`114` 期 `45`，`@@D_A@@`）** —— 桶内最老的仍是 `腾讯老混元` 停服（`09-30`，**已过 `91` 天**，`Q04` 连续第 `85` 期未决，本期已与 `4.1` 第 `4` 行对齐）；`豆包工作 30 天订阅`（`10-17`，已过 `74` 天）、`腾讯智能体平台元器`（`10-29`，已过 `62` 天）；最年轻的仍是 `杭州全城 Coding`（`12-09`，已过 `21` 天）。**本期 A 桶 `−1`：`fal HappyWan` 截止列改 `12/31 23:59 PT`（＝北京 `1/1 15:59`）后移入 B 桶。**
- **【B】14 天内到期：`@@B@@` 条（`114` 期 `9`，`@@D_B@@`）** —— 六条 `12/31`（`Gemini 3.8 Flash`、`Moonshot K2`、`腾讯云 TokenHub`、`微信小程序`、`Hy4 flash` 工作台限免、`七牛云 Conatus`）＋ `Runway` 企业版（`12/31` `Sign by 12/31`，距今 `1` 天；`promoBanners` 第一条 `expiresAt 2026-12-23` 已过、行仍 `🟠`）＋ **`fal HappyWan`（`12/31 23:59 PT` / 北京 `1/1 15:59`，距今 `2` 天，由 A 桶移入）** ＋ `OpenAI Skydive` 假期促销（`1/3`，距今 `4` 天）＋ `Anthropic` 假期用量翻倍（`1/4 08:00` 北京，距今 `5` 天）。**`12/31` 距今 `1` 天。**
- **【C】已结束：`@@C@@` 条（`114` 期 `9`，`@@D_C@@`）** —— `Qoder MiniMax M4`、`电信星辰 MaaS`、`Cognition Devin` 试用档、`MiniMax H3-Image` 旧版仍在；**本期 C 桶无进出**。
- **【D】无截止日：`@@D@@` 条（`114` 期 `233`，`@@D_D@@`）** —— `4.2` 补入 `0` 行（`80 → 80`）；无旧名归并。
- **【E】窗口外（>14 天）：`@@E@@` 条（`114` 期 `2`，`@@D_E@@`）** —— `腾讯混元` `Hy4.1 flash` · `WorkBuddy` 限时免费（`1/31`，距今 `32` 天）＋ `火山引擎` `Seedance 2.6 flash` 限时 `8` 折（`1/14`，距今 `15` 天）。
  **对账：`A@@A@@ + B@@B@@ + C@@C@@ + D@@D@@ + E@@E@@ = @@TOTAL@@`。** ✅ **`CSV` 按 `115` 表体重建，`@@TOTAL@@` 条与表体一致**；**`@@TOTAL@@ = 4.1 的 76 + 4.2 的 80 + 总账并入的 142`**；**`298 → @@TOTAL@@`（`4.1` 补入 `0`、`4.2` 补入 `0`，无删行）**。

**② 色标与状态双口径（按 `CSV` 实算，共 `@@TOTAL@@`）**：

- **色标（状态列行首）**：🟢`@@GREEN@@`（`114` 期实取 `223`，`@@GDIFF_P1@@`）/ 🟡`@@YELLOW@@` / ⚠`@@WARN@@` / 🟠`@@ORANGE@@` / ⚪`@@WHITE@@` / 🔴`@@RED@@` / 空`@@EMPTY@@` ＝ **`@@TOTAL@@`**
- **`classify()`（状态列语义）**：`live @@LIVE@@`（`114` 期实取 `222`，`@@LDIF_P1@@`）/ `pending @@PENDING@@` / `unclear @@UNCLEAR@@` / `switch @@SWITCH@@` / `over @@OVER@@` / `crit @@CRIT@@` ＝ **`@@TOTAL@@`**

**本期净变化：`0` 状态改档、`0` 色标改档（`4.2` 全部 80 行状态列色标与 `114` 期同值；`4.1` 无色标变动）；`0` 归档 / `0` 改期 / `0` 补入 / `0` 移出。**

**⚠️ `🟢` 与 `live` 差 `@@GDIFF@@`，第 `27` 期仍在 —— 结构性差额，不是错误。** 差额出在 `OpenCode DeepSeek V4.1 Flash` 那一行（状态列同时含「口径」与「存疑」，`classify()` 先命中 `unclear`，色标却是 `🟢`）。**处置：差额每期实跑、不当常数、不追改历史。**

**③ 逐行 diff（按行名对齐）**：

- **`4.1` 共 `76` 行（`76 → 76`，补入 `0` 行）**：**实质改写 `@@S41_SUB@@` 行**；**仅换数字 `@@S41_NUM@@` 行**（天数 `±1`、期数推进等）；**一字未动 `@@S41_SAME@@` 行**。**口径：带小时的短语保留上期小时位，只进天数**（第九章已知限制第 `11` 条）。
- **`4.2` 共 `80` 行（`80 → 80`，补入 `0` 行）**：**实质改写 `@@S42_SUB@@` 行**；**仅换数字 `@@S42_NUM@@` 行**；**一字未动 `@@S42_SAME@@` 行**。
- **`0` 归档 / `0` 改期 / `0` 补入 / `0` 移出**：**`4.1` `76 → 76`、`4.2` `80 → 80` → 总账 `222 → 222`、`CSV` `298 → 298`**。`OpenRouter` 免费档行读数 `491/17/14/18`（`114` 期 `491/17/14/18`）。

**④ `116` 期强制动作（`12` 条）**

1. **`491` 持平第 `2` 期**：全量是否再动、进 / 出各几条；`expiration_date 22` 是否随 `2026-12-30` / `12-31` 到期摘（`sonnet-4.5` 新增 `2027-03-30` 是否保留）；`:free 14` 与零价 `18` 是否仍逐条不变；`ling-3.2-flash` `expiration_date 2027-01-04` 是否到期摘；`or_free*.json` 切片字节 `28,405` 是否续变（集合为准）。
2. **`1214` 分时价第 `1` 期**：`6` 段 `overrides` 是否生效 / 改价、基础价 `$0.15` / `$0.60` / `$0.003` 是否站稳；`1214:batch` `$0.05` / `$0.15` / `$0` 是否再动、上限 `384,000` 是否保留；`qwen4-35b-a3b` `$0.06` / `$0.36`、`tencent/hy4-flash` `$0.05` / `$0.2` / `$0.003` 是否续涨；`glm-5.2` / `glm-5.3` 双杀后是否回补；`gemma-4-31b-it` 涨后是否回落。
3. **`AIHOT` `55` / `¥752` / `33`**：三项是否继续同涨；`Offer` 进 `1` 出 `0` 后 `12/31` 到期卡（`微信小程序` / `七牛云` / `腾讯云 TokenHub` / `ScaleDown`）是否开始撤；核实日 `12/30` `42` 张是否整批转 `12/31`、未随批 `13` 张是否转；首页 `309,746` 是否续涨；`腾讯云 TokenHub` 卡是否被改写为官方页口径（`YT-Video-HumanActor` / `50 积分`）。
4. **`freellm.net` 四格全平第 `1` 期**：`492/251/31/426` 是否被打破、`Providers 31` 是否变；页内 `7.2k` / `508.9B /wk` / `5.3B` 是否续增；`Compare 492+` 与 `Last updated` 是否推进；与 `OpenRouter` 一手免费池方向是否一致（只作方向证据）。
5. **`HF` `27` 单位 `−18,397` 后**：下载是否反弹；`Qwen4 +17,987` / `MiniCPM5-GGUF +14,703` / `Qwen4-FP8 +12,638` / `MiniCPM5 +12,512` 是否续涨；`Ternary −66,037` / `Inkling-2-Mini −18,173` 是否续跌；`likes +275` 的 `14` 涨是否延续。
6. **`Qwen4` `GGUF` `155,392,154`**：是否继续逼近 `160M`；`unsloth` `48,935,010` 与倍数 `81.47×`、官方主仓 `600,651`；进 / 出 `27` / `27`、`common_delta 4,165,401` 是否再变。
7. **`Dory2.0-4B` 第 `10` 期**：四仓 `189,220` / `1,249` 是否续涨、`NVFP4-GGUF` `558` / `6` 是否起量；`?author=nvidia` 点赞滞后 `1`/`35`/`9`/`13` 是否追平；`OpenRouter` 是否出现 `id`。
8. **`GLM-5.4` 第 `8` 天 / `Hy4.1 flash` 第 `9` 天**：`GLM-5.4` 三仓 `51,887` / `1,621` 走势、`?author=zai` `1,317` 是否追上 `1,372`；`Hy4.1 flash` 两仓 `14,028` / `768`、`?author=tencent` `682` 是否追上 `705`、`WorkBuddy` 限免官方页是否出现。
9. **`Ling-3.3-flash` 第 `6` 期 / `Muse Glimmer` / `EmbeddingGemma` / `NemoChonk`**：`Ling-3.3` `5,308` / `607` 与 `lastModified 12/29 14:01Z` 是否再动、`DT-OCR-1.0` `924` / `27` 是否起量；`Muse Glimmer` `99,263` / `2,444` 与同族 `GGUF` `2,316,663`；`EmbeddingGemma` `2,804` / `502`；`NemoChonk Nano` `57,587` / `3,201`、`Flash` `13,604` / `1,170`。
10. **`fal` 新版 / `Runway` / `Runware` / `OpenCode` / `Qoder`**：`fal` 新表 `Starter 5` / `Standard 15` / `Pro 100` / `Max 250` 是否守、`Dec 31 23:59 PT` 过后是否撤（第 `10` 天）；`Runway` 第一份 `pricing` 是否仍 `1,510,550` 完整、`pricing2` 是否守住 `1,510,550` 同 `md5`、`runway_news` 是否恢复；`Runware` `873,647` 与 `endsAt` `7` 条是否再变；`OpenCode` `136,479` 是否变；`Qoder` 到期第 `18` 天是否摘页。
11. **`Skydive` / `Anthropic` / 火山 / `sf_models`**：`Skydive` 第 `13` 天（距今 `3` 天）；`Anthropic` 假期第 `9` 天（距今 `4` 天）；`Seedance 2.6 flash` `8` 折第 `9` 天（个人 `1/14` 距今 `14` 天、企业 `1/31`）；火山新增 `Kimi-K3.2-Flash` 条目是否保留；`sf_models` 旧 Key `2027 年 1 月 1 日 0 点失效` 是否按期、`volcengine` 页时间戳是否再推进。
12. **恢复 / 归零与长期缺口**：`gblog_ai` `475,085`、`deepmind_blog` `190,067` 是否守住；`aa_home` / `cognition_blog` / `runway_news` / `windsurf_pricing` 是否恢复；`0` 字节文件 `19` 个 / `21` 行重数；`lmarena` 第 `47` 期 / `grok` 第 `35` 期；`autoclaw_index` `72,494` 是否续同长。

---

"""
