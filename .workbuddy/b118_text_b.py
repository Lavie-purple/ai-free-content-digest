# -*- coding: utf-8 -*-
"""118 期正文后部：CH5 / CH6 / CH7 / CH8 / CH9 / FOOT。"""

CH5 = """## 五、本期纠错清单（对 117 期）

1. **`117` 期第一章第 `5` 节写 `Hy4.1 flash` 两仓合计「`+1,725` / `+8`」，与 `4.2` 第 `79` 行「`+1,729` / `+8`」不一致。** 回查 `117` 期同抓次：`tencent/Hy4.1-flash` `12,120`（上期 `10,681`、`+1,439`）、`-INT4` `5,671`（上期 `5,381`、`+290`），`1,439 + 290 = 1,729`，`4.2` 为准、第一章是笔误。**处置：`118` 期第一章第 `5` 节与 `CH3` 第 `2` 节统一按 `1,111 = 943 + 168` 实算（`13,063 − 12,120`、`5,839 − 5,671`）；「`A → B`（`±N`）」差值一律当场复算。**
2. **`117` 期 `4.1` 第 `58` 行 `AutoClaw 2.2.0` 升级礼状态列仍写「生效中（第 `1` 天）」，该句自 `064` 期起连续 `54` 期未推进。** 回查 `064`–`117` 各期同一行均为「生效中（第 `1` 天）」，而这条是 `10/26` 新增的升级礼（领取后 `7` 天内有效、相对日期、官方未给结束日），站点页本期也未再取到活动页。**处置：`118` 期改为「登记项 · `10/26` 新增，本期未再取到活动页，不推断是否仍可领」，不再写「生效中（第 1 天）」；长驻行的相对日状态不得原样沿用，每期过一遍。**
3. **`117` 期第七章写 `qwen/qwen4-35b-a3b`（OpenRouter）「维持 `$0.02` / `$0.15`、`context 500,000`」，上下文实为 `1,048,576`。** 回查 `117` 期同抓次 `or_all.json` 该条 `context_length` 即 `1,048,576`、`top_provider.max_completion_tokens 65,536`（`118` 期同值、本期不在变动表），与 `500,000` 不符。**处置：`118` 期 `CH7` 改回 `context 1,048,576`；上下文 / 上限类字段一律直接从当次 `or_all.json` 读，不凭记忆。**（价格 `$0.02` / `$0.15` 与 `is_open_weight true` 无碍。）

---

"""

CH6 = """## 六、避坑提示（本期补入 4 条：503–506）

- **`503` 全量字段计数「净变」先拆「新进行自带属性」与「存量行改档」两栏，别把净增归给新行、也别把净减写成新增缺失。** 本期 `OpenRouter` 全量 `is_open_weight 200 → 201`（`+1` 来自新进 `river/river-1-base`，另一条新进 `solar-mini4` 非开源权重），而 `is_moderated 144 → 143`（`−1`）**与新进无关**（两条新进均 `top_provider.is_moderated false`），净减来自存量三行：`meta/muse-ember-1.1` 与 `mistralai/mistral-large-2512` 各 `True → False`、`qwen/qwen3-coder-30b-a3b-instruct` `False → True`（`−2 + 1 = −1`）。**判据：① 每个全量计数先算「新进行贡献」；② 剩余差额回查存量行 `is_moderated` / `is_open_weight` / `context_length` 逐项 diff；③ 写「新增带动」还是「存量改档」要落到具体 `id`**（接避坑 `460` / `499`）。
- **`504` 带 `:free` / `:tee` / `:batch` 后缀的模型要分主行看价 —— 主行调价不等于免费池或全系调价。** 本期 `google/gemma-4-26b-a4b-it`（输入 `−27.7%` / 输出 `−45.5%`）与 `google/gemma-4-31b-it`（输入 `+40.7%` / 输出 `+42.9%`）两条主行在 `pricing` 变动表，同族 `google/gemma-4-26b-a4b-it:free` / `google/gemma-4-31b-it:free` 仍 `$0` / `$0`（`zero 18` 与 `:free 14` 逐条不变），`:tee` 变体（`$0.032` / `$0.117`、`$0.095` / `$0.29`）也不在变动表；另 `117` 期 Gemini Flash 六行（含 `:batch`）翻倍价本期站稳、不在表内。**判据：① `pricing` 变动行先看 `id` 是否带后缀；② `:free` 行单独回看是否仍 `$0`；③ 结论写「主行调价、免费池不动」，不写「Gemma 全系涨价」**（接避坑 `464` / `476` / `480`）。
- **`505` 同域两份页字节数只差 `1` 且互换时，写「同内容换文件」，不写内容增量。** 本期 `runware_pricing.html` `876,697 → 876,698`（`+1`）、`runware_pricing2.html` `876,698 → 876,697`（`−1`），`md5` 也互换（`d2276ba6` / `630df1a6`），两份去标签可见文本同为 `11,605` 字符、**零 diff**；同批 `runway_pricing` 与 `runway_pricing2` 两份 `1,510,550`、`md5` 同为 `d3901db9`（第二份由半截恢复）。**判据：① 同域两份先做可见文本 diff，文本零 diff 就只写文件层变化；② 两份同长同 `md5` 写「两份一致」；③ 半截恢复的份要与完整份比对后再写「互校一致」**（接避坑 `493` / `501`）。
- **`506` 聚合层 `Offer` 同一发布方、同 `validThrough` 的「旧名出 + 新名进」是改名同卡，不是下架 + 上新。** 本期 `AIHOT` `Offer` `in 1` / `out 2`：`out` 的「`腾讯云开发 · 微信小程序成长计划三期可单领 14 亿视频 Token（14 亿 Token）`」与 `in` 的「`…三期送 14 亿视频 Token（仅限企业主体）（14 亿 Token）`」同发布方、同 `validThrough 2027-06-30T15:59:00Z`、页内更新日志 `2027-01-02 12:44 · 领取条件更新`，卡面加「仅限企业主体小程序」—— 净 `0`、门槛抬高；真下架的只有 `Sybil`（`validThrough 2027-01-01T17:00:00Z` 到期）一条，所以总项数 `49 → 48` 是 `−1` 而不是 `−2`。**判据：① `Offer` diff 先按「同发布方 + 同 `validThrough`」配对；② 读页内更新日志确认是「条件更新」还是「新上」；③ 结论写「改名同卡 + 条件收紧」与「到期下架」两笔，不合并成「下架 2 条」**（接避坑 `483` / `502`）。

---

"""

