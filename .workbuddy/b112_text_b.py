# -*- coding: utf-8 -*-
"""112 期正文后部：CH5 / CH6 / CH7 / CH8 / CH9 / FOOT。"""

CH5 = """## 五、本期纠错清单（对 111 期）

1. **`111` 期第八章第 ② 条把端点分组数写错：写「`or` `19` / `hf` `81` / 站点 `138`」，实为 `or` `21` / `hf` `81` / 站点 `136`。** 回查 `tmp_111_s/list.txt` 与 `tmp_112_s/list.txt`（两份清单逐行相同、`238` 行 = `236` 唯一 + `mistral_news.html` / `xai_news.html` 各重复 `1` 行）：`free_models_json.json`（`openrouter.ai/api/v1/models?max_price=0&q=%3Afree`）与 `openrouter_prompt0.json`（`?prompt_price=0`）两条是 `openrouter.ai` 端点，被误记入站点侧。**处置：`112` 期第八章写 `or` `21` / `hf` `81` / 站点 `136`（合计 `238`）；分组一律按 URL 主机名现算、不沿用上期数字。**
2. **`111` 期 `4.1` 第 `1` 行（`Qoder`）的天数比同期第二章少 `1` 天，两处自相矛盾。** `4.1` 行写「已过 `12` 天 `18` 小时 `7` 分」，同期的第二章第 `6` 节写「到期 `13` 天 `18` 小时 `7` 分」。按收口 `12/13 00:00` 对 `12/26 20:50` 实算为 `13` 天 `20` 小时 `50` 分；按本报「带小时短语保留上期小时位、只进天数」口径应为 `13` 天 `18` 小时 `7` 分。**处置：`112` 期 `4.1` 第 `1` 行与第二章第 `6` 节统一写 `14` 天 `18` 小时 `7` 分（到期第 `14` 天）；`4.1` 与正文同源天数改行前先互查。**
3. **`111` 期脚注 ② 的行号写错：写「`4.2` 第 `38` 行 `Google Antigravity` 个人免费档」，实际在第 `39` 行。** 回查 `111` 期 `4.2` 表：第 `38` 行是 `AMD Radeon Token Factory` 公共免费模型 `API`，第 `39` 行才是 `Google Antigravity` 个人免费档。**处置：`112` 期脚注 ② 写「`4.2` 第 `39` 行」（本期该行由 `🟡` 改回 `🟢`）；行号一律按表内 `1`-based 序号数、不凭记忆。**
4. **`111` 期第二章第 `1` 节与第七章写「`微信小程序`、`七牛云` 两张是仅有的未随整批转向 `12/26` 的卡」，与同段逐卡核实日矛盾。** 同段自己列的核实日分布是 `12/26` `46` 张、`12/24` `2`、`12/9` `2`、`12/16` / `12/23` / `12/3` / `12/11` / `12/5` / `3/31` / `12/25` 各 `1` —— **未随批的共 `11` 张**（`46 + 11 = 57`），`微信小程序`（`12/23`）与 `七牛云`（`12/25`）只是其中两张。**处置：`112` 期写「未随整批转向 `12/27` 的是 `11` 张」并逐日列出；「仅两张」的说法作废。**

---

"""

CH6 = """## 六、避坑提示（本期补入 4 条：479–482）

- **`479` `HTTP 200` 不等于有内容：`200` 空体（`0` 字节）按 `0` 字节记，和半截一样不进词频。** 本期 `glm54.html` 返回 **`200` 但 `0` 字节**（`111` 期 `239,095` 字节），同批 `zhipu_models.html` 同一时期从 `239,095` 缩到 `57,344`、`zhipu_news` / `zhipu_bigmodel` 停在 `6,231` —— 同域三页三种状态；`runway_pricing2.html` 则仍是 `1,394,689` 字节未到 `</html>` 的半截（而第一份 `1,510,266` 完整）。**判据：① 每次落盘先看「状态码 + 字节 + 是否闭合 `</html>`」三件套；② `200` + `0` 字节归入 `0` 字节清单、不写「可读」；③ 半截份照作废（接避坑 `468` / `475`）；④ 同域不同路径分别记，不拿 A 页恢复替 B 页结论（接避坑 `477`）。**
- **`480` `:tee` 批量进出不改免费池，但会把 `is_open_weight` 与主行比价一起带走。** 本期 `OpenRouter` 全量 `491 → 496`（进 `7` / 出 `2`），**`7` 进 `2` 出全是 `:tee`**、主行零进出；`:tee` `22 → 27`、`is_open_weight 194 → 200`（进 `7` 全 `true`、出 `2` 中 `~moonshotai/kimi-latest:tee` 为 `false`，`194 + 7 − 1 = 200`），`alias 30 → 29`；同时 `tencent/hy4.1-flash:tee` 三项各 `+300.0%`（`$0.15/$0.60/$0.015 → $0.60/$2.40/$0.06`），与主行价差 `4.3× → 17.1×`。**判据：① 先按 `:free` / `:batch` / `:tee` / `~` 拆池再数（接避坑 `464` / `476`）；② 免费池只看 `:free` 与零价两组集合的 `in` / `out`（本期两 `diff` 均空）；③ `:tee` 价不能替主行报价，`:tee` 增量不算模型增量。**
- **`481` `pricing` 与 `top_provider` 同日变动时，要把「价」和「上下文 / 输出上限」一起写，别把缩水说成同质降价。** 本期 `meta/muse-glimmer-1.5` 输入 `$0.30 → $0.29`（`−3.3%`）、缓存 `−2.5%`，同时 `top_provider.context_length 1,048,576 → 262,144`、`max_completion_tokens 943,718 → 65,536`；`z-ai/glm-5.1` 输入 `+101.9%` / 输出 `+104.2%` 同时 `context 200,000 → 202,752`、`max_completion 128,000 → 65,535`；`gemma-4-31b-it:tee` 三项 `−1%` 同时 `context 262,144 → 131,072`、`is_moderated True → False`。**判据：① `pricing` 变动行先写数字，再把 `context_length` / `max_completion_tokens` / `is_moderated` 另列（接避坑 `459`）；② 「降价」必须同句写清上限有没有动；③ 别名行与主行同变时只算一条（本期 `~moonshotai/kimi-pro-latest:tee` = `kimi-k3.1-pro:tee`）。**
- **`482` `?author=` / `?search=` 列表与详情「有时追平、有时冻结在上期」：正文用详情，列表只做「在/不在」。** 本期 `Dory2.0-4B` 三仓 `?author=nvidia` **追平详情**（`122,439`/`425`、`3,214`/`64`、`7,023`/`280`，上期 `27,402`/`32` 差消失）；但 `Muse-Glimmer-1.5-30B` 主仓详情 `83,905`/`2,107`、`?author=meta-models` `74,938`/`2,064`、`?search=…-GGUF` `74,938`/`2,085`（三处三值，下载数冻结在 `111` 期详情值）；`Hy4.1-flash` 详情 `6,320`/`432` vs `?author=tencent` `4,769`/`424`；`GLM-5.4` 详情 `14,124`/`1,004` vs `?author=zai` `11,852`/`997` vs `?search=GLM-5.4` `11,852`/`978`；`Qwen4-35B-A3B` 详情 `567,520`/`11,900` vs `?author=Qwen` `552,260`/`11,875`；`Ling-3.3-flash` 详情 `2,934`/`405` vs `?author=inclusionAI` `1,283`/`381`。**判据：① 正文主值取详情，差值与接口名同句写出（接避坑 `478`）；② 列表下载数等于上期详情值 = 列表滞后，不写成「下降」；③ 同一接口换 `limit` 也会给不同 `likes`，注明是哪一次取数；④ 倍数只用同口径分子分母（本期 `GGUF ÷ 主仓` 用详情 `1,864,719 ÷ 83,905 ≈ 22.22×`）。**

---

"""

