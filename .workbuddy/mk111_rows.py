# -*- coding: utf-8 -*-
"""由 110 期 4.1/4.2 表体生成 111 期 b111_rows.py。

- 行 = 110 原文逐行替换（EDITS）或整格改写（CELL3）
- 天数/期数推进由 build111.py 全局完成；这里写进替换文本的天/期数字是 110 值，bump 后成 111 终值
- NEW41 = []；NEW42 = []（本期无补入）
"""
import io

WS = "C:/Users/lavie/WorkBuddy/automation-2026-09-14-00-49-15/.workbuddy/"
R41_SRC = WS + "r111_raw41.txt"
R42_SRC = WS + "r111_raw42.txt"
OUT = WS + "b111_rows.py"

EDITS41 = {
    0: [("两版活动页 `304,193` / `294,989` 字节（`+69` / `+66`、`md5` 变、未摘页）",
         "两版活动页 `304,193` / `294,989` 字节（同字节、`md5` 同值 `0c10e041` / `4454ecc7`、未摘页）")],
    1: [("页 `533,474` 字节（`+746`、`md5` 变、可见文本 diff 为空；",
         "页 `533,513` 字节（`+39`、`md5` 变、可见文本 diff 为空；")],
    2: [("页 `746,611` 字节（`+1,951`、`md5` 变）、新增 `GLM-5.4` `6` 处 / `MODEL_PROVIDER_ZAI` `31` 处。 `pricing` 页 `404` 第 `15` 期（`504,309` 字节响应体）。",
         "页 `746,611` 字节（同字节、`md5` 变 `896ad326`）、`GLM-5.4` 仍 `6` 处 / `MODEL_PROVIDER_ZAI` 仍 `31` 处。 `pricing` 页 `404` 第 `15` 期（`504,315` 字节响应体）。")],
    4: [("三仓 `29,200` / `3,720` / `3,834`（合计 `36,754`，`+629`）、`likes` `625` + `29` + `31`（`685`，`0`）—— **`Hy4-flash-base` 涨 `+699`、`Hy4-flash-FP8` 跌 `−70`**；三仓 `lastModified 12/23 12:35–12:38Z` 未动。",
         "三仓 `29,157` / `3,490` / `3,998`（合计 `36,645`，`−109`）、`likes` `626` + `29` + `33`（`688`，`+3`）—— **`Hy4-flash-base` 涨 `+164`、`Hy4-flash-FP8` 跌 `−230`、`Hy4-flash` 跌 `−43`**；三仓 `lastModified 12/23 12:35–12:38Z` 未动。")],
    6: [("三仓 `30,029` / `3,232` / `6,395`（合计 `39,656`，`−818`）、`likes` `415` + `21` + `17`（`453`，`−24`）。",
         "三仓 `29,503` / `2,956` / `6,310`（合计 `38,769`，`−887`）、`likes` `415` + `21` + `17`（`453`，`0`）。"),
        ("`OpenRouter` 全量 `489` 条内 `ERNIE` 只有付费",
         "`OpenRouter` 全量 `491` 条内 `ERNIE` 只有付费")],
    8: [("🟠 **本抓次第二份读到（已过 `24` 天 `10` 小时 `12` 分）。** 两读 `1,318,290` / `1,509,644` 字节（差 `191,354`）、`md5` 变；第一份 `promoBanners` `0` / `Kling 4.0` `0`，第二份 `promoBanners` `1` / `Kling 4.0` `5` / `Kling` `21`、`Kling 4.5` `5` / `Seedance 2.6` `4` 仍在。 同抓次两次抓取字节不同（`1,318,290` / `1,509,644`）、可见 diff 为整站导航改版 → 只写「本抓次未读到」，**不写「活动下架」**（避坑 `467`）。",
         "🟠 **本抓次两份均未读到正文（已过 `24` 天 `10` 小时 `12` 分）。** `pricing` 两读 `1,196,167` / `1,041,312` 字节（差 `154,855`）、`md5 7d0a66c1` / `e0741299`，**两份都未到 `</html>` → 整次作废、不进词频与结论**（避坑 `475`）；同批 `runway_news.html` 由 `000` 恢复 `1,026,927` 字节完整件（`promoBanners` `1` / `Kling 4.0` `5` / `Kling` `16` / `Kling 4.5` `0` / `Seedance 2.6` `0`）；两页不能互证横幅 → 只写「本抓次未读到」，**不写「活动下架」**（避坑 `467`）。")],
    9: [("🟠 **本抓次第二份读到横幅（距原截止 `6` 天）。 第二份 `up to 2 months` `2` 处、`Sign by 12/31` `2` 处、`expiresAt` `2` 条（一条 `2026-12-23T16:10Z` 已过期）；第一份仍 `0`/`0`；页两读 `1,318,290` / `1,509,644`（差 `191,354`）、`md5` 变；同抓次两次不同 → 横幅「第二份读到」、字段已过期—— 三要件口径未变、仍缺两个（`up to` 是上限、`terms` 页此前 `404`）**。",
         "🟠 **本抓次未复核横幅（距原截止 `6` 天）。 `pricing` 两读均半截（`1,196,167` / `1,041,312`、未到 `</html>`），`up to 2 months` / `Sign by 12/31` / `expiresAt` 本期均未取到 → 横幅状态写「未复核」、不写「已撤」；`110` 期第二份读到 `up to 2 months` `2` 处、`Sign by 12/31` `2` 处、`expiresAt` `2` 条（一条 `2026-12-23T16:10Z` 已过期）—— 三要件口径未变、仍缺两个（`up to` 是上限、`terms` 页此前 `404`）**。")],
    52: [("`M11W8` 第 `3` 天 `404`；列表 `72,494` 字节**五期同值**、仍只到 `M11W4`** —— **「连续三周缺席（`11/30`–`12/13`）」成立**；`M11W5` `404` 第 `26` 期。",
          "`M11W8` 第 `11` 天 `404`、`M11W9` 第 `9` 天 `404`；列表 `72,494` 字节**十五期同值**（`md5` 同值 `311eb250`）、仍只到 `M11W4`** —— **`M11W5`–`M11W9` 连续五周 `404`（`11/23`–`12/27`）成立**；`M11W5` `404` 第 `34` 期。")],
    59: [("`/pricing` 连续第 `11` 期 `200`（`344,110` 字节（`0`）、`md5` 变；语义未变）：个人档 `data-tier=freeAndPlus`、`$0/month`、`Models included` `2` 个（`Gemini Helium` + `Gemini Hydrogen`）、`Baseline agent quota refreshed weekly`；`Gemini Helium` `7` 处 / `Gemini Hydrogen` `7` 处 / `Models included` `6` 处；`Will be removed` `0` 处、`Gemini 4 Hydrogen` `0` 命中** —— **三个第三方模型已不在页面**；**`ag_home` 本期 `000`（`0` 字节）**，不能作旁证。",
          "`/pricing` 本期 **`000`（`0` 字节）**、连续 `11` 期 `200` 后首断、无内容可读；`110` 期读数：个人档 `data-tier=freeAndPlus`、`$0/month`、`Models included` `2` 个（`Gemini Helium` + `Gemini Hydrogen`）、`Baseline agent quota refreshed weekly`；`Gemini Helium` `7` 处 / `Gemini Hydrogen` `7` 处 / `Models included` `6` 处；`Will be removed` `0` 处、`Gemini 4 Hydrogen` `0` 命中** —— **三个第三方模型已不在页面**；**`ag_home` 本期恢复 `200`（`217,905` 字节、完整；`Gemini Helium` `2` / `$0/month` `1` / `Models included` `0` / `freeAndPlus` `0`，首页无定价表）**，不能作旁证。")],
    60: [("`/pricing` 本期 `200`（`344,110`、`0`、`md5` 变）、免费档 `2` 个模型（`Gemini Helium` + `Gemini Hydrogen`）；个人档 `$0/month` 与 `Models included` 两行均在，周配额只写 `Baseline agent quota refreshed weekly`；`ag_home` 本期 `000`（`0` 字节）。",
          "`/pricing` 本期 `000`（`0` 字节，连续 `11` 期 `200` 后首断）、上期免费档 `2` 个模型（`Gemini Helium` + `Gemini Hydrogen`）；个人档 `$0/month` 与 `Models included` 两行上期仍在，周配额只写 `Baseline agent quota refreshed weekly`；`ag_home` 本期恢复 `200`（`217,905` 字节、首页无定价表）。")],
    69: [("核实日随全页转向 `12/25`，上期为 `12/24`",
          "核实日 `12/23`（未随全页转向 `12/26`，上期同 `12/23`）")],
    70: [("`AIHOT` `12/25` 页 `57` 项（`0`）/ `¥808`（`−3`），卡册 `57` 张",
          "`AIHOT` `12/26` 页 `57` 项（`0`）/ `¥808`（`0`），卡册 `57` 张"),
         ("`17,102` 下载（`−1,687`）/ `1,285` 赞（`−1`）",
          "`13,598` 下载（`−3,504`）/ `1,285` 赞（`0`）")],
    72: [("帮助页 `115,442`（`−4`、`Updated: yesterday`）、促销页 `75,581`（`0`、`Updated: 5 days ago`），`January 2, 2027` / `one hour each week` / `10 a.m. PT` / `automatically` / `need to sign up` / `60 minutes` 逐项同值；产品页 `430,569`（`−677`）",
          "帮助页 `115,858`（`+416`、`Updated: 19 hours ago`）、促销页 `75,580`（`−1`、`Updated: 6 days ago`），`January 2, 2027` / `one hour each week` / `10 a.m. PT` / `automatically` / `need to sign up` / `60 minutes` 逐项同值；产品页 `430,522`（`−47`）")],
    74: [("页 `1,997,461` 字节（`+967`、`md5` 变，与免费页同字节；`109` 期误写 `1,995,724`，第五章第 `1` 条）",
          "页 `1,997,096` 字节（`−365`、`md5` 变，与免费页同字节）")],
}