CH7 = """## 七、按任务选型速查（延续 117 期 · 本期改 `26` 行）

| 你想要 | 选这个 | 本期变化 | 边界 |
| --- | --- | --- | --- |
| **零成本调 API、要免费池** | `OpenRouter` `:free` 池 | **全量 `489 → 491`（进 `2` / 出 `0` / 留 `489`）；`IN = river/river-1-base`（`$0.5` / `$2.5`、`1,048,576`、`is_open_weight true`）与 `upstage/solar-mini4`（`$0.05` / `$0.2`、`524,288`）；`:free 14` 与零价 `18` 逐条不变（`zero diff` / `free diff` 均空）；五格 `17/14/18/92/28` 全平** | **`max_price=0 17` 含 `lyria` 三条；`prompt=0 18` 还含 `openrouter/free`；`:tee` 与主行不相加；`expiration_date 24` 持平、`alias 29`、`is_open_weight 201`、`is_moderated 143`** |
| **想用混元新 Flash、要免费额度** | `腾讯混元 Hy4.1 flash` · `WorkBuddy` | **限免至 `2027-01-31`（媒体口径；按 `1/2` 口径距今 `29` 天）；第 `11` 天；两仓 `13,063` / `795` 与 `5,839` / `68`（合计 `18,902` / `863`，`+1,111` / `+32`）** | **产品内限免、不是 API 免费；未取到 `WorkBuddy` 官方页；`IT之家` `12/24` 两稿为唯一口径** |
| **想调 `Hy4.1 flash` API** | `openrouter.ai` 的 `tencent/hy4.1-flash` | **本期不在变动表：主行 `$0.035` / `$0.1405` / `$0.0015` 未动；`:tee` 三项仍停在 `$0.60` / `$2.40` / `$0.06`** | **`:tee` 是可信执行环境变体、不与主行相加** |
| **便宜调 DeepSeek 新 Flash** | `openrouter.ai` 的 `1214` / `1214:batch` | **本期不在变动表：`1214` 维持 `$0.15` / `$0.60` / `$0.003` + `6` 段 `overrides`；`1214:batch` 维持 `$0.05` / `$0.15` / `$0`、上限 `384,000`** | **`deepseek/deepseek-v4.1-flash` 是另一条 `id`、本期维持 `$0.13` / `$0.59` / `$0.000000002`；`1214` 带 `expiration_date` 未摘** |
| **要最便宜的开源 Flash API** | `qwen/qwen4-35b-a3b`（OpenRouter） | **本期不在变动表：维持 `$0.02` / `$0.15`、`context 1,048,576`、上限 `65,536`；`:batch` `$0.03` / `$0.18`、`:tee` `$0.029` / `$0.175`** | **上下文 `1,048,576`（`117` 期误写 `500,000` 已纠，见第五章第 `3` 条）；`is_open_weight true`、缓存字段仍无** |
| **用 Gemini Flash 便宜档** | `google/gemini-3.6/3.7/3.8-flash`（含 `:batch`） | **`117` 期翻倍价本期站稳、不在变动表：`3.6` / `3.7` 输入 `$1.5` / 输出 `$7.5`；`3.8` 输入 `$1.65` / 输出 `$8.25`（`:batch` 为其半）** | **`gemma-4-*:free` 不在调价范围；`:tee` 另算** |
| **要便宜的 Gemma 开源小档** | `google/gemma-4-26b-a4b-it` / `gemma-4-31b-it` | **主行一降一升：`26b` 输入 `$0.0455 → $0.032878`（`−27.7%`）/ 输出 `$0.221 → $0.120553`（`−45.5%`）/ 缓存 `−59.5%`；`31b` 输入 `$0.059 → $0.083`（`+40.7%`）/ 输出 `$0.098 → $0.14`（`+42.9%`）/ 缓存 `+44.8%`** | **同族 `:free` 两条仍 `$0`；`:tee` 变体不在变动表（`$0.032` / `$0.117`、`$0.095` / `$0.29`）；两条主行方向相反、别并写** |
| **要降价的开源推理模型** | `openai/gpt-oss-safeguard-20b` | **本期不在变动表：维持 `$0.07` / `$0.2`、上限 `117,964`、`is_moderated true`、缓存字段已无** | **`117` 期三项下调（`−58.8%` / `−44.4%` / 删缓存）本期未回吐、也未续调** |
| **要整数级 Qwen 文本档** | `qwen/qwen3.5-27b` / `qwen/qwen3.6-27b` / `qwen/qwen3-coder-30b-a3b-instruct` | **前两条本期不在变动表；`qwen3-coder-30b-a3b-instruct` 输入 `$0.07 → $0.15` / 输出 `$0.28 → $0.6`（各 `+114.3%`）且 `is_moderated False → True`** | **`qwen3-coder` 是「涨价 + 转审核」同一行；前两条上限 `65,536` / `81,920` 未动** |
| **要 `+150%` / `+100%` 涨价提醒的旧小模型** | `meta-llama/llama-3.1-8b-instruct` | **输入 `$0.02 → $0.05`（`+150.0%`）/ 输出 `$0.04 → $0.08`（`+100.0%`）/ 新增缓存 `$0.025`；上限 `16,384 → 117,964`** | **本期同批涨价：`mistral-5-flash` / `mistral-5-nano` 三项各 `+100.0%`、`qwen3-coder` `+114.3%`；`mistral-large-2512` / `mistral-medium-3-5` 仅补缓存** |
| **30B 开源多模态、单卡本地跑** | `meta-models/Muse-Glimmer-1.5-30B` | **`120,281`（`+4,711`）/ `2,706` 赞（`+89`）；`GGUF` `2,722,444`（`+82,170`）/ `653`；`NVFP4` `50,373`（`+1,550`）/ `604`** | **`Apache-2.0`；`OpenRouter` 本期未动；列表点赞 `2,691` 滞后 `15`、以详情为准** |
| **新开源、要 `:free` 同日可调** | `prime-intellect/intellect-4` / `:free` | **`6,586`（`+281`）/ `413` 赞（`+1`）；`INTELLECT-4-BF16` `1,166`（`+44`）/ `11`（`0`）；`:free` `$0`/`$0` 不变** | **`MIT`；`:free` 仍在 `:free 14` 池；`lastModified 12/24 13:24Z` 未变** |
| **半导体 IC 设计 agent** | `nex-agi/Nex-IC` | **`925`（`+28`）/ `12` 赞（`0`）；`$0.60`/`$2.40` 不变；同族 `Nex-IC-Flash` `338`（`+15`）/ `9`（`0`）** | **`MIT`；约 `749B`；`Nex-IC-Flash` 为 `license: other`** |
| **NVIDIA 新 MoE 开源** | `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` | **`32,667`（`+2,859`）/ `1,496` 赞（`+28`，列表 `1,488` 滞后 `8`）；`OpenRouter` `491` 条仍无 id** | **`openmdw-1.1` 须读原文；`created 12/18 05:31Z`、`40` 文件** |
| **NVIDIA 4B 级小模型** | `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B` | **第 `12` 期：`GGUF 243,592`/`818`、`NVFP4 5,883`/`204`、`BF16 15,447`/`513`、`NVFP4-GGUF` 仅列表 `5,801`/`16`；三仓 `264,922`/`1,535`（`+18,064`/`+99`）、四仓 `270,723`/`1,551`（`+19,801`/`+101`）** | **`license: other`；`NVFP4-GGUF` 详情本抓次未单取；列表 GGUF / BF16 点赞滞后 `21` / `14`** |
| **要便宜的开源 `:free` 国产档** | `z-ai/glm-5.3:free` | **仍在 `:free 14` 池内，`$0`/`$0`；`GLM-5.4` 三仓 `70,575`/`1,763`（第 `10` 天、`+4,552`）；`z-ai/glm-5.4` 主行 `$1.4`/`$4.4` 未动、`:tee` 仍在 `491` 内；同门 `z-ai/glm-5.1` 输入 `−39.0%` / 输出 `−39.7%` / 缓存 `+92.3%`** | **`:tee` 行与主行不相加；`glm-5.1` 调价与 `glm-5.4` 主行是两条 `id`** |
| **监控平台侧价格 / 字段变动** | `OpenRouter` 全量 `pricing` | **`10` 行变动（`7` 行数字、`3` 行仅字段）、`7` 处非价格字段；`gemma-4` 两行一降一升、`mistral-5` 两行各 `+100%`、`qwen3-coder` `+114.3%`、`glm-5.1` 两项 `−39%`；`3` 行新增缓存** | **`is_open_weight 200 → 201`、`is_moderated 144 → 143`（存量三行改档）、`alias 29`、`expiration_date 24` 持平** |
| **一键跑 `Qwen4`（`4-bit`）** | `unsloth/Qwen4-35B-A3B-GGUF` | **`53,237,403`（`+1,064,616`）/ `5,579` 赞（`+99`）；`GGUF` 合计 `173,078,765`（`+3,555,526`、进 `13` / 出 `13` / 留 `187`）；`80.92×`** | **`limit=200` 是下界；留榜 `common_delta 3,945,964`（进 `275,192` / 出 `665,630`）；官方主仓 `657,885`** |
| **搬官方权重、要可审计** | `Qwen/Qwen4-35B-A3B` | **`657,885`（`+17,955`）/ `12,923` 赞（`+198`）；`-FP8` `582,644`（`+6,254`）/ `1,197`（`+4`）** | **`downloads` 近 `30` 天口径；`?author=Qwen` 列表 `12,830` 较详情滞后 `93`，以详情为准** |
| **医疗影像/文本离线检索** | `google/embeddinggemma-biomed` | **第 `17` 天 `3,003`（`+28`）/ `508` 赞（`+2`）；`GGUF` 仓 `4,738`（`+79`）/ `4`（`0`）；`litert-lm` `74`/`4` 未动** | **`HAI-DEF Terms`（`license: other`）；分数官方自报** |
| **最强国产旗舰、但只能调 API** | **MiniMax `M4` / `H3-Image`** | **`MiniMax-M4` 官方仓仍无；`www.minimaxi.com/pricing` `289,188` 同字节、`md5 66f0943c`、文本零 diff、第二版第 `46` 天无日期；`MiniMax-H3-Image` 列表 `1,113,852`（`−61,498`）/ `1,726`（`0`）** | **第三方仓是社区蒸馏；`?author=MiniMaxAI` 仍 `24` 仓；列表下挫不写成「下架」** |
| **要一个 `$0` 的浏览器 agent 额度** | `Google Antigravity` 个人免费档 | **`/pricing` `310,707`（`+331`）、`ag_home` `246,287`（`+331`），可见文本均零 diff（`md5 54b0fd1d` / `a2d2b97d`）** | **Pro `$19.99`、Ultra `From $99.99`；周配额仍无数字（第 `41` 期）** |
| **要一个「替你在电脑上点」的免费时长** | `OpenAI Skydive` 假期促销 | **`ChatGPT Plus`（EEA / 英国 / 瑞士除外）或 `Business` 标准席每周 `60` 分钟 `Default` 速度免费，到 `2027-01-02 10:00 PT`（第 `15` 天、距今 `1` 天）** | **自动灰度、无需报名；帮助页 `15 hours ago`、促销页 `2 days ago` 只差渲染时间词** |
| **写代码、要平台内免费模型** | `OpenCode` `-free` 池 | **`-free` 唯一 id 仍 `11` 条不变；页 `136,672`（`+617`）仅多 `2` 处 `Latest`（导航），付费条目 / 折扣句一字未动** | **`Crux-Alpha Free` 限时试用、禁敏感数据、美国不可用；`Free models` `4` / `limited time` `14` 全平** |
| **国内免费额度、要一页看全** | `AIHOT` Token 羊毛 | **`48` 项（`−1`）/ `¥686`（`0`）/ 页 `184,396`（`−1,887`）/ `27` 项 API（`−1`）；`Offer` 进 `1` 出 `2`（`1` 条同卡改名 + `Sybil` 到期）；核实日 `1/2` `32` 张** | **折算自报、不配平；视频卡改「仅限企业主体」门槛抬高；`Sybil` 已按 `1/2 01:00` 下架；`49 − 2 + 1 = 48`** |
| **视频/图像分发层促销** | `Runway` / `Runware` / `fal` | **`Runway` 两份一致 `1,510,550`、`md5 d3901db9`（第二份由半截恢复）、文本仅年份滚动；`Runware` 两份互换 `1` 字节、文本零 diff、`484 → 483`；`fal` 同字节换 `md5 802429de`、`New Year offer` 未变** | **`fal` 领取 `by Jan 7, 11:59pm PT`（距今 `6` 天）、使用 `by Jan 31`、12 月已领不重复；`Runware` 促销数组 `7` 条 `endsAt` 未变（避坑 `445` / `505`）** |
| **查一次性限时表 / 已过期清单** | 本期 `4.1`（`76` 行） | **`Qoder` 到期 `20` 天 `18` 小时 `7` 分；`Skydive` `1/3` 距今 `1` 天；`Anthropic` `1/4` 距今 `2` 天；`fal` `1/8` 距今 `6` 天；`火山` `1/14` 距今 `12` 天；`Hy4.1 flash` · `WorkBuddy` `1/31` 距今 `29` 天** | **带小时短语保留上期小时位、只进天数；`Devin pricing 404` 第 `24` 期；`volcengine` 本期恢复完整页** |

---

"""