CH7 = """## 七、按任务选型速查（延续 111 期 · 本期改 `22` 行）

| 你想要 | 选这个 | 本期变化 | 边界 |
| --- | --- | --- | --- |
| **零成本调 API、要免费池** | `OpenRouter` `:free` 池 | **`14` 条逐条不变（`zero diff` / `free diff` 均空）；全量 `491 → 496`（进 `7` / 出 `2` 全 `:tee`）；五格 `17/14/18/94/27` 仅 `:tee` `22 → 27`** | **`max_price=0 17` 含 `lyria` 三条；`prompt=0 18` 还含 `openrouter/free`；`:tee` 与主行不相加；主行零进出** |
| **想用混元新 Flash、要免费额度** | `腾讯混元 Hy4.1 flash` · `WorkBuddy` | **限时免费至 `2027-01-31`（媒体转述；按 `12/27` 距今 `35` 天）；第 `4` 天** | **产品内限免、不是 API 免费；未取到 `WorkBuddy` 官方页；媒体口径** |
| **想调 `Hy4.1 flash` API** | `openrouter.ai` 的 `tencent/hy4.1-flash` / `:tee` | **主行 `$0.035` / `$0.1405` / `$0.0015` 未动；`:tee` 三项各 `+300.0%`（`$0.60` / `$2.40` / `$0.06`）、与主行价差 `17.1×`** | **`:tee` 是可信执行环境变体、不与主行相加；`hy4-flash` 同价未下架** |
| **便宜调 DeepSeek 新 Flash** | `openrouter.ai` 的 `1214` / `1214:batch` / `1017` | **`1214` 主行 `$0.02` / `$0.10` / `$0.018` 未动；`1214:batch` 输入 `−23.1%` / 输出 `−23.8%`；`1017` 输入 `−11.1%` / 输出 `+20.0%` / 缓存 `+344.0%`；`1017:tee` 输入 `+42.9%` / 缓存 `+185.7%`** | **`14` 行里 `1` 行别名 → 独立 `13` 条；`1017:tee` `max_completion` 调回 `943,718`** |
| **30B 开源多模态、单卡本地跑** | `meta-models/Muse-Glimmer-1.5-30B` | **`83,905`（`+8,967`）/ `2,107` 赞（`+135`，详情）；同族 `8` 仓 `2,269,467`、`GGUF ÷ 主仓 ≈ 22.22×`；`OpenRouter` 输入 `$0.30 → $0.29`** | **`Apache-2.0`；列表 `74,938`/`2,064` 与 `?search` `2,085` 均滞后；`top_provider` 上下文降到 `262,144`** |
| **新开源、要 `:free` 同日可调** | `prime-intellect/intellect-4` / `:free` | **`4,590`（`+472`）/ `310` 赞（`+30`）；`INTELLECT-4-BF16` `840`（`+101`）/ `9`（`+3`）；`:free` `$0`/`$0` 不变** | **`MIT`；`:free` 仍在池；`lastModified 12/24 13:24Z` 未变** |
| **半导体 IC 设计 agent** | `nex-agi/Nex-IC` | **`675`（`+50`）/ `12` 赞（`+1`）；`$0.60`/`$2.40`、`262K` 不变；同族 `Nex-IC-Flash` `282`（`+17`）/ `10`（`0`）** | **`MIT`；约 `749B`；`Nex-IC-Flash` 为 `license: other`** |
| **NVIDIA 新 MoE 开源** | `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` | **`22,136`（`+1,534`）/ `1,183` 赞（`+79`）；`40` 文件（`0`）、`lastModified 12/23 22:19Z` 未变** | **`openmdw-1.1` 须读原文；本抓次 `OpenRouter` `496` 条仍无 id；列表 `1,183` 与详情同值** |
| **NVIDIA 4B 级小模型** | `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B` | **第 `5` 期：`GGUF` `122,439`/`425`、`NVFP4` `3,214`/`64`、`BF16` `7,023`/`280`；合计 `132,676`/`769`（`+41,161`/`+125`）** | **`license: other`；`?author=nvidia` 列表本期逐项追平详情（上期差 `27,402`/`32` 消失）；`OpenRouter` 无 id** |
| **要便宜的开源 `:free` 国产档** | `z-ai/glm-5.3:free` | **仍在 `:free 14` 池内，`$0`/`$0`、`1M` / `943,718`；主线 `z-ai/glm-5.4` `$1.4`/`$4.4`、`1M` 本期未动** | **随时可摘；目录字段能加能删、不入 `4.1`（避坑 `469`）** |
| **监控平台侧价格 / 字段变动** | `OpenRouter` 全量 `pricing` | **`14` 行变动（数字 `13` 行 ＋ 仅字段 `1` 行；`1` 行别名 → 独立 `13` 条）；`14` 处非价格字段；`is_open_weight 194 → 200`、`alias 30 → 29`** | **数字 / 仅字段 / 别名分列；`hy4.1-flash:tee` `+300.0%`、`glm-5.1` `+101.9%`、`kimi-k3.1-pro:tee` `−32.5%`** |
| **一键跑 `Qwen4`（`4-bit`）** | `unsloth/Qwen4-35B-A3B-GGUF` | **`46,486,217`（`+1,069,930`）/ `4,899` 赞（`+68`）；`GGUF` 合计 `146,885,480`（`+2,294,504`、进 `13` / 出 `13`）；`81.91×`** | **`limit=200` 是下界；`200` 条集合 `common +4,091,446`；`unsloth` 倍数由 `82.24×` 微降** |
| **搬官方权重、要可审计** | `Qwen/Qwen4-35B-A3B` | **`567,520`（`+15,260`）/ `11,900` 赞（`+131`）；`-FP8` `531,937`（`+8,778`）/ `1,156`（`+2`）** | **`downloads` 近 `30` 天口径；主仓 `likes` 详情 `11,900` vs `?author=Qwen` 列表 `11,875`、`downloads` 列表 `552,260` 滞后** |
| **医疗影像/文本离线检索** | `google/embeddinggemma-biomed` | **第 `10` 天 `2,565`（`+104`）/ `454` 赞（`+28`）；`GGUF` 仓 `4,118`（`+113`）；三仓续涨** | **`HAI-DEF Terms`（`license: other`）；分数官方自报；三仓点赞 `+28`/`0`/`0`** |
| **最强国产旗舰、但只能调 API** | **MiniMax `M4`** | **第 `23` 天官方仓仍无；第三方 `5` 仓 `6,806`（`+746`）/ `6` 赞（`0`）** | **第三方仓是社区蒸馏；`www.minimaxi.com/pricing` 同字节同 `md5`、`clientVersion 0.0.4616` 未变** |
| **要一个 `$0` 的浏览器 agent 额度** | `Google Antigravity` 个人免费档 | **`/pricing` 由 `0` 恢复 `200`（`294,885`、`md5 ada31642`）：`$0/month`、`Models included` `2` 个（`Gemini Helium` + `Gemini Hydrogen`）；`ag_home` `227,860`（`+9,955`）** | **状态由 `🟡` 改回 `🟢`；Pro `$19.99`、Ultra `From $99.99`；周配额仍只写 `Baseline agent quota refreshed weekly`、无数字（第 `34` 期）** |
| **要一个「替你在电脑上点」的免费时长** | `OpenAI Skydive` 假期促销 | **`ChatGPT Plus`（EEA / 英国 / 瑞士除外）或 `Business` 标准席每周 `60` 分钟 `Default` 速度免费，到 `2027-01-02 10:00 PT`（第 `8` 天条款未改、距今 `7` 天）** | **自动灰度、无需报名；`macOS 26+` / Windows；帮助页 `Updated: 2 days ago`、促销页 `7 days ago` 只改相对时间** |
| **写代码、要平台内免费模型** | `OpenCode` `-free` 池 | **`10` 个唯一 `id` 不变；页 `135,702`（同字节、`md5` 同值 `f071490f`）** | **`limited time` 无结束日；`hy4-flash-free` 展示名维持 `Hy4.1 flash Free`** |
| **国内免费额度、要一页看全** | `AIHOT` Token 羊毛 | **`57` 项（`0`）/ `¥808`（`0`）/ 页 `196,757`（`+1,910`）；描述新增「其中 `36` 项能通过 API 调用」；`Offer` `0` 进 `0` 出；核实日 `12/27` `46` 张（字符串 `47`）** | **折算自报、不配平；未随批 `11` 张（`微信小程序` `12/23`、`七牛云` `12/25` 在列）；`12/31` 六张到期卡距今 `4` 天** |
| **视频/图像分发层促销** | `Runway` / `Runware` | **`Runway` 第一份恢复完整 `1,510,266`（`promoBanners` `1` 数组 `3` 条）、第二份 `1,394,689` 仍半截 → 作废；`runway_news` 再归零；`Runware` `880,105`（同字节、`md5` 变，仅动态时间戳）、`462 priced models`、`pruna` `17`** | **半截不进计数（避坑 `468` / `475` / `479`）；`Kling 4.0` 促销与 `Black Friday` 均已过期、`44%` 命中是 CSS** |
| **阿里 HappyWan 免费段** | `fal.ai/happy-wan` | **`2` 段第 `20` 次复核仍在；`250` 段领取日 `12/21` 已过第 `6` 天（文案未撤）；页 `533,543`（`+30`、可见文本集合 diff 为空）** | **`5` 折不是免费；仅 `480p`；额度不结转** |
| **查一次性限时表 / 已过期清单** | 本期 `4.1`（`76` 行） | **`Qoder` 到期第 `14` 天（`.com` `305,085` / `.cn` `295,881`、`md5` 变）；`12/31` 距今 `4` 天；`Skydive` `1/3` 距今 `7` 天；`Hy4.1 flash` · `WorkBuddy` 限免 `1/31` 距今 `35` 天** | **带小时短语保留上期小时位、只进天数；`Devin pricing 404` 第 `17` 期；`fal` 领取日 `12/21` 已过仍在 `4.1`** |

---

"""