EDITS42 = {
    0: [("发布页 `583,913` 字节（`−128`）", "发布页 `583,856` 字节（`−57`）"),
        ("`openai.com/pricing` `864,664` 字节（`−42`，", "`openai.com/pricing` `864,697` 字节（`+33`，")],
    1: [("`TouchAnything-v2` `0` / `6` 赞（`0`）、`TouchWAM-Pretrain` `189`（`+2`）/ `12` 赞（`0`）、`TouchWAM-DexJoCo-VA` `139` / `4`、`TouchWAM-HandsOn` `99` / `2`、`TouchWAM-UniVTAC` `0` / `3`",
         "`TouchAnything-v2` `0` / `6` 赞（`0`）、`TouchWAM-Pretrain` `200`（`+11`）/ `12` 赞（`0`）、`TouchWAM-DexJoCo-VA` `151` / `4`、`TouchWAM-HandsOn` `107` / `2`、`TouchWAM-UniVTAC` `0` / `3`")],
    2: [("`doubao_work` `60,268` 字节、`md5` 变", "`doubao_work` `61,340` 字节（`+1,072`）、`md5` 变")],
    3: [("页 `746,611` 字节（`+1,951`、`md5` 变）", "页 `746,611` 字节（同字节、`md5` 变 `896ad326`）")],
    4: [("三仓 `85,532` / `9,974` / `8,852`（合计 `104,358`，`+3,070`）、`likes` `3,448` + `156` + `46`（`3,650`，`+3`）**。 **回补第 `13` 期三仓续涨（`+2,887` / `+204` / `+123`），`likes` 首次回落 `−1`；另 `nvidia/Amazon-FMR-Ergo-NVFP4`（`870`（`+132`）/ `9` 赞（`0`）、`46` 文件、`632,030,853,888`、`license other`）是量化派生、不计入三仓**",
         "三仓 `89,817` / `10,598` / `9,050`（合计 `109,465`，`+5,107`）、`likes` `3,457` + `157` + `46`（`3,660`，`+10`）**。 **回补第 `13` 期三仓续涨（`+4,285` / `+624` / `+198`），`likes` 三仓齐涨；另 `nvidia/Amazon-FMR-Ergo-NVFP4`（`1,010`（`+140`）/ `10` 赞（`+1`）、`46` 文件、`632,030,853,888`、`license other`）是量化派生、不计入三仓**")],
    8: [("`downloads 65,928`（`+2,049`）/ `likes 3,632`（`−12`）", "`downloads 70,068`（`+4,140`）/ `likes 3,637`（`+5`）")],
    9: [("**十四期同值、`md5` 同值**", "**十五期同值、`md5` 同值 `311eb250`**")],
    15: [("官方 API 目录口径 · `489/17/14/18`", "官方 API 目录口径 · `491/17/14/18`")],
    32: [("本期主仓 `5,571`（`−95`）、`BF16` `3,355`（`−13`）、`likes` `303` + `48`（`351`，`−17`）**。 **主仓连续第 `10` 期下调、`BF16` 本期转跌 `−13`**",
          "本期主仓 `5,400`（`−171`）、`BF16` `3,296`（`−59`）、`likes` `304` + `48`（`352`，`+1`）**。 **主仓连续第 `10` 期下调、`BF16` 续跌 `−59`**")],
    33: [("三仓 `30,029` / `3,232` / `6,395`（合计 `39,656`，`−818`）、`likes` `415` + `21` + `17`（`453`，`−24`）**；`?author=baidu` 仍 `43` 仓。 `Apache-2.0`、主仓 `143` 文件。 **三仓同跌、`likes` 主仓 `−23`、`BF16` `−1`、`FP8` 持平**。",
          "三仓 `29,503` / `2,956` / `6,310`（合计 `38,769`，`−887`）、`likes` `415` + `21` + `17`（`453`，`0`）**；`?author=baidu` 仍 `43` 仓。 `Apache-2.0`、主仓 `143` 文件。 **三仓同跌、`likes` 三仓全平**。")],
    36: [("`57` 项（`0`）/ `¥808`（`−3`）/ 页 `195,098`（`+74`）/ 卡册 `57`**。 **集合比对 `109`/`110` 的 `Offer`：`in` `4`、`out` `4`（`Rime` / `Nace AI` 两卡 / `Zed` 折算标注 `≈¥335→≈¥334`、`≈¥34→≈¥33` 微调，非增减）**；按卡片首日期解析：核实日 `12/25` `42` 张、`12/24` `7`、`12/9` `2`、`12/16` / `12/23` / `12/3` / `12/11` / `12/5` / `3/31` 各 `1`；页内 `12月25日核实` 字符串 `43` 次（差 `1`，第二章第 `1` 节）；**只引页面自报折算，不配平**。",
          "`57` 项（`0`）/ `¥808`（`0`）/ 页 `194,847`（`−251`）/ 卡册 `57`**。 **集合比对 `110`/`111` 的 `Offer`：`in` `0`、`out` `0`（集合逐条一致）**；按卡片首日期解析：核实日 `12/26` `46` 张、`12/24` `2`、`12/9` `2`、`12/25` / `12/16` / `12/23` / `12/3` / `12/11` / `12/5` / `3/31` 各 `1`；页内 `12月26日核实` 字符串 `47` 次（差 `1`，第二章第 `1` 节）；**只引页面自报折算，不配平**。")],
    45: [("`539,187`（`−13,491`）/ `4,880` 赞（`+41`，详情口径；`?author=tmlab` 列表 `4,879`）**；同族 `Inkling-2-Mini-Base` **`created 12/9 21:59:57Z`、`apache-2.0`、`15,219` 下载（`+655`）/ `700` 赞（`+4`，详情口径；列表 `700`）**",
          "`514,241`（`−24,946`）/ `4,893` 赞（`+13`，详情口径；`?author=tmlab` 列表 `4,891`）**；同族 `Inkling-2-Mini-Base` **`created 12/9 21:59:57Z`、`apache-2.0`、`16,587` 下载（`+1,368`）/ `701` 赞（`+1`，详情口径；列表 `701`）**")],
    49: [("三仓 `29,200` / `3,720` / `3,834`（合计 `36,754`，`+629`）、`likes` `625` + `29` + `31`（`685`，`0`）**。 **`Hy4-flash-base` 涨 `+699`、`Hy4-flash-FP8` 跌 `−70`、`Hy4-flash` 持平；全族五仓合计 `54,231`（`+757`）；三仓 `lastModified 12/23 12:35–12:38Z` 未动**。",
          "三仓 `29,157` / `3,490` / `3,998`（合计 `36,645`，`−109`）、`likes` `626` + `29` + `33`（`688`，`+3`）**。 **`Hy4-flash-base` 涨 `+164`、`Hy4-flash-FP8` 跌 `−230`、`Hy4-flash` 跌 `−43`；全族五仓合计 `54,035`（`−196`）；三仓 `lastModified 12/23 12:35–12:38Z` 未动**。")],
    50: [("两仓 `Hy4` / `Hy4-base` 为 `15,520` / `1,957`（合计 `17,477`，`+128`）、`likes` `202` + `14`（`216`，`+1`）**。 **`Hy4` 涨 `+185`、`Hy4-base` 跌 `−57`；`Hy4` 点赞 `202` 连续持平**",
          "两仓 `Hy4` / `Hy4-base` 为 `15,539` / `1,851`（合计 `17,390`，`−87`）、`likes` `205` + `14`（`219`，`+3`）**。 **`Hy4` 涨 `+19`、`Hy4-base` 跌 `−106`；`Hy4` 点赞 `205`（`+3`）**")],
    51: [("同门 `Phai-M1` `14,548`（`+42`）/ `20` 赞（`0`）", "同门 `Phai-M1` `17,349`（`+2,801`）/ `20` 赞（`0`）")],
    54: [("小尺寸 `Qwen4` 官方仓 `516,189`（`+19,901`）/ `11,631` 赞（`+86`）、`-FP8` `492,676`（`+11,216`）/ `1,149`（`0`）、`unsloth` 的 `GGUF` `43,338,531`（`+1,044,952`，`limit=200` 打满）**。 **回补第 `12` 期三项齐涨；`GGUF` 合计 `136,968,432`（`+5,383,830`，`83.96×`）；另 `nvidia/Qwen4-35B-A3B-NVFP4`（`16,865` 下载 / `491` 赞、`27` 文件、`39,858,509,681`）是量化派生、不计入。**",
          "小尺寸 `Qwen4` 官方仓 `552,260`（`+36,071`）/ `11,769` 赞（`+138`）、`-FP8` `523,159`（`+30,483`）/ `1,154`（`+5`）、`unsloth` 的 `GGUF` `45,416,287`（`+2,077,756`，`limit=200` 打满）**。 **回补第 `12` 期三项齐涨；`GGUF` 合计 `144,590,476`（`+7,622,044`，`82.24×`）；另 `nvidia/Qwen4-35B-A3B-NVFP4`（`19,236` 下载 / `494` 赞、`27` 文件、`39,858,509,681`）是量化派生、不计入。**")],
    55: [("`downloads` `4,085`（`−31`）、`likes` `143`（`0`）**。 **同门 `LongCat-2.0` 本期 `1,847`（`+23`）、`likes` `283`（`0`）—— 一跌一涨、点赞持平**",
          "`downloads` `4,026`（`−59`）、`likes` `143`（`0`）**。 **同门 `LongCat-2.0` 本期 `1,848`（`+1`）、`likes` `283`（`0`）—— 一跌一涨、点赞持平**")],
    63: [("`5` 条仍在目录 · 本期无进出", "`4` 条仍在目录 · 本期无进出"),
         ("🟠 **目录仍 `5` 条**（`ling-3.2-air` `$0.50/$1.00`、`ling-3.2-flash` `$0.30/$0.90`、`ling-3.1-flash` `$0.30/$0.90`、`ling-3.0-flash` `$0.06/$0.18`、`ling-3.0-flash-vl` `$0.06/$0.18`）；**本期免费池的进出全是别家，`Ling` 没动**。",
          "🟠 **目录 `4` 条**（`lingsante-3.1-air-vl` `$0.12/$0.36`、`ling-3.2-air` `$0.50/$1.00`、`ling-3.2-flash` `$0.30/$0.90`、`ling-3.1-flash` `$0.075/$0.225`）；**本期免费池的进出全是别家，`Ling` 没动**（`110` 期条数与名单写错，第五章第 `2` 条）。")],
    64: [("`downloads 195,267`（`+19,758`）/ `likes 5,030`（`+110`）、`safetensors.total 763,205,315,794`**。 `OpenRouter` 的 `1214` **输入 `$0.02 → $0.01`（`−50.0%`）、输出 `$0.10 → $0.12`（`+20.0%`）、缓存 `$0.018 → $0.09`（`+400.0%`）**；`1214:batch` 输入 `$0.035 → $0.025`（`−28.6%`）/ 输出 `$0.133 → $0.15`（`+12.8%`）；`1214` 的 `top_provider.max_completion_tokens` `943,718 → 262,144`；官方 `deepseek` 新闻与价目两页本期同值未变。",
          "`downloads 222,338`（`+27,071`）/ `likes 5,139`（`+109`）、`safetensors.total 763,205,315,794`**。 `OpenRouter` 的 `1214` **输入 `$0.01 → $0.02`（`+100.0%`）、输出 `$0.12 → $0.10`（`−16.7%`）、缓存 `$0.09 → $0.018`（`−80.0%`）**；`1214:batch` 输入 `$0.025 → $0.026`（`+4.0%`）/ 输出 `$0.15 → $0.151`（`+0.7%`）；`1214` 的 `top_provider.max_completion_tokens` `262,144 → 943,718`；官方 `deepseek` 新闻页同值、价目页 `29,632` 字节（`+24`）。")],
    65: [("`downloads 46`（`0`）/ `likes 0`（`0`）", "`downloads 52`（`+6`）/ `likes 0`（`0`）")],
    66: [("`downloads 326`（`+27`）/ `likes 28`（`+2`）", "`downloads 371`（`+45`）/ `likes 30`（`+2`）")],
    67: [("`downloads 2,553`（`+401`）/ `likes 386`（`+33`）", "`downloads 3,185`（`+632`）/ `likes 388`（`+2`）")],
    69: [("`HF` 仓 `mistralai/NemoChonk-Nano-95B-A7B-Preview`（`created 12/16 13:29Z`、`downloads 38,728`（`+4,096`）、`likes 2,703`（`+109`，详情口径；列表 `2,625`）、`lastModified 2026-12-21T09:41:08Z`）与 `…-Flash-422B-A24B-Preview`（`downloads 9,847`（`+1,015`）/ `likes 979`（`+35`，详情口径；列表 `943`）、`lastModified 12/18 17:04:41Z`），均 `gated false`**；`OpenRouter` 两条 `mistral-5-flash` `$0.084`/`$0.24`、`mistral-5-nano` `$0.042`/`$0.12` 本期未再动，`is_open_weight` 为 `true`（`109` 期误写 `false`，第五章第 `2` 条）—— **权重免费下载、API 按量付费、未进免费池**。",
          "`HF` 仓 `mistralai/NemoChonk-Nano-95B-A7B-Preview`（`created 12/16 13:29Z`、`downloads 49,818`（`+11,090`）、`likes 2,802`（`+99`，详情口径；列表 `2,802`）、`lastModified 2026-12-21T09:41:08Z`）与 `…-Flash-422B-A24B-Preview`（`downloads 11,550`（`+1,703`）/ `likes 996`（`+17`，详情口径；列表 `996`）、`lastModified 12/18 17:04:41Z`），均 `gated false`**；`OpenRouter` 两条 `mistral-5-flash` `$0.084`/`$0.24`、`mistral-5-nano` `$0.042`/`$0.12` 本期未再动，`is_open_weight` 为 `true` —— **权重免费下载、API 按量付费、未进免费池**。")],
    70: [("`google/embeddinggemma-biomed`（`created 11/20 23:42Z`、`lastModified 12/17 16:52Z`、`downloads 2,171`（`+154`）/ `likes 423`（`+46`）、`16` 文件、`safetensors.total 744,371,512`）；端侧 `litert-community/…-740m-litert-lm` `59` 下载（`+1`）/ `4` 赞（`0`）、`5` 文件；`ggml-org/…-GGUF` `3,577` 下载（`+191`）/ `3` 赞（`0`）、`6` 文件（三仓 `lastModified` 仍 `12/17`）**。 第 `8` 天三仓续涨、主仓点赞 `+50`；",
          "`google/embeddinggemma-biomed`（`created 11/20 23:42Z`、`lastModified 12/17 16:52Z`、`downloads 2,461`（`+290`）/ `likes 426`（`+3`）、`16` 文件、`safetensors.total 744,371,512`）；端侧 `litert-community/…-740m-litert-lm` `69` 下载（`+10`）/ `4` 赞（`0`）、`5` 文件；`ggml-org/…-GGUF` `4,005` 下载（`+428`）/ `3` 赞（`0`）、`6` 文件（三仓 `lastModified` 仍 `12/17`）**。 第 `8` 天三仓续涨、主仓点赞 `+3`；")],
    71: [("`meta-models/Muse-Glimmer-1.5-30B`（`created 12/10 21:32:05Z`、`lastModified 12/18 21:19:44Z`、`downloads 54,301`（`+8,674`）/ `likes 1,817`（`+100`，详情口径；`?author=meta-models` 列表 `1,817`）、`24` 文件、`gated false`、`BF16 29,776,626,688`、`apache-2.0`）；同族 `8` 仓合计 `1,881,333`（`?author=` 一份清单逐仓相加），其中 `GGUF` 单仓 `1,573,580` / `502`（`+184,455`）、`ExecuTorch` `115,044` / `19`、`NVFP4` `26,538` / `386`、`INT4` `7,511` / `62`、`assistant` `84,782` / `28`、`NVFP4-assistant` `14,189` / `13`、`INT4-assistant` `5,388` / `15`；`GGUF ÷ 主仓 ≈ 29.0×`；`OpenRouter` `meta/muse-glimmer-1.5` `$0.30`/`$1.20` 未变**。",
          "`meta-models/Muse-Glimmer-1.5-30B`（`created 12/10 21:32:05Z`、`lastModified 12/18 21:19:44Z`、`downloads 74,938`（`+20,637`）/ `likes 1,972`（`+155`，详情口径；`?author=meta-models` 列表 `1,934`）、`24` 文件、`gated false`、`BF16 29,776,626,688`、`apache-2.0`）；同族 `8` 仓合计 `2,107,906`（`?author=` 一份清单逐仓相加），其中 `GGUF` 单仓 `1,743,989` / `508`（`+170,409`）、`ExecuTorch` `122,304` / `21`、`NVFP4` `30,111` / `398`、`INT4` `8,451` / `65`、`assistant` `105,724` / `29`、`NVFP4-assistant` `16,031` / `17`、`INT4-assistant` `6,358` / `16`；`GGUF ÷ 主仓 ≈ 23.27×`；`OpenRouter` `meta/muse-glimmer-1.5` `$0.30`/`$1.20` 未变**。")],
    72: [("`created 12/18 04:49:23Z`、`lastModified 12/24 13:24Z`（北京 `12/24 21:24`，窗口内）、`downloads 2,913`（`+631`）/ `likes 274`（`+32`）、`safetensors.total 284,334,567,511`、`55` 文件、`gated false`）；同批 `…-BF16`（`created 12/19 01:22:38Z`、`lastModified 12/24 13:24Z`、`downloads 496`（`+99`）/ `likes 6`（`0`））。",
          "`created 12/18 04:49:23Z`、`lastModified 12/24 13:24Z`（北京 `12/24 21:24`，早于本期窗口）、`downloads 4,118`（`+1,205`）/ `likes 280`（`+6`）、`safetensors.total 284,334,567,511`、`55` 文件、`gated false`）；同批 `…-BF16`（`created 12/19 01:22:38Z`、`lastModified 12/24 13:24Z`、`downloads 739`（`+243`）/ `likes 6`（`0`））。")],
    73: [("`downloads 506`（`+102`）/ `likes 11`（`0`）", "`downloads 625`（`+119`）/ `likes 11`（`0`）"),
         ("`downloads 228`（`+50`）/ `likes 10`（`0`）", "`downloads 265`（`+37`）/ `likes 10`（`0`）")],
    74: [("`downloads 16,410`（`+2,398`）/ `likes 1,040`（`+69`，详情口径；`?author=nvidia` 列表 `1,018`、trending `988`）、`40` 文件（`0`）、`safetensors.total 31,577,937,344`、`license: other` → `openmdw-1.1`）；本抓次 `OpenRouter` 全量 `489` 条仍无对应 id**。 同组织 `Dory2.0-4B` 三仓第 `3` 期读数见第一章第 `3` 节。",
          "`downloads 20,602`（`+4,192`）/ `likes 1,104`（`+64`，详情口径；`?author=nvidia` 列表 `1,094`、trending `1,096`）、`40` 文件（`0`）、`safetensors.total 31,577,937,344`、`license: other` → `openmdw-1.1`）；本抓次 `OpenRouter` 全量 `491` 条仍无对应 id**。 同组织 `Dory2.0-4B` 三仓第 `3` 期读数见第三章第 `1` 节。")],
    75: [("`anthropic_news` `349,867`（同字节、`md5` 变，可见 diff 仅日期 `12/24 → 12/25`）",
          "`anthropic_news` `349,867`（同字节、`md5` 变，可见 diff 仅日期 `12/25 → 12/26`）")],
    76: [("本期 `OpenRouter` `490` 条与 `HF` 仍无 `K3.2` 命中；`moonshot.html` `367,871`（`+9`）、`kimi_blog` `296,816`（同字节）、`kimi_home` `79,791`（`+126`）—— **文档卡与官网在、API 与权重仍未放**。",
          "本期 `OpenRouter` `491` 条已出现 `moonshotai/kimi-k3.2-flash`（`$0.30` / `$1.20`、`1,048,576` 上下文、`is_open_weight false`、`hf_id` 空）；`HF` 仍无 `K3.2` 权重仓；`moonshot.html` `367,871`（同字节）、`kimi_blog` `292,818`（`−3,998`）、`kimi_home` `79,787`（`−4`）—— **API 已放、权重未放**。")],
    78: [("`tencent/Hy4.1-flash`（`created 12/22 12:27:47Z`（北京 `12/22 20:27`，**早于本期窗口**）、`lastModified 12/24 08:06:30Z`（北京 `12/24 16:06`，窗口内）、`downloads 167` / `likes 308`（`+161` / `+132`；详情口径；`?author=tencent` 列表 `280`）、`151` 文件、`safetensors.total 220,257,630,765`、`image-text-to-text`、`gated false`）；`tencent/Hy4.1-flash-INT4`（`created 12/22 12:28:13Z`、`lastModified 12/24 08:06:46Z`、`145` / `31`、`151` 文件、`91,736,046,125`）；",
          "`tencent/Hy4.1-flash`（`created 12/22 12:27:47Z`（北京 `12/22 20:27`，**早于本期窗口**）、`lastModified 12/24 08:06:30Z`（北京 `12/24 16:06`，**早于窗口、本期未变**）、`downloads 4,769` / `likes 376`（`+4,602` / `+68`；详情口径；`?author=tencent` 列表 `2,967`/`360`）、`151` 文件、`safetensors.total 220,257,630,765`、`image-text-to-text`、`gated false`、`usedStorage 440,536,118,384`）；`tencent/Hy4.1-flash-INT4`（`created 12/22 12:28:13Z`、`lastModified 12/24 08:06:46Z`、`3,444` / `38`、`151` 文件、`91,736,046,125`、`usedStorage 215,394,008,328`）；")],
    79: [("`downloads 4,275` / `likes 797`", "`downloads 11,852` / `likes 893`")],
}