CH8 = """## 八、本期信源体系更新

**① 本期主抓（窗口 `1/1 18:00 → 1/2 18:30`）：** `openrouter.ai/api/v1/models` 全量 `491` ＋ 切片（`?max_price=0`、`:free` / `:batch` / `:tee` 切片、`or_all.json`）＋ 单查（`minimax-m4` / `qwen4` / `tinsel` / `ling-` / `glm-5.3` / `muse-ember` / `particle` / `glm-5.4` / `deepseek-v4.1-flash` / `qwen3.8-27b` / `kimi-k3`）；`hf-mirror.com` 的 `27` 单位详情（全 `200`）＋ `Qwen4` GGUF `limit=200` ＋ `?author=` 列表（`Qwen` `40`、`openbmb`、`MiniMaxAI` `24` / `20`、`baidu` `43`、`tencent` `25`、`nvidia` `25`、`moonshotai` `15`、`deepseek-ai` `15` / `30`、`zai` `30`、`meta-models` `14`、`inclusionAI` `20`、`tmlab` `12`、`google` `25`、`perplexity` `15`、`primeintellect` `30`、`nex-agi` `21`、`amazon`、`mistralai` `25`、`xingchen` `20`、`river`、`phanes` 等）＋ `?search=GLM-5.4`（`30`）＋ `?search=River-1-Base`（`9`）；`aihot.news/free-tokens`（`184,396`）＋ 首页（`301,278`）；`freellm.net`（`153,444`）；`runway.com/pricing` 两份（`1,510,550` / `1,510,550`）＋ `runway.com/news` 三份（`0`）；`runware.ai/pricing` 两份（`876,698` / `876,697`）；`fal.ai/happy-wan`（`314,888`）；`opencode.ai/docs/zen`（`136,672`）；`docs.qoder.com/zh/events/minimax-m4-discount` / `docs.qoder.cn/events/minimax-m4-discount`（`302,085` / `292,881`）；`antigravity.google/pricing`（`310,707`）＋ `antigravity.google/`（`246,287`）；`openai.com/index/introducing-gpt-6-3-astra/`（`583,915`）＋ `openai.com/pricing`（`864,251`）；`docs.devin.ai/desktop/models`（`746,611`）；`windsurf.com/pricing` 两份（`0`）；`autoclaw.zhipuai.cn/blog/news`（`72,494`）；`www.minimaxi.com/pricing`（`289,188`）；`deepseek.com` 价目（`29,632`）；`OpenAI` `Skydive` 三页（`430,569` / `116,039` / `75,562`）；`anthropic.com/pricing`（`1,490,893`）＋ `anthropic.com/news/claude-opus-5-6`（`554,476`）＋ 新闻列表（`349,863`）＋ 工程页（`349,163`）；`moonshot.html`（`368,157`）＋ `kimi.com` 博客列表（`301,775`）＋ 首页（`80,035`）；`volcengine.html`（`1,973,723`，**本期恢复完整**） / `volcengine_free.html`（`1,973,723`，完整）；`sf_models`（`545,223`）、`bailian_models`（`148,885`）、`glm54.html` / `zhipu_models`（`239,286`）、`hf_papers`（`352,017`，回升）、`swebench`（`2,518,149`，恢复）、`gh_trending`（`599,410`）、`gblog_ai`（`475,085`）、`deepmind_blog`（`29,496` gzip）。

**② 端点清单：** 本期 **`248` 个端点**（与 `117` 期**逐行相同**、无新增无删除）；按 URL 分组：`or` `19` / `hf` `90` / 站点 `139`；`248` 行 ＝ `246` 个唯一文件名 ＋ `mistral_news.html` / `xai_news.html` 各重复 `1` 行。**`HF` `90` 端点全 `200`、`or` `19` 端点全 `200`。**

**③ 本期 `000` / 缺口（`19` 个 `0` 字节文件 / `21` 行，全在站点侧）：** `aa_home`、`aihot_vx`、`cognition_blog`、`grok_pricing`、`hn_front`、`lmarena`、`meta_ai_blog`、`meta_blog`、`mistral_news`（`×2`）、`mistral_news2`、`openai_chatgpt_pricing`（`301`）、`papers_hf`、`perplexity_blog`、`runway_news`、`runway_news2`、`runway_news3`、`windsurf_pricing`、`windsurf_pricing2`、`xai_news`（`×2`）＝ `000` `18` 文件 / `20` 行 ＋ `301` `1` 文件 / `1` 行（无 `200` 空体）。**本期零字节清单与 `117` 期逐个相同：无恢复、无新归零。** 载荷类型：`deepmind_blog` 仍 `29,496` gzip（`md5 042f57c8`）；`gblog_ai` `475,085` 同字节换 `md5`。**回升件**：`hf_papers` `194,163 → 352,017`（`117` 期半截回升、仍低于 `116` 期 `675,666`）、`swebench` `97,569 → 2,518,149`（恢复完整）、`volcengine.html` `1,088,948 → 1,973,723`（脱离骨架壳）、`runway_pricing2` `1,016,624 → 1,510,550`（恢复完整）。`leiphone` 为 `404`（`1,289` 字节响应体、非 `0` 字节）；`devin_pricing` / `devin_changelog` 仍 `404`。**长期缺口**：`lmarena`（第 `49` 期）、`grok.com/pricing`（第 `37` 期）。

**④ `404` / `403` / `412` / `301`：** `404` ＝ `autoclaw_m11w5`–`m11w9`（各 `19,028` 字节）、`devin_changelog`（`583,444`）、`devin_pricing`（`505,627`）、`gh_touchanything`（`132`）、`ithome_ai`（`2,192`）、`leiphone`（`1,289`）、`qoder_events`（`117,404`）；`403` ＝ `geekpark`（`110`）、`ms_ai_blog`（`5,210`）、`producthunt_ai`（`5,287`）；`412` ＝ `caict`（`2,522`）；`301` ＝ `openai_chatgpt_pricing`（`0` 字节）。

**⑤ 新信源抽样（用户 `T0–T4` 清单）：** 本期未扩大抽样，沿用 `098` 的 `27` 个抽样结论（`11` 个 `200`、`16` 个 `000`/`403`/`404`）；`aihot.news` 主站可读；本期新读 / 复读的页面：`riverai-org/River-1-Base` 与 `?search=River-1-Base`（`9` 条）、`XingChen-AGI/Xing4.1-Flash` 与 `?author=xingchen` 列表（`20` 仓、新见 `XingASR`）、`inclusionAI/Ling-3.3-flash` 与 `?author=inclusionAI` 列表（`20` 条、新见 `Uni-Merge-Qwen3.8-27B-General-10in1`）、`zai-org/GLM-5.4` 三仓详情 + `?search=GLM-5.4`、`nvidia` `Dory2.0-4B` 三仓详情 + 第四仓列表、`?author=deepseek` 两版（`15` / `30`）、`?author=Qwen`（`40`）、`?author=tencent`（`25`）、`glm54.html` / `zhipu_models`。

---

"""