CH8 = """## 八、本期信源体系更新

**① 本期主抓（窗口 `12/26 20:50 → 12/27 22:15`）：** `openrouter.ai/api/v1/models` 全量 `496` ＋ 四切片（`?max_price=0` 同抓次取三次，`md5` 同值）＋ `q=ling-` / `q=glm-5.4` / `q=qwen4` / `q=minimax-m4` / `q=glm-5.3` / `q=muse-ember` / `q=particle` / `q=deepseek-v4.1-flash` / `q=qwen3.8-27b` / `q=kimi-k3` 等单查；`hf-mirror.com` 的 `27` 单位详情 ＋ `inclusionAI/Ling-3.3-flash` 详情 `ling33.json` ＋ `?author=inclusionAI`（`20`）＋ `zai-org/GLM-5.4` / `-BF16` / `-FP8` 详情 ＋ `?author=zai`（`30`）、`?search=GLM-5.4`（`30`）＋ `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-{GGUF,NVFP4,BF16}` 三仓详情 ＋ `tencent/Hy4.1-flash` / `-INT4` 详情 ＋ `?author=` 列表（`qwen` `40`、`tencent` `25`、`nvidia` `25`、`baidu` `43`、`tmlab` `12`、`meta-models` `14`、`deepseek` `15` / `30`、`minimax` `20` / `24`、`zai` `30`、`mistralai` `25`、`primeintellect` `30`、`nex-agi` `21`、`moonshot` `15`、`google` `25`、`perplexity` `15`）＋ `?search=Qwen4-35B-A3B-GGUF&limit=200`；`aihot.news/free-tokens`（`196,757`）＋ 首页（`232,207`）；`freellm.net`（`147,365`）；`runway.com/pricing`（`1,510,266` 完整 ＋ `1,394,689` 半截）＋ `runway.com/news`（`0`，再归零）；`runware.ai/pricing`（`880,105`）；`fal.ai/happy-wan`（`533,543`）；`opencode.ai/docs/zen`（`135,702`）；`docs.qoder.com/zh/events/minimax-m4-discount` / `docs.qoder.cn/events/minimax-m4-discount`（`305,085` / `295,881`）；`antigravity.google/pricing`（`294,885`，本期恢复）＋ `antigravity.google/`（`227,860`）；`openai.com/index/introducing-gpt-6-3-astra/`（`584,047`）＋ `openai.com/pricing`（`864,700`）；`docs.devin.ai/desktop/models`（`746,611`）；`autoclaw.zhipuai.cn/blog/news`（`72,494`）；`www.minimaxi.com/pricing`（`289,188`）；`deepseek.com` 价目（`29,632`）；`OpenAI` `Skydive` 产品页（`431,235`）＋ 帮助中心（`115,805`）＋ `promo`（`75,581`）；`anthropic.com/pricing`（`1,490,893`）＋ `anthropic.com/news/claude-opus-5-6`（`554,476`）＋ 新闻列表（`349,867`）；`moonshot.html`（`367,871`）＋ `kimi.com` 博客列表（`292,818`）＋ 首页（`79,787`）；`volcengine.html` / `volcengine_free.html`（均 `1,997,550`，`md5` 不同）；`bailian_models`（`150,147`）、`hf_papers`（`678,255`）、`gh_trending`（`554,328`）、`deepmind_blog`（`29,864`，本期恢复）；`IT之家` / `量子位`（`qbitai` `67,482`）等媒体索引页。

**② 端点清单：** 本期 **`238` 个端点**（与 `111` 期同一份清单，**无新增、无删除**）；按 URL 分组：`or` `21` / `hf` `81` / 站点 `136`；`238` 行 ＝ `236` 个唯一文件名 ＋ `mistral_news.html` / `xai_news.html` 各重复 `1` 行（`111` 期把 `free_models_json.json`、`openrouter_prompt0.json` 误记入站点侧，本期纠错，见第五章第 `1` 条）。

**③ 本期 `000` / 缺口（`22` 个 `0` 字节文件 / `24` 行，全在站点侧；`HF` `81` 端点全 `200`、`or` `21` 端点全 `200`）：** `aa_home`、`aihot_vx`、`cognition_blog`、`gblog_ai`、`glm54`（`200` 空体）、`grok_pricing`、`hn_front`、`leiphone`、`lmarena`、`meta_ai_blog`、`meta_blog`、`mistral_news`（`×2`）、`mistral_news2`、`openai_chatgpt_pricing`（`301`）、`papers_hf`、`perplexity_blog`、`runway_news`、`runway_news2`、`runway_news3`、`windsurf_pricing`、`windsurf_pricing2`、`xai_news`（`×2`）＝ `000` `20` 文件 / `22` 行 ＋ `301` `1` 文件 / `1` 行 ＋ `200` `1` 文件 / `1` 行（`glm54.html`）。**本期恢复 `200` 四个**：`ag_home`（`0 → 227,860`）、`ag_pricing`（`0 → 294,885`）、`deepmind_blog`（`0 → 29,864`）、`openai_pricing`（首跑 `000`、重试 `864,700`）；**本期新归零四个**：`aa_home`（`925,596 → 0`）、`glm54`（`239,095 → 0`，`200` 空体）、`leiphone`（`3,976 → 0`）、`runway_news`（`1,026,927 → 0`）；`devin_pricing` / `devin_changelog` 仍 `404`。**长期缺口**：`lmarena`（第 `43` 期）、`grok.com/pricing`（第 `31` 期）。

**④ `404` / `403` / `412` / `301`：** `404` ＝ `autoclaw_m11w5`–`m11w9`（各 `19,028` 字节）、`devin_changelog`（`581,948`）、`devin_pricing`（`504,315`）、`gh_touchanything`（`132`）、`ithome_ai`（`2,192`）、`qoder_events`（`118,851`）；`403` ＝ `geekpark`（`110`）、`ms_ai_blog`（`5,210`）、`producthunt_ai`（`5,279`）；`412` ＝ `caict`（`2,483`）；`301` ＝ `openai_chatgpt_pricing`（`0` 字节）。

**⑤ 新信源抽样（用户 `T0–T4` 清单）：** 本期未扩大抽样，沿用 `098` 的 `27` 个抽样结论（`11` 个 `200`、`16` 个 `000`/`403`/`404`）；`aihot.news` 主站可读；本期新读的页面：`inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1` 等 `4` 个新仓（仅 `?author=` 列表）、`zai-org/GLM-5.4` 三仓详情与 `?author=zai` / `?search=GLM-5.4`、`nvidia` `Dory2.0-4B` 三仓详情、`tencent` `Hy4.1-flash` 两仓详情、`antigravity.google/pricing`（恢复）、`runway.com/pricing`（第一份恢复）、`deepmind_blog`（恢复）。

---

"""