CELL3_42 = {
    15: ("🟢 **`491`（`+2`）：进 `2`（`moonshotai/kimi-k3.2-flash`、`tencent/hy4.1-flash:tee`）/ 出 `0` / 留 `489`；`max_price=0` `17`、`:free` `14`、`prompt=0` `18`、`:batch` `94` 四格平、`:tee` `21 → 22`；零价 `18` 与 `:free 14` 逐条不变（`zero diff` / `free diff` 均空）。 同抓次 `pricing` 字典 `15` 行变动（`12` 行数字 + `3` 行仅字段；`2` 行 `~` 别名 → 独立 `13` 条）：`v4-pro-0813` 三项 `+100.0%`（`overrides` → `None`）、`v4.1-flash` 输入 `−61.5%` / 输出 `−59.3%` / 缓存 `+800.0%`、`1017` 三项 `−54.1%` / `−15.0%` / `−13.8%`、`1214` 输入 `+100.0%` / 输出 `−16.7%` / 缓存 `−80.0%`、`1214:batch` `+4.0%` / `+0.7%`、`qwen3.5-397b-a17b` 三项 `+11.1%` / `+20.0%` / `+36.4%`、`gemma-4-26b-a4b-it` 三项 `−11.8%`、`ergo-1.0:batch` 输入 `−3.0%` / 输出 `+7.3%`；另 `7` 处非价格字段（`is_open_weight` `193 → 194`、`max_completion_tokens` 三处、`muse-spark-open` 两项等）；`:free 14` 名单未动。 [附录 111](details.html) "),
    38: ("🟡 **本期未复核（`/pricing` 由 `200` 转 `000`）。 `110` 期读数：`/pricing` 连续 `11` 期 `200`（`344,110` 字节、`0`、`md5` 变；语义未变）：免费档 `$0/month`、`Models included` 列 `Gemini Helium` + `Gemini Hydrogen`（`2` 个）、`Baseline agent quota refreshed weekly`；整页 `Gemini Helium` `7` / `Gemini Hydrogen` `7` / `Models included` `6` / `$19.99` `1` / `Gemini Neon` `8` / `Gemini Carbon` `8` / `Orchestrator` `6` / `Claude Sonnet` `6` / `Claude Opus` `6` 处；`Gemini 4 Hydrogen` `0` 命中、`Will be removed` `0`、`freeAndPlus` `1`**；`ag_home` 本期恢复 `200`（`217,905` 字节、完整），页内 `Gemini Helium` `2` / `$0/month` `1` / `Models included` `0` / `freeAndPlus` `0`，**首页没有定价表**。 [附录 111](details.html) "),
    77: ("🟢 **生效中（第 `3` 期）。** 三仓详情（本期重取）：`…-GGUF` `83,656` / `352` 赞（`created 12/22 16:14:25Z`、`lastModified 12/22 17:52:49Z`、`13` 文件、`license other`、`usedStorage 16,489,428,380`）；`…-NVFP4` `2,442` / `58` 赞（`created 12/20 00:57:35Z`、`22` 文件、`3,055,869,248`、`usedStorage 3,518,897,840`）；`…-BF16` `5,417` / `234` 赞（`created 12/20 00:56:37Z`、`21` 文件、`4,116,202,816`、`usedStorage 8,251,732,520`）；三仓合计 `91,515` / `644`；`?author=nvidia` 列表 `58,433`/`330`、`1,814`/`54`、`3,866`/`228`（`likes` 与详情不同、以详情为准）。 [附录 111](details.html) "),
}