CH9 = """## 九、来源与核查说明

**本期一手来源（按引用顺序）**：`openrouter.ai/api/v1/models`（全量 `491` 与 `max_price=0` / `:free` / `:batch` / `:tee` 子集，`id` 已落盘）；`hf-mirror.com/api/models/` 的 `27` 个跟踪单位与 `Qwen/Qwen4-35B-A3B` 与 `-FP8`、`openbmb/MiniCPM5-15B-A2.5B` 与 `-GGUF`、`moonshotai/Kimi-K3.1-Pro`、`Amazon-FMR/Ergo` 系（`Ergo` / `-bf16` / `-mxfp8`）、`baidu/Unlimited-SVG`、`LumineResearch/Lumine2`、`tencent/Hy4` / `Hy4-base` / `Hy4-flash` / `Hy4-flash-base` / `Hy4-flash-FP8`、`meituan-longcat/LongCat-2.5` 与 `-2.0`、`baidu/ERNIE-5.5-Flash-Preview` / `-BF16` / `-FP8` / `-Base` / `-Base-BF16`、`inclusionAI/Ming-Image-0.2-Design`、`PhaiModelLab/Phai-M1`、`XingChen-AGI/Xing4.1-Preview` 与 `Xing4.1-Flash`、`thinkingmachines/Inkling-2-Mini` 与 `-Base`、`prism-ml/Ternary-Bonsai-2.5-27B-GGUF`、`zai-org/GLM-5.4`（含 `-BF16` / `-FP8`）、`nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-{GGUF,NVFP4,BF16}`、`nvidia/Amazon-FMR-Ergo-NVFP4`、`nvidia/Qwen4-35B-A3B-NVFP4`、`nvidia/Nemotron-Labs-Cascade-3-30B-A3B`、`tencent/Hy4.1-flash` 与 `-INT4`、`deepseek-ai/DeepSeek-V4.1-Flash-1214`、`meta-models/Muse-Glimmer-1.5-30B`、`PrimeIntellect/INTELLECT-4` 与 `-BF16`、`nex-agi/Nex-IC` 与 `-Flash`、`mistralai/NemoChonk-Nano-95B-A7B-Preview` 与 `-Flash-422B-A24B-Preview`、`google/embeddinggemma-biomed` 三仓、`perplexity-ai/hydra-1-flash`、`PHANES-AI/TouchAnything-v2` 与 `TouchWAM-Pretrain`、`tencent/LIVoice-Simul-4B`、`XingChen-AGI/Xing-VL2.0-Decision-20261215`、`inclusionAI/Ling-3.3-flash`、`riverai-org/River-1-Base`、`?search=River-1-Base`、`?author=xingchen`、`?author=inclusionAI`，以及 `?author=` 列表与 `?search=Qwen4-35B-A3B-GGUF&limit=200` / `?search=GLM-5.4`；`aihot.news/free-tokens`（`184,396`）＋ 首页（`301,278`）；`freellm.net`（`153,444`）；`runway.com/pricing`（`1,510,550` ×2）＋ `runway.com/news`（`0`）；`runware.ai/pricing`（`876,698` / `876,697`）；`fal.ai/happy-wan`（`314,888`）；`opencode.ai/docs/zen`（`136,672`）；`docs.qoder.com/zh/events/minimax-m4-discount` / `docs.qoder.cn/events/minimax-m4-discount`（`302,085` / `292,881`）；`antigravity.google/pricing`（`310,707`）＋ `antigravity.google/`（`246,287`）；`openai.com/index/introducing-gpt-6-3-astra/`（`583,915`）＋ `openai.com/pricing`（`864,251`）；`docs.devin.ai/desktop/models`（`746,611`）；`windsurf.com/pricing`（`0`）；`autoclaw.zhipuai.cn/blog/news`（`72,494`）；`www.minimaxi.com/pricing`（`289,188`）；`deepseek.com` 价目（`29,632`）；`openai.com` `Skydive` 三页（`430,569` / `116,039` / `75,562`）；`anthropic.com/pricing`（`1,490,893`）＋ `anthropic.com/news/claude-opus-5-6`（`554,476`）＋ 新闻列表（`349,863`）＋ 工程页（`349,163`）；`moonshot.html`（`368,157`）＋ `kimi.com` 博客列表（`301,775`）＋ 首页（`80,035`）；`volcengine.html`（`1,973,723`） / `volcengine_free.html`（`1,973,723`）；`sf_models`（`545,223`）、`bailian_models`（`148,885`）、`glm54.html` / `zhipu_models`（`239,286`）、`hf_papers`（`352,017`）、`swebench`（`2,518,149`）、`gh_trending`（`599,410`）、`gblog_ai`（`475,085`）、`deepmind_blog`（`29,496` gzip）；上述页面的 `md5` 与可见文本 diff 均按同抓次配对计算。

**二手/聚合来源（已标注）**：`AIHOT`（羊毛页、首页，只作线索与转引）；`freellm.net`（第三方名录）；`IT之家` / `量子位` / `TechCrunch` / `The Verge` 等媒体索引（只作线索）；`WorkBuddy` 限免与 `Hy4.1 flash` 规格仍为 `IT之家` `12/24` 两条转述（媒体口径、未见官方页）；外部检索到的第三方讨论**未落盘、未直抓，本期不据此改写一手数字**。

**核查纪律**：① 每个数字都来自当次抓取的原文，**不做跨期相加、不做跨名单相减**；② `HF` 读数来自镜像（`huggingface.co` 本机 `000`，本期 `90` 端点一次全 `200`）；③ `downloads` 为近 `30` 天口径、**可负增长、可整批刷新、可整月冻结**；④ 聚合器**只作方向证据，不作官方口径**；⑤ **页字节一律 `wc -c`、同抓次配对**；⑥ **「公告日」「仓的 `createdAt`」「上架日」三件事分开写**；⑦ **没取到的页写「未复核」，不写「没变化」**；⑧ **半截响应整次作废、半截页不作改版依据**（避坑 `468` / `489` / `492` / `501`）；⑨ **`200` 空体按 `0` 字节记**（避坑 `479`）；⑩ **`pricing` 字典变动先拆「数字变动 / 仅增删字段」；非价格字段再单列**（避坑 `459` / `481`）；⑪ **平台价与官方价分列**；⑫ **开源权重与免费 API 分四层核**；⑬ **同字节看 `md5`，同 `md5` 才写逐字节未变；同长换 `md5` 写「换文件」**（避坑 `493`）；⑭ **`?author=` 列表与详情冲突以详情为准，并把接口名写出来**（避坑 `482`）；⑮ **免费池每期做集合 `in` / `out`**（避坑 `463`）；⑯ **`:batch` / `:tee` / `:free` / `~` 先归一化到主线再数模型**（避坑 `464` / `476` / `480`）；⑰ **聚合页总数变化拆「改名同卡 / 改价同卡 / 真实下架 / 换新卡」**（避坑 `483` / `502`）；⑱ **页面变小先看模板行减少、活动撤下、文案改写、还是 JS 骨架壳**（避坑 `485` / `491` / `495` / `496`）；⑲ **同字节 + `md5` 变只写文件换过**（避坑 `484`）；⑳ **权威仓 / API 目录 / 下游平台三处分开写、不互证「免费」**（避坑 `473`）；㉑ **`expiration_date` 新增 / 摘除 / 改期分三栏、与字段计数对账**（避坑 `487` / `499`）；㉒ **gzip 魔数页先解压再判读、不按普通文本计入 diff**（避坑 `488` / `498`）；㉓ **聚合器四格逐项写差值、新增付费模型不进免费池**（避坑 `490`）；㉔ **付费条目删除 / 涨价兑现 / 免费池缩水三件事分开写**（避坑 `500`）；㉕ **`0` 字节 / `404` / `301` 三种状态分开数**（避坑 `494`）；㉖ **每行「已过 / 距今」天数 = 基准日与截止日的日历差，出刊前逐行必检**（接 `113` 期纠错）；㉗ **换期促销连「是否重复给」与「使用截止」一起抄**（避坑 `502`）；㉘ **`-free` 新条目读全描述与免责声明，写清限时 / 敏感数据 / 地区限制**（避坑 `497`）；㉙ **「`A → B`（`±N`）」差值当场脚本复算，不手填**（接 `116` 期第五章第 `1` 条）；㉚ **`license` 顶层为空时补看 `tags` / `cardData` 再下结论**（接 `117` 期第五章第 `1` 条）；㉛ **全量字段计数净变先拆「新进行自带」与「存量行改档」**（避坑 `503`）；㉜ **带 `:free` / `:tee` / `:batch` 后缀的条目要分主行看价**（避坑 `504`）；㉝ **同域两份页只差 `1` 字节且互换时写「同内容换文件」**（避坑 `505`）；㉞ **聚合层「旧名出 + 新名进」同发布方同 `validThrough` 是改名同卡**（避坑 `506`）；㉟ **上下文 / 上限类字段直接读当次 `or_all.json`、不凭记忆**

**已知限制**：① `Hy4.1 flash` 的 `WorkBuddy` 限免仍只读到 `IT之家` `12/24` 两条转述，**未取到 `WorkBuddy` 官方页**；② `volcengine.html` 本期已恢复完整（`1,973,723`），条款以完整页与 `115` 期全文为准，**仍未从浏览器渲染态复核交互部分**；③ `ag_home` 的 `/pricing` 周配额仍只写 `Baseline agent quota refreshed weekly`、无数字（第 `41` 期）；④ `Ling-3.3-flash` 已补看 `tags` / `cardData` 的 `MIT`，但**未读模型卡正文**；⑤ `Dory2.0-4B` 第 `4` 仓 `NVFP4-GGUF` 详情本抓次未单取、`TouchWAM` 等只读到详情 / 列表行、**未读 `README`**；⑥ `GLM-5.4` 的 `license: other` 未读 `LICENSE` 原文；⑦ `?author=` 列表与详情点赞滞后本期多处存在（`zai` 主仓 `1,496` vs `1,506`、`tencent` `794` vs `795`、`deepseek` `5,816` vs `5,836`、`Qwen` `12,830` vs `12,923`、`inclusionAI` `717` vs `749`、`mistralai` `3,383` / `1,246` vs `3,384` / `1,247`、`meta-models` `2,691` vs `2,706`、`nvidia` `797` / `499` vs `818` / `513` 等），正文以详情为准；⑧ `runway_news` / `windsurf_pricing` / `aa_home` / `cognition_blog` 本期仍归零；`hf_papers` 仍低于 `116` 期，均不作内容依据；⑨ `Devin` `pricing` / `changelog` 均 `404`，仍不可作条款依据；⑩ `meta-models/Muse-Ember` 仓仍取不到（`MISSING`）；⑪ 带小时的倒计时**保留上期小时位、只进天数**，不足一天的部分未逐行重算；⑫ `Skydive` / `Anthropic` 两页相对时间 `Updated` 为渲染值、未作条款证据；⑬ `AIHOT` 的折算额逐条未逐一核、核实日按卡片字符串计数；⑭ `huggingface.co` 本机仍 `000`、`HF` 全部走 `hf-mirror.com`；⑮ `deepmind_blog` 为 gzip 载荷，可见文本按解压后计数；⑯ `volcengine.html` 与 `volcengine_free.html` 同长不同 `md5`、只按同源完整件记；`sf_models` 与 `sf_models2` 同长不同 `md5` 亦同。

---

"""