CH9 = """## 九、来源与核查说明

**本期一手来源（按引用顺序）**：`openrouter.ai/api/v1/models`（全量 `496` 与 `max_price=0` / `:free` / `:batch` / `:tee` 子集，`id` 已落盘，`max_price=0` 同抓次取三次 `md5` 同值）；`hf-mirror.com/api/models/` 的 `27` 个跟踪单位与 `inclusionAI/Ling-3.3-flash`、`zai-org/GLM-5.4`（含 `-BF16` / `-FP8`）、`nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-{GGUF,NVFP4,BF16}`、`tencent/Hy4.1-flash` 与 `-INT4`、`meta-models/Muse-Glimmer-1.5-30B`、`Qwen/Qwen4-35B-A3B` 与 `-FP8`、`nvidia/Qwen4-35B-A3B-NVFP4`、`PrimeIntellect/INTELLECT-4` 与 `-BF16`、`nex-agi/Nex-IC` 与 `-Flash`、`nvidia/Nemotron-Labs-Cascade-3-30B-A3B`、`mistralai/NemoChonk-Nano-95B-A7B-Preview` 与 `-Flash-422B-A24B-Preview`、`google/embeddinggemma-biomed` 三仓、`deepseek-ai/DeepSeek-V4.1-Flash-1214`、`perplexity-ai/hydra-1-flash`、`PHANES-AI/TouchAnything-v2` 与 `TouchWAM-Pretrain`、`tencent/LIVoice-Simul-4B`、`XingChen-AGI/Xing-VL2.0-Decision-20261215`、`PhaiModelLab/Phai-M1`、`meituan-longcat/LongCat-2.5` 与 `-2.0`、`thinkingmachines/Inkling-2-Mini-Base`、`Amazon-FMR/Ergo` 系、`baidu/Unlimited-SVG`、`LumineResearch/Lumine2`、`inclusionAI/Ming-Image-0.2-Design`，以及 `?author=` 列表与 `?search=Qwen4-35B-A3B-GGUF&limit=200`；`aihot.news/free-tokens`（`196,757`）＋ 首页（`232,207`）；`freellm.net`（`147,365`）；`runway.com/pricing`（`1,510,266` 完整 / `1,394,689` 半截）＋ `runway.com/news`（`0`）；`runware.ai/pricing`（`880,105`）；`fal.ai/happy-wan`（`533,543`）；`opencode.ai/docs/zen`（`135,702`）；`docs.qoder.com/zh/events/minimax-m4-discount` / `docs.qoder.cn/events/minimax-m4-discount`（`305,085` / `295,881`）；`antigravity.google/pricing`（`294,885`）＋ `antigravity.google/`（`227,860`）；`openai.com/index/introducing-gpt-6-3-astra/`（`584,047`）＋ `openai.com/pricing`（`864,700`）；`docs.devin.ai/desktop/models`（`746,611`）；`autoclaw.zhipuai.cn/blog/news`（`72,494`）；`www.minimaxi.com/pricing`（`289,188`）；`deepseek.com` 价目（`29,632`）；`OpenAI` `Skydive` 产品页（`431,235`）＋ 帮助中心（`115,805`）＋ `promo`（`75,581`）；`anthropic.com/pricing`（`1,490,893`）＋ `anthropic.com/news/claude-opus-5-6`（`554,476`）＋ 新闻列表（`349,867`）；`volcengine.com` 方舟模型列表双份（均 `1,997,550`）；`moonshot.html`（`367,871`）＋ `kimi.com` 博客列表（`292,818`）；`deepmind_blog`（`29,864`）；`hf_papers`（`678,255`）；`gh_trending`（`554,328`）。

**二手/聚合来源（已标注）**：`AIHOT`（羊毛页、首页，只作线索与转引）；`freellm.net`（第三方名录）；`IT之家` / `量子位` / `TechCrunch` / `The Verge` 等媒体索引（只作线索）；`WorkBuddy` 限免与 `Hy4.1 flash` 规格仍为 `IT之家` `12/24` 两条转述（媒体口径、未见官方页）；`Ling-Harness` 与 `OpenAI math 仓库 BSD 猜想`仅是 `AIHOT` 首页转述（未取 GitHub 一手）；外部检索到的第三方讨论**未落盘、未直抓，本期不据此改写一手数字**。

**核查纪律**：① 每个数字都来自当次抓取的原文，**不做跨期相加、不做跨名单相减**；② `HF` 读数来自镜像（`huggingface.co` 本机 `000`，本期 `81` 端点全 `200`）；③ `downloads` 为近 `30` 天口径、**可负增长、可整批刷新、首日 `0` 不代表没人要**；④ 聚合器**只作方向证据，不作官方口径**；⑤ **页字节一律 `wc -c`、同抓次配对**；⑥ **「公告日」「仓的 `createdAt`」「上架日」三件事分开写**；⑦ **没取到的页写「未复核」，不写「没变化」**；⑧ **半截响应整次作废**（避坑 `468` / `475`）；⑨ **`200` 空体按 `0` 字节记**（避坑 `479`）；⑩ **`pricing` 字典变动先拆「数字变动 / 仅删字段」；非价格字段再单列；`~` 别名与主行分列计数**（避坑 `459` / `481`）；⑪ **平台价与官方价分列**；⑫ **开源权重与免费 API 分四层核**；⑬ **同字节看 `md5`，同 `md5` 才写逐字节未变；`md5` 变要看差在哪（动态头 vs 正文）**；⑭ **`?author=` 列表与详情冲突以详情为准，并把接口名写出来**（`107` 期纠错第 `3` 条、避坑 `478` / `482`）；⑮ **免费池每期做集合 `in` / `out`**（避坑 `463`）；⑯ **`:batch` / `:tee` / `:free` / `~` 先归一化到主线再数模型**（避坑 `464` / `476` / `480`）；⑰ **同抓次两次字节不同 → 只写「第几份读到」**（避坑 `467` / `472`）；⑱ **`expiration_date` 能加能删、不当截止日、不反推移除原因**（避坑 `469` / `471`）；⑲ **权威仓 / API 目录 / 下游平台三处分开写、不互证「免费」**（避坑 `473`）；⑳ **同一域名逐路径记状态码与字节，首页恢复不等于定价页可读**（避坑 `477`）。

**已知限制**：① `Hy4.1 flash` 的 `WorkBuddy` 限免仍只读到 `IT之家` `12/24` 两条转述，**未取到 `WorkBuddy` 官方页**；② `HF` 两仓 `license: other` → `tencent-hy-license` 未读 `LICENSE` 原文；③ `Runway` 第二份 `pricing` 仍半截（`1,394,689`），**只据第一份完整件写横幅**；④ `antigravity.google/pricing` 本期恢复 `200`，但**文内配额数字仍没有**（只有 `Baseline agent quota refreshed weekly`），第 `34` 期；⑤ `Ling-3.3-flash` 只有仓元数据（`71` 文件 / `564.47B`），**未读模型卡正文**；`Uni-Merge` 四个新仓只读到列表行、**未取单仓详情**；⑥ `GLM-5.4` 的 `license: other` 未读 `LICENSE` 原文、`quantization_config.modules_to_not_convert` `893` 项未逐项核；⑦ `Muse-Glimmer-1.5-30B` 详情 `83,905`/`2,107` vs 列表 `74,938`/`2,064`、`?search` `2,085`，以详情为准；⑧ `Hy4.1-flash` / `GLM-5.4` / `Qwen4` / `Ling-3.3-flash` 的列表下载数冻结在上期详情值，正文只作滞后证据；⑨ `Devin` `pricing` / `changelog` 均 `404`，仍不可作条款依据；⑩ `meta-models/Muse-Ember` 仓取不到（`[]`），但 `OpenRouter` `meta/muse-ember` / `-1.1` 仍在目录，**两处不一致本期未解释**；⑪ 带小时的倒计时**保留上期小时位、只进天数**，不足一天的部分未逐行重算；⑫ `Skydive` 两页 `Updated` 相对时间为渲染值、未作条款证据；⑬ `zhipu_models` / `glm54` 同源两页状态不一致（`57,344` vs `0`、`200` 空体），**未进一步核对 `docs.bigmodel.cn` 路径**；⑭ `huggingface.co` 本机仍 `000`、`HF` 全部走 `hf-mirror.com`。

---

"""