def load(path):
    rows = []
    for l in io.open(path, encoding="utf-8").read().split("\n"):
        if l.strip():
            rows.append(l.strip())
    return rows


def apply(row, pairs, tag):
    for old, new in pairs:
        assert old in row, (tag, old[:60])
        row = row.replace(old, new)
    return row


def make(rows, edits, cell3, tag):
    out = []
    for i, r in enumerate(rows):
        if i in edits:
            r = apply(r, edits[i], tag + str(i))
        if i in cell3:
            c = r.split("|")
            assert len(c) == 5, (tag, i, len(c))
            c[3] = " " + cell3[i] + " "
            r = "|".join(c)
        r = r.replace("[附录 110](details.html)", "[附录 111](details.html)")
        out.append(r)
    return out


r41 = make(load(R41_SRC), EDITS41, {}, "41")
r42 = make(load(R42_SRC), EDITS42, CELL3_42, "42")
assert len(r41) == 76 and len(r42) == 80, (len(r41), len(r42))

orig41 = load(R41_SRC)
orig42 = load(R42_SRC)


def name_cell(row):
    return row.split("|")[1]


def need_of(rows, i):
    cell = name_cell(rows[i])
    for n in (40, 32, 26, 20, 16, 12, 8):
        cand = cell[:n]
        if sum(1 for r in rows if cand in name_cell(r)) == 1:
            return cand
    raise AssertionError(("not unique", cell[:40]))


R41 = [(need_of(orig41, i), r) for i, r in enumerate(r41)]
R42 = [(need_of(orig42, i), r) for i, r in enumerate(r42)]

with io.open(OUT, "w", encoding="utf-8", newline="\n") as f:
    f.write("# -*- coding: utf-8 -*-\n")
    f.write('"""111 期第四章整行改写（R41 / R42）与表末补入（NEW41 / NEW42）。自动生成，勿手改。"""\n\n')
    f.write("R41 = [\n")
    for n, r in R41:
        f.write("    (%r,\n     %r),\n" % (n, r))
    f.write("]\n\nR42 = [\n")
    for n, r in R42:
        f.write("    (%r,\n     %r),\n" % (n, r))
    f.write("]\n\nNEW41 = []\n\nNEW42 = []\n")
print("wrote", OUT, len(r41), len(r42))