FOOT = """### ④ 本期第四章脚注

**① 三态分布（按 `CSV` 逐行实算；`CSV` 本期已重跑，`@@TOTAL@@` 条与表体一致）**：

- **【A】已过期但状态仍非收口态：`@@A@@` 条（`117` 期 `47`，`@@D_A@@`）** —— 桶内最老的仍是 `腾讯老混元` 停服（`09-30`，**已过 `94` 天**，`Q04` 连续第 `88` 期未决，本期已与 `4.1` 第 `4` 行对齐）；`豆包工作 30 天订阅`（`10-17`，已过 `77` 天）、`腾讯智能体平台元器`（`10-29`，已过 `65` 天）；本期无新入；最年轻的非当日行仍是 `杭州全城 Coding`（`12-09`，已过 `24` 天）。
- **【B】14 天内到期：`@@B@@` 条（`117` 期 `4`，`@@D_B@@`）** —— 仍为 `4` 行：`OpenAI Skydive` 假期促销（`1/3`，距今 `1` 天）、`Anthropic` 假期用量翻倍（`1/4 08:00` 北京，距今 `2` 天）、`fal` `HappyWan`（`1/7 23:59 PT`＝北京 `1/8 15:59`，距今 `6` 天；`New Year offer` 领取期）、`火山引擎` `Seedance 2.6 flash` 限时 `8` 折（`1/14`，距今 `12` 天）。**本期无新入 `B`、无移出 `B`，桶净 `0`。**
- **【C】已结束：`@@C@@` 条（`117` 期 `12`，`@@D_C@@`）** —— `Qoder MiniMax M4`、`电信星辰 MaaS`、`Cognition Devin` 试用档、`MiniMax H3-Image` 旧版、`ERNIE 5.5 Flash Preview`、`AutoClaw` `M11W3` / `M11W4`、`Antigravity` 三个第三方模型 `11/30`、`腾讯混元` `Hy4` / `Hy4 flash` `AMA`、`Gemini 3.8 Flash` 促销价、`腾讯云 TokenHub` 等多条同批、`Hy4 flash` · `WorkBuddy` 限时免费等；**本期无新入、无移出。**
- **【D】无截止日：`@@D@@` 条（`117` 期 `233`，`@@D_D@@`）** —— `4.2` 补入 `0` 行（`80 → 80`）；无旧名归并。
- **【E】窗口外（>14 天）：`@@E@@` 条（`117` 期 `2`，`@@D_E@@`）** —— `腾讯混元` `Hy4.1 flash` · `WorkBuddy` 限时免费（`1/31`，距今 `29` 天）＋ `微信小程序`（`6/30 23:59`，距今 `179` 天，两张「三期」卡）。
  **对账：`A@@A@@ + B@@B@@ + C@@C@@ + D@@D@@ + E@@E@@ = @@TOTAL@@`。** ✅ **`CSV` 按 `118` 表体重建，`@@TOTAL@@` 条与表体一致**；**`@@TOTAL@@ = 4.1 的 76 + 4.2 的 80 + 总账并入的 142`**；**`298 → @@TOTAL@@`（`4.1` 补入 `0`、`4.2` 补入 `0`，无删行）**。

**② 色标与状态双口径（按 `CSV` 实算，共 `@@TOTAL@@`）**：

- **色标（状态列行首）**：🟢`@@GREEN@@`（`117` 期实取 `219`，`@@GDIFF_P1@@`）/ 🟡`@@YELLOW@@` / ⚠`@@WARN@@` / 🟠`@@ORANGE@@` / ⚪`@@WHITE@@` / 🔴`@@RED@@` / 空`@@EMPTY@@` ＝ **`@@TOTAL@@`**
- **`classify()`（状态列语义）**：`live @@LIVE@@`（`117` 期实取 `218`，`@@LDIF_P1@@`）/ `pending @@PENDING@@` / `unclear @@UNCLEAR@@` / `switch @@SWITCH@@` / `over @@OVER@@` / `crit @@CRIT@@` ＝ **`@@TOTAL@@`**

**本期净变化：`0` 处状态改档、`0` 处色标改档（`4.1` 行只推进天数 / 更换读数，`4.2` 行只改读数与数字）；`0` 归档 / `0` 改期 / `0` 补入 / `0` 移出。**

**⚠️ `🟢` 与 `live` 差 `@@GDIFF@@`，第 `30` 期仍在 —— 结构性差额，不是错误。** 差额出在 `OpenCode DeepSeek V4.1 Flash` 那一行（状态列同时含「口径」与「存疑」，`classify()` 先命中 `unclear`，色标却是 `🟢`）。**处置：差额每期实跑、不当常数、不追改历史。**

**③ 逐行 diff（按行名对齐）**：

- **`4.1` 共 `76` 行（`76 → 76`，补入 `0` 行）**：**实质改写 `@@S41_SUB@@` 行**；**仅换数字 `@@S41_NUM@@` 行**（天数 `±1`、期数推进等）；**一字未动 `@@S41_SAME@@` 行**。**口径：带小时的短语保留上期小时位，只进天数**（第九章已知限制第 `11` 条）。
- **`4.2` 共 `80` 行（`80 → 80`，补入 `0` 行）**：**实质改写 `@@S42_SUB@@` 行**；**仅换数字 `@@S42_NUM@@` 行**；**一字未动 `@@S42_SAME@@` 行**。
- **`0` 归档 / `0` 改期 / `0` 补入 / `0` 移出**：**`4.1` `76 → 76`、`4.2` `80 → 80` → 总账 `222 → 222`、`CSV` `298 → 298`**。`OpenRouter` 免费档行读数 `491/17/14/18`（`117` 期 `489/17/14/18`）。

**④ `119` 期强制动作（`12` 条）**

1. **`491` 后是否续增**：`expiration_date 24` 中 `ling-3.2-flash`（`2027-01-04`）是否按期摘除；`claude-opus-4.1`（`1/8`）、`lingsante-3.1-air-vl`（`1/10`）、`gpt-4o-2024-05-13`（`1/13`）、`gpt-4.1-mini` 两条（`1/14`）是否临近；`:free 14` 与零价 `18` 是否仍逐条不变；`:tee 28` 是否再增；`is_open_weight 201`、`is_moderated 143`、`alias 29` 是否再动。
2. **本轮调价后**：`google/gemma-4-26b-a4b-it` 与 `gemma-4-31b-it` 一降一升是否站稳；`llama-3.1-8b` 输入 `+150%`、`mistral-5-flash` / `mistral-5-nano` 各 `+100%`、`qwen3-coder` `+114.3%` 是否回吐或续涨；`z-ai/glm-5.1` 两项 `−39%` 后是否与 `glm-5.4` 主行同价；`3` 行新增缓存是否留；`muse-ember-1.1` / `mistral-large-2512` 转不审核后是否再变。
3. **`AIHOT` `48` / `¥686` / `27`**：微信小程序视频卡「仅限企业主体」改名后是否留、生文卡是否同步改名；`华为云码道` `2027-02-28`、`阿里云百炼学生` `2027-03-31`、`七牛云 Conatus` `2027-01-31` 是否变动；`1/2` `32` 张核实卡下期是否整批转 `1/3`；首页 `301,278` 是否续跌。
4. **`freellm.net` `511/270/32/445`**：新增 `Adaption Labs` 是否留下、`Models` / `Free & Online` / `No Credit Card` 是否续涨、`Providers 32` 是否变；`214 verified via live API` 是否推进；`NVIDIA NIM` 是否再减条目。
5. **`HF` `27` 单位 `−41,928` 后**：下载是否反弹；`Qwen4 +17,955`、`MiniCPM5 +11,600`、`MiniCPM5-GGUF +9,715`、`Qwen4-FP8 +6,254` 是否续涨；`Ternary −57,681` 与 `Unlimited-SVG −13,500` 是否续跌；`River-1-Base` `15` / `454` 是否起量、`?search=River-1-Base` 九条是否扩围。
6. **`Qwen4` `GGUF` `173,078,765`**：是否继续逼近 `175M`；`unsloth` `53,237,403` 与倍数 `80.92×`、官方主仓 `657,885`；进 / 出 `13` / `13`、`common_delta 3,945,964` 是否再变。
7. **`Dory2.0-4B` 第 `13` 期**：三仓 `264,922` / `1,535` 与四仓 `270,723` / `1,551` 是否续涨；第 `4` 仓 `NVFP4-GGUF` `5,801` / `16` 详情是否补取；`?author=nvidia` 点赞滞后是否收窄；`OpenRouter` 是否出现 `id`。
8. **`GLM-5.4` 第 `11` 天 / `Hy4.1 flash` 第 `12` 天**：`GLM-5.4` 三仓 `70,575` / `1,763` 走势、`lastModified` 是否进窗口、`z-ai/glm-5.4:tee` 是否留在 `491`；`Hy4.1 flash` 两仓 `18,902` / `863`、`WorkBuddy` 限免官方页是否出现。
9. **`Ling-3.3-flash` 第 `9` 期 / `Muse Glimmer` / `EmbeddingGemma` / `NemoChonk` / `Xing4.1-Flash`**：`Ling-3.3` `8,451` / `749` 与 `Ling-3.3-flash-dspark` `1,889` / `24` 是否起量；`Muse Glimmer` `120,281` / `2,706` 与 `GGUF 2,722,444`；`EmbeddingGemma` `3,003` / `508`；`NemoChonk Nano` `66,182` / `3,384`、`Flash` `15,606` / `1,247`；`Xing4.1-Flash` `841` / `132` 与 `XingASR` 是否起量。
10. **`fal` / `Runway` / `Runware` / `OpenCode` / `Qoder`**：`fal` 新条款（`Jan 7` 领取、`Jan 31` 使用、不重复给）是否留；`Runway` 第二份恢复后是否两份续同值、`runway_news` 是否恢复；`Runware` 两份是否还互换、`endsAt` 七条是否变；`OpenCode` `-free` `11` 条是否变 `12`；`Qoder` 到期第 `13` 天、四页 `md5` 是否再动。
11. **`Skydive` / `Anthropic` / 火山 / `sf_models`**：`Skydive` 第 `16` 天（`1/3 02:00` 北京到期前最后一天、是否下架）、`Anthropic` 假期第 `12` 天（`1/4 08:00` 北京到期前）、`Seedance 2.6 flash` `8` 折第 `12` 天（个人 `1/14` 距今 `12` 天）；`volcengine.html` 是否守住完整页、`volcengine_free.html` 是否仍同字节；`sf_models` 是否出新公告。
12. **载荷类型 / 恢复 / 归零与长期缺口**：`deepmind_blog` `29,496` gzip 是否再转 HTML（避坑 `498`）；`hf_papers` `352,017` 是否回到 `116` 期 `675,666`；`swebench` `2,518,149` 是否守住；`ag_pricing` / `ag_home` 可见文本零 diff 是否持续、`Antigravity` 周配额第 `42` 期是否仍无数字；`0` 字节文件 `19` 个 / `21` 行重数；`lmarena` 第 `50` 期 / `grok` 第 `38` 期；`autoclaw_index` `72,494` 是否续同长、`md5 1bec256a` 是否续稳。

---

"""