FOOT = """### ④ 本期第四章脚注

**① 三态分布（按 `CSV` 逐行实算；`CSV` 本期已重跑，`@@TOTAL@@` 条与表体一致）**：

- **【A】已过期但状态仍非收口态：`@@A@@` 条（`111` 期 `45`，`@@D_A@@`）** —— 桶内最老的仍是 `腾讯老混元` 停服（`09-30`，**已过 `88` 天**，`Q04` 连续第 `82` 期未决）；`豆包工作 30 天订阅`（`10-17`，已过 `71` 天）、`腾讯智能体平台元器`（`10-29`，已过 `59` 天）；`fal HappyWan` 领取日 `12/21` 已过、行仍 `🟢` 生效中（页未撤、文案未改）；最年轻的仍是 `杭州全城 Coding`（`12-09`，已过 `18` 天）。**本期 A 桶无进出。**
- **【B】14 天内到期：`@@B@@` 条（`111` 期 `9`，`@@D_B@@`）** —— 六条 `12/31`（`Gemini 3.8 Flash`、`Moonshot K2`、`腾讯云 TokenHub`、`微信小程序`、`Hy4 flash` 工作台限免、`七牛云 Conatus`）＋ `Runway` 企业版（`12/31` `Sign by 12/31`，距今 `4` 天；`promoBanners` 第一条 `expiresAt 2026-12-23` 已过、行仍 `🟠`）＋ `OpenAI Skydive` 假期促销（`1/3`，距今 `7` 天）＋ `Anthropic` 假期用量翻倍（`1/4 08:00` 北京，距今 `8` 天）。**`12/31` 距今 `4` 天。**
- **【C】已结束：`@@C@@` 条（`111` 期 `9`，`@@D_C@@`）** —— `Qoder MiniMax M4`、`电信星辰 MaaS`、`Cognition Devin` 试用档、`MiniMax H3-Image` 旧版仍在；**本期 C 桶无进出**。
- **【D】无截止日：`@@D@@` 条（`111` 期 `233`，`@@D_D@@`）** —— `4.2` 补入 `0` 行（`80 → 80`）；无旧名归并。
- **【E】窗口外（>14 天）：`@@E@@` 条（`111` 期 `2`，`@@D_E@@`）** —— `腾讯混元` `Hy4.1 flash` · `WorkBuddy` 限时免费（`1/31`，距今 `35` 天）＋ `火山引擎` `Seedance 2.6 flash` 限时 `8` 折（`1/14`，距今 `18` 天）。
  **对账：`A@@A@@ + B@@B@@ + C@@C@@ + D@@D@@ + E@@E@@ = @@TOTAL@@`。** ✅ **`CSV` 按 `112` 表体重建，`@@TOTAL@@` 条与表体一致**；**`@@TOTAL@@ = 4.1 的 76 + 4.2 的 80 + 总账并入的 142`**；**`298 → @@TOTAL@@`（`4.1` 补入 `0`、`4.2` 补入 `0`，无删行）**。

**② 色标与状态双口径（按 `CSV` 实算，共 `@@TOTAL@@`）**：

- **色标（状态列行首）**：🟢`@@GREEN@@`（`111` 期 `222`，`@@GDIFF_P1@@`）/ 🟡`@@YELLOW@@` / ⚠`@@WARN@@` / 🟠`@@ORANGE@@` / ⚪`@@WHITE@@` / 🔴`@@RED@@` / 空`@@EMPTY@@` ＝ **`@@TOTAL@@`**
- **`classify()`（状态列语义）**：`live @@LIVE@@`（`111` 期 `221`，`@@LDIF_P1@@`）/ `pending @@PENDING@@` / `unclear @@UNCLEAR@@` / `switch @@SWITCH@@` / `over @@OVER@@` / `crit @@CRIT@@` ＝ **`@@TOTAL@@`**

**本期净变化：`live +1`、`🟢 +1`、`🟡 −1`（`4.2` 第 `39` 行 `Google Antigravity` 个人免费档由 `🟡` 改回 `🟢`：`/pricing` 恢复 `200`、免费档 `$0/month` 与 `2` 个模型复核成立）；其余状态与色标全部不动。`0` 归档 / `0` 改期 / `0` 补入 / `0` 移出。**

**⚠️ `🟢` 与 `live` 差 `@@GDIFF@@`，第 `25` 期仍在 —— 结构性差额，不是错误。** 差额出在 `OpenCode DeepSeek V4.1 Flash` 那一行（状态列同时含「口径」与「存疑」，`classify()` 先命中 `unclear`，色标却是 `🟢`）。**处置：差额每期实跑、不当常数、不追改历史。**

**③ 逐行 diff（按行名对齐）**：

- **`4.1` 共 `76` 行（`76 → 76`，补入 `0` 行）**：**实质改写 `@@S41_SUB@@` 行**；**仅换数字 `@@S41_NUM@@` 行**（天数 `±1`、期数推进等）；**一字未动 `@@S41_SAME@@` 行**。**口径：带小时的短语保留上期小时位，只进天数**（第九章已知限制第 `11` 条）。
- **`4.2` 共 `80` 行（`80 → 80`，补入 `0` 行）**：**实质改写 `@@S42_SUB@@` 行**；**仅换数字 `@@S42_NUM@@` 行**；**一字未动 `@@S42_SAME@@` 行**。
- **`0` 归档 / `0` 改期 / `0` 补入 / `0` 移出**：**`4.1` `76 → 76`、`4.2` `80 → 80` → 总账 `222 → 222`、`CSV` `298 → 298`**。`OpenRouter` 免费档行读数 `496/17/14/18`（`111` 期 `491/17/14/18`）。

**④ `113` 期强制动作（`12` 条）**

1. **`496` 第 `1` 期**：全量是否再动、进 / 出各几条；`:tee` 是否续增（`27 → ?`）、是否又成批上/下；`hy4.1-flash:tee` 三项 `+300.0%`（`$0.60` / `$2.40` / `$0.06`、与主行 `17.1×`）是否站稳或再调；`kimi-k3.2-flash` 的 `:batch` / `:tee` 是否出现、`is_open_weight` 是否仍 `false`、`hf_id` 是否补上；五格（`17`/`14`/`18`/`94`/`27`）是否仍只 `:tee` 动；`:free 14` 与零价 `18` 是否仍逐条不变；`inkling` 同门六条是否仍在。
2. **同抓次 `14` 行变动第 `1` 期**：`ergo-1.0:tee` 三项 `+88.2%`~`+91.0%` 是否续涨；`glm-5.1` `$1.95` / `$6.20` / `$0.312` 与 `glm-5.1:tee` 是否并轨；`kimi-k3.1-pro:tee` 与 `~kimi-pro-latest:tee` `−32.5%` 是否改回；`qwen3.8-27b` 输入 `$0.04` / 输出 `$2.30` 是否续动；`gemma-3-27b-it` 新增缓存 `$0.04` 是否保留；`1017` 三项与 `1017:tee` 是否续动；`1214:batch` 降价是否延续；`muse-glimmer-1.5` `$0.29` 与 `top_provider` 上下文 `262,144` 是否守住；`mistral-large-2512` 缓存是否补回。
3. **`:tee` 批量变动第 `1` 期**：进 `7` 出 `2` 后 `:tee` `27` 条是否稳定；`moonshotai/kimi-k3:tee` 与 `~kimi-latest:tee` 出池后 `kimi-k3` 主行是否受影响；`is_open_weight 200` 是否回落、`alias 29` 是否续降。
4. **`HF` 回补第 `16` 期**：`27` 单位 `+11,811` 后方向；`MiniCPM5-GGUF` `+32,776`、`Qwen4-35B-A3B` `+15,260` 是否续涨；`Ternary` `−47,664` 是否续跌；`Hy4` 全族 `53,384`（`−651`）、`Hy4-flash` 点赞 `627`（`+1`）是否续涨；`ERNIE` Preview 点赞 `−2` 与 Base `−1` 是否续跌；`likes` 三跌是否扩大。
5. **`Qwen4` 的 `GGUF`**：`146,885,480` 是否续涨；`unsloth` `46,486,217` 是否续涨、倍数 `81.91×`；`200` 条集合是否仍 `13` 进 `13` 出；主仓 `567,520` / `-FP8` `531,937` 是否续涨；主仓 `likes` 详情 `11,900` vs 列表 `11,875` / 下载 `552,260` 的差是否收敛；`soyaakinohara` 回榜后是否再出。
6. **`GLM-5.4` 第 `4` 期**：主仓 `14,124` / `1,004`、`BF16` `18,256` / `102`、`FP8` `6,383` / `23` 走势；`?author=zai` `30` 条、`?search=GLM-5.4` `30` 条（社区 `27` 条）是否再降；社区首位 `AtomicChat/…Uncensored-GSQ-RCO-GGUF` `37,926` / `199` 是否续涨；`OpenRouter` 是否仍 `$1.4` / `$4.4`。
7. **`Dory2.0-4B` 第 `6` 期**：详情 `122,439`/`425`、`3,214`/`64`、`7,023`/`280` 是否动；`?author=nvidia` 列表追平后是否又滞后；`OpenRouter` 是否出现 `id`。
8. **`Hy4.1 flash` 第 `5` 天**：`6,320` / `432` 与 `3,908` / `46` 是否续涨；`?author=tencent` 列表 `4,769` / `3,444` 是否追上详情；`:tee` `+300.0%` 后是否带量；`WorkBuddy` 限免官方页是否出现；`OpenCode` 展示名是否再改。
9. **`AIHOT` `57` / `¥808` 第 `3` 期**：`57` / `¥808` 是否再变；描述新增的「`36` 项能通过 API 调用」是否续增；`Offer` 是否再有进出；核实日是否停在 `12/27` 或整批转 `12/28`；`12/31` 六张到期卡是否开始撤；未随批 `11` 张是否转；首页 `232,207` 是否回升。
10. **`freellm.net` `527/265/31/454`**：`Models Tracked` `−3` 与 `Free & Online` `+2` 的方向；`Providers 31` 是否破；页 `147,365` 是否续变。
11. **`Runway` / `Runware` / `fal` / `OpenCode` / `Qoder`**：`Runway` 第二份 `pricing` 是否恢复完整（`1,394,689` 是否变）、第一份 `1,510,266` 是否保持完整、`promoBanners` `3` 条是否变化（企业版 `expiresAt 12/23` 已过是否摘、Kling 4.0 已过 `26` 天是否摘）、`runway_news` 是否再恢复；`Runware` `462` 是否再涨、`880,105` 是否变；`fal` `12/21` 已过第 `7` 天、`2` 段第 `21` 次复核、页 `533,543` 是否摘页；`OpenCode` `135,702` 同字节同 `md5` 是否打破、`10` 个 `id` 是否仍不变；`Qoder` 到期第 `15` 天是否摘页。
12. **`Antigravity` / `Astra` / `Devin` / `MiniMax` / `AutoClaw` / `Skydive` / 火山 + 长期缺口**：`/pricing` 恢复后是否续保 `200`、免费档 2 模型是否改；`Astra` 第 `17` 天 `Free` 是否出现；`Devin` `746,611` 与 `pricing 404` 第 `18` 期；`MiniMax M4` 第 `24` 天、第三方 `6,806` 是否再涨、`clientVersion` 是否再升；`AutoClaw` `M11W8` 第 `14` 天 / `M11W9` 第 `12` 天；`Skydive` 第 `9` 天；`Seedance 2.6 flash` `8` 折第 `5` 天（个人 `1/14` 距今 `17` 天）；`glm54.html` 是否恢复非空、`zhipu_models` 是否稳住 `57,344`；`aa_home` 与 `runway_news` 归零是否恢复；长期缺口 `lmarena`（第 `44` 期）/ `grok`（第 `32` 期）/ `0` 字节文件 `22` 个重数。

---

"""
