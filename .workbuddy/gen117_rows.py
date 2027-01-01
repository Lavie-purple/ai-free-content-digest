# -*- coding: utf-8 -*-
"""生成 b117_rows.py：116 期 4.1/4.2 全行跳期 + 本期实质改写行覆盖（117 期最终值）。"""
import io
import re
import sys

sys.path.insert(0, "C:/Users/lavie/WorkBuddy/automation-2026-09-14-00-49-15/.workbuddy")
import rowtools117 as T

r41o, r42o = T.load_rows()
r41 = [T.bump(r) for r in r41o]
r42 = [T.bump(r) for r in r42o]


def patch(rows, idx, pairs):
    s = rows[idx - 1]
    for old, new in pairs:
        assert s.count(old) == 1, (idx, old[:70], s.count(old))
        s = s.replace(old, new)
    rows[idx - 1] = s


def setrow(rows, idx, text):
    rows[idx - 1] = text


# =====================================================================
# 4.1 整行覆盖 / 定点改写
# =====================================================================

patch(r41, 1, [
    ("两版活动页 `302,085` / `292,881` 字节（同字节、`md5` 变 `1cc19f58` / `2f57e378`；`.com` 第二份 `qoder_m4b` 同字节同 `md5 9b74caaa` 逐字节未变、`.cn` `qoder_cn_m4` 同 `md5 2f57e378` 逐字节未变、可见文本相同、未摘页）；`qoder_events` 仍 `404`（`117,404` 字节响应体、`md5 4649e359` 逐字节未变）",
     "两版活动页 `302,085` / `292,881` 字节（同字节；`.com` 两份现同 `md5 9b74caaa` —— `qoder_m4` 由 `1cc19f58` 变 `9b74caaa`、`qoder_m4b` 仍 `9b74caaa` 逐字节未变；`.cn` `qoder_cn_m4` 同 `md5 2f57e378` 逐字节未变；可见文本相同、未摘页）；`qoder_events` 仍 `404`（`117,404` 字节响应体、`md5 4649e359` 逐字节未变）"),
])

setrow(r41, 2,
    "|🟢 **`fal` 上线阿里 `HappyWan`（**`Wan 3.0` 之后的新视频模型 · 单次最长 `45` 秒一致视频 / 最多 `70` 个参考 · **免费代次口径改为 `New Year offer`：`everyone on a plan by Jan 7, 11:59pm PT gets its free generations once. Free generations you got in December aren't added again. Use them by Jan 31.` 套餐表 `Starter 5` / `Standard 15` / `Pro 100` / `Max 250` 未变**）**| **`1/7 23:59 PT`（＝北京 `1/8 15:59`；官方逐字 `by Jan 7, 11:59pm PT` · 距今 `7` 天）** | 🟢 **生效中（第 `11` 天；`Launch offer` 期满后换 `New Year offer`、领取窗口顺延到 `1/7`）。 `fal_happywan.html` `324,113 → 314,888`（`−9,225`、`md5 e160a45a`）：可见文本 `27,594 → 27,512` 字符，句改 `Launch offer: everyone on a plan by Dec 31, 11:59pm PT gets its free generations once, current subscribers and upgrades included.` → `New Year offer: everyone on a plan by Jan 7, 11:59pm PT gets its free generations once. Free generations you got in December aren't added again. Use them by Jan 31.`；可见计数 `New Year` `0 → 1`、`Launch offer` `1 → 0`、`Dec 31` `1 → 0`、`Jan 7` `0 → 1`、`Jan 31` `1 → 1`、`50% off` `2 → 0`（顶部横幅 `Meta Muse Video 2 is 50% off Until Jan 1` 摘除、`Meta Muse Video 2` `6 → 4`）、`HappyWan` `41`（平）、`Try HappyWan` `2`（平）、`Free generations on fal plans` `1`（平）、套餐表 `Starter` / `Standard` / `Pro 100` / `Max 250` 各 `1`（平）。 **是「换期 + 加一句『十二月已领的不再给』」、不是单纯文案改写**；`5` 折横幅撤下不等于免费代次取消。 [附录 117](details.html) |")

patch(r41, 3, [
    ("`746,611` 字节（同字节、`md5` 变 `6043f1f8`）", "`746,611` 字节（同字节、`md5` 变 `e498f88e`）"),
    ("（`504,315` 字节响应体、`md5 cd2c2e2c`）；`changelog` 仍 `404`（`581,948`、`md5 a5d7c74a`）",
     "（`505,627` 字节响应体、`md5 7ce7a2e7`）；`changelog` 仍 `404`（`583,444`、`md5 87112142`）"),
])

patch(r41, 4, [
    ("`hunyuan.tencent.com` 本期 **`6,318` 字节（同字节、`md5` 变 `a1680ca1`）**",
     "`hunyuan.tencent.com` 本期 **`6,318` 字节（逐字节未变、同 `md5 a1680ca1`）**"),
])

setrow(r41, 5,
    "|🟠 **腾讯混元 `Hy4 flash` · `WorkBuddy` 限时免费（**`220.25B` 实测总参（含 `64B` Engram）/ 激活 `11.3B` + `0.43B` / `1M` 上下文 · 官方口径「`11/30` 前」、后延期至 `12月31日`**）**| **`12/31`（官方公众号逐字「延期至 `12月31日`」· 已过 `1` 天）** | ⚪ **已到期（官方逐字「延期至 `12月31日`」，已过 `1` 天，未见再延期）。** 本期未取到 `WorkBuddy` 官方页，按官方原句收口；`HF` 三仓 `28,327` / `3,258` / `4,083`（合计 `35,668`，`−136`）、`likes` `630` + `30` + `33`（`693`，`0`）—— 三仓两跌一涨（主仓 `−155`、`FP8 −6`、`base +25`）、点赞全平、`lastModified 12/23 12:35–12:38Z` 全平。 [附录 117](details.html) |")

patch(r41, 8, [
    ("（同字节、`md5` 变；`www.minimaxi.com/pricing` 促销口径未变", "（同字节、`md5` 变 `1d251ba2`；`www.minimaxi.com/pricing` 促销口径未变"),
])

setrow(r41, 9,
    "|🟠 **Runway 平台 `Kling 4.0` 五折（**`promoBanners` 数组第三条 · 逐字 `Kling 4.0 is 25% off on every plan through November 30.`**）**| **`11/30`（官方逐字 `through November 30` · 已过 `32` 天 `10` 小时 `12` 分）** | 🟠 **已到期但横幅仍在页（已过 `32` 天 `10` 小时 `12` 分）。** 第一份 `pricing` 完整（`1,510,550` 字节、`+0`、`md5 33bb735a`、完整到 `</html>`）：`promoBanners` `1` 个数组 `3` 条、第三条 key `sanity:promo-banner-kling-4-discount`、`expiresAt 2026-12-01T05:00:00Z`（已过）；页内 `Kling` `21` / `Kling 4.0` `5` / `Kling 4.5` `7` / `Seedance` `22` / `25% off` `6` 与 `116` 期逐项相同；可见文本 `9,450` 字符、diff 仅 `2026 → 2027`（页脚年份）。** 第二份 `pricing2` 本期只回来 `1,016,624` 字节（`−493,926`、`md5 a639080d`）—— 半截 / 异形件（去标签可见文本 `9,450 → 31,918`、含 `self.__next_f.push` 载荷），**本期两份不能互校，只按第一份记**（避坑 `468` / `489`）。 只写「横幅数据未摘、活动期已过」，不写「续期」。 [附录 117](details.html) |")

patch(r41, 10, [
    ("（`1,510,550` 字节、`+0`、`md5 5241389f`）", "（`1,510,550` 字节、`+0`、`md5 33bb735a`）"),
    ("（距原截止 `2` 天）", "（距原截止 `3` 天）"),
    ("**`expiresAt` 已过但文案未撤、`terms` 页一手仍缺**。", "**`expiresAt` 已过但文案未撤、`terms` 页一手仍缺**；第二份 `pricing2` 本期半截（`1,016,624`）、不互校。"),
])

patch(r41, 11, [
    ("`1,510,550` 字节、`md5 5241389f`）：`Black Friday` 仍 `0` 命中", "`1,510,550` 字节、`md5 33bb735a`）：`Black Friday` 仍 `0` 命中"),
])

patch(r41, 18, [
    ("🟢 **官方促销数组仍保留该条目",
     "🟢 **促销数组 `7` 条 `endsAt` 集合与 `116` 期逐项相同（`2026-12-10` / `2026-12-21` / `2026-12-30` / `2026-12-31` ×2 / `2027-01-01` / `2027-01-06`）；官方促销数组仍保留该条目"),
])

patch(r41, 19, [
    ("（`11/15` / `11/17` / `11/19` / `11/23` ×2 / `11/30` / `12/31` 未到期；`endsAt` `7` 条日期集合仍逐项相同）",
     "（本轮 `7` 条中 `6` 条 `endsAt` 已过、仅 `2027-01-06T16:00:00Z` 一条未到期；`endsAt` `7` 条日期集合仍逐项相同）"),
    ("第 `13` 次实证", "第 `14` 次实证"),
])

setrow(r41, 27,
    "|🟢 **Gemini 3.8 Flash 促销价（$0.75 / $3.75 每百万 token）**| **12/31（已过 `1` 天）**| ⚪ **已到期（`12/31` 期满，已过 `1` 天）。** 同日 `OpenRouter` 把 `google/gemini-3.6-flash` / `3.7-flash` / `3.8-flash` 及各自 `:batch` 共 `6` 行**全字段 `+100.0%`**（`3.6` / `3.7` `prompt $0.75 → $1.5`、`completion $3.75 → $7.5`；`3.8` `$0.825 → $1.65` / `$4.125 → $8.25`）—— **与促销到期同日翻倍，时间吻合；OpenRouter 未注原因，不作因果断言**（见第一章第 `2` 节）。 ⚠️ 这是付费价而非免费额度。 [附录 117](details.html) |")

setrow(r41, 28,
    "|🟢 **腾讯云 TokenHub 新人免费包 / 移动云 2500 万 Token / Gemini 学生免费 / 即梦片场 S 级全额返还 / Trae 企业版半价**| **12/31（已过 `1` 天）**| ⚪ **已到期（五条同批 `12/31`，已过 `1` 天）。** `AIHOT` 羊毛页本期 `49` 项（`−4`）/ `¥686`（`−65`），`12/31` 到期的 `6` 张卡已不在页 —— 含 `腾讯云 TokenHub 新人领 50 积分生成人像视频`、`腾讯云 TokenHub 语言与多模态各送 100 万 Token`、`腾讯云 TokenHub · 腾讯云混元生 3D 新人领 100 或 500 积分`、`硅基流动实名认证送 16 元代金券`、`超算互联网新用户免费领 1 亿 Token`、`ScaleDown 12 月限免五款专用模型`（`validThrough` 均 `2026-12-31T15:59Z`–`16:00Z`）—— 聚合层下架与官方到期日一致。额度各自独立、不可互转。 [附录 117](details.html) |")

patch(r41, 53, [
    ("`103`–`116` 共 `14` 期同长", "`103`–`117` 共 `15` 期同长"),
    ("`md5 1bec256a` 与 `114`–`116` 同值", "`md5 1bec256a` 与 `114`–`117` 同值"),
])

patch(r41, 60, [
    ("`md5` 变 `3f18db24`、完整、可见文本零 diff", "`md5` 变 `e80686b5`、完整、可见文本零 diff"),
    ("`md5` 变 `4aa4ccac`、可见文本零 diff", "`md5` 变 `485b4e4b`、可见文本零 diff"),
])

patch(r41, 61, [
    ("`md5` 变 `3f18db24`、完整、可见文本零 diff", "`md5` 变 `e80686b5`、完整、可见文本零 diff"),
])

patch(r41, 69, [
    ("`md5` 变 `55d84a9d`", "`md5` 变 `af617e21`"),
])

setrow(r41, 70,
    "|🟢 **微信小程序（云开发）送 `10` 亿 Token + `10` 万张生图（**聚合层换新卡「成长计划三期」：`三期送 10 亿 Token 和 10 万张生图` ＋ 另一张 `三期可单领 14 亿视频 Token`；限云开发内、需实名**）**| **`6/30 23:59`（北京；聚合层 `validThrough 2027-06-30T15:59:00Z` · 距今 `180` 天）** | 🟢 **生效中（续期 · 换「三期」新卡）。** 旧卡 `腾讯云开发 · 微信小程序送 10 亿 Token 与 10 万张生图`（`validThrough 2026-12-31T15:59:59Z`）随 `12/31` 到期从 `AIHOT` 下架；同一发布方同批上架 `2` 张新卡：`腾讯云开发 · 微信小程序成长计划三期送 10 亿 Token 和 10 万张生图（10 亿 Token）`（卡面逐字「生文可用 hy4、hy4-flash、deepseek-v4.1-flash-1214，生图可用 hy-image-v3.5-preview。」）与 `腾讯云开发 · 微信小程序成长计划三期可单领 14 亿视频 Token（14 亿 Token）`（卡面逐字「视频生成模型 pixverse-video-v7」），**均 `validThrough 2027-06-30T15:59:00Z`、均标「到 6月30日 · 1月1日核实」**。 `AIHOT` 页 `49` 项（`−4`）/ `¥686`（`−65`）、`dateModified 2027-01-01T07:42:11.859Z`；`12/31` 到期 `6` 张下架 + 新增 `3` 张（上述 `2` 张 + `Sybil 网页对话和模型接口限时免费`，`validThrough 2027-01-01T17:00:00Z`、实为「新收录」）。 **两张新卡可能需各自满足领取条件（视频卡要微信小程序账号），写「新卡」不写「自动续期」。** [附录 117](details.html) |")

patch(r41, 71, [
    ("`AIHOT` `12/31` 页 `53` 项（`−2`）/ `¥751`（`−1`），卡册 `53` 张；`12/15` 三张到期卡仍不在页。",
     "`AIHOT` `1/1` 页 `49` 项（`−4`）/ `¥686`（`−65`），卡册 `49` 张；`12/15` 三张到期卡仍不在页。"),
    ("`7,775` 下载（`−1,956`）/ `1,287` 赞（`+2`）；`?author=XingChen` `19` 仓、新仓 `Xing4.1-Flash`（`created 12/30 07:27Z`、`0` 下载 / `65` 赞）；**官方 `MaaS` 页仍未核到**（第 `21` 期缺口）",
     "`6,102` 下载（`−1,673`）/ `1,289` 赞（`+2`）；`?author=XingChen` `19` 仓、新仓 `Xing4.1-Flash`（`created 12/30 07:27Z`、`399` 下载 / `84` 赞）；**官方 `MaaS` 页仍未核到**（第 `21` 期缺口）"),
])

setrow(r41, 72,
    "|🟢 **七牛云 `Conatus`（`qiniu/conatus-free`）每日免费额度（**聚合多模型通用能力 · `1M` 上下文 / `128K` 最大输出 · 已实名每日 `1` 亿 Token，任意一笔 >`100` 元已到账充值后每日 `10` 亿 · 「1024 程序员节 · 限时活动」**）**| **`12/31 23:59`（官方页逐字 `2026 年 10 月 24 日 00:00 至 2026 年 12 月 31 日 23:59` · 已过 `1` 天）** | 🟠 **官方活动期已过（`12/31 23:59`，已过 `1` 天）、聚合层仍挂。** `AIHOT` `1/1` 页仍列 `七牛云 Conatus 每天免费用 1 亿 Token`，卡面 `validThrough 2027-01-31T15:59:00.000Z`（距今 `30` 天）；**本期未重抓七牛云官方页，官方期沿用 `116` 期原文口径** —— 两者相差 `31` 天，写「口径不一致」、不替任一方改期（接避坑 `445`）。 已有边界沿用 `116` 期原文：`BaseURL https://api.qnaigc.com/v1`、`model: qiniu/conatus-free`、每日 `00:00` 重置不结转、缓存输入也计入、用尽即拒、**活动结束后即使有余额也不能调用**；该条款是否已于 `1/1 00:00` 触发，**待下期重抓官方页确认**。 [附录 117](details.html) |")

setrow(r41, 73,
    "|🟢 **`OpenAI` `Skydive` 假期促销（**`ChatGPT Plus`（EEA / 英国 / 瑞士以外）· `ChatGPT Business` 标准席 · 每周最多 `60` 分钟 `Default` 速度 · 自动灰度**）**| **`2027-01-02 10:00 PT`（官方帮助中心逐字 `until January 2, 2027, at 10 a.m. PT` ＝ 北京 `1/3 02:00` · 距今 `2` 天）** | 🟢 **生效中（`60` 分钟/周、`Default` 速度，促销期至 `2027-01-02 10:00 PT`；第 `14` 天条款未改）。 `ChatGPT Plus`（EEA / 英国 / 瑞士以外）与 `ChatGPT Business` 标准席自动获得，`don't need to sign up, make a purchase, or click the offer`；`Pro 100 / 200 / 500` 与 `Business Premium` 本来就有；未升级者到期失去访问、剩余分钟不保留；`macOS 26` 或更高 / Windows。 帮助页 `115,991 → 115,988`（`−3`、`md5 3c0a3ef0`，可见文本 diff 仅 `Updated: 14 hours ago → yesterday`）、促销页 `75,616 → 75,562`（`−54`、`md5 986987ad`，`13 hours ago → yesterday`）、产品页 `430,533 → 431,292`（`+759`、`md5 758397d7`，可见文本同）、`pricing` `864,700 → 864,825`（`+125`、`md5 a0e33823`，可见文本同）、`openai_index_astra` `583,859 → 584,038`（`+179`、`md5 922565e8`，可见文本 diff 仅 `2015–2026 → 2015–2027`）—— **相对时间「昨天」化、其余条款未动**。 [附录 117](details.html) |")

setrow(r41, 74,
    "|🟢 **`Anthropic` 假期用量翻倍（**合格 `Pro` / `Max` / `Ultra` / `Team` 与按席位 `Enterprise` · `up to twice the usage` · 另送一次可存限额重置**）**| **`2027-01-03 16:00 PT`（官方逐字 `until January 3 at 4 p.m. PT` ＝ 北京 `1/4 08:00` · 距今 `3` 天）** | 🟢 **生效中（首记 · 第 `10` 天）；仅合格付费档、`Free` 不在名单。** 官方逐字 `up to twice the usage on eligible Pro, Max, Ultra, Team, and seat-based Enterprise plans from today (December 21) until January 3 at 4 p.m. PT`；账号 / 组织在 `December 21 at 10 a.m. PT` 前创建即自动获得、无需报名；`most users … will also get one free banked reset … to be used by December 24 at 11:59 p.m. PT`；`Max` `1` 张 / `Ultra` `2` 张 `guest passes`、订阅满 `31` 天、仅网页付费、EU / UK 等不可用。 定价页 `1,490,893`（同字节、`md5` 变 `af617e21`、可见文本零 diff；`Opus 5.6` / `Sonnet 5.6` 各 `3`、`Free` `46` 同）、新闻页 `349,867 → 349,863`（`−4`、`md5 0a00d1e1`，页面日期 `December 31, 2026 → January 1, 2027`）、`opus56` 页 `554,476`（同字节、`md5` 变 `a46b3b36`，可见文本 `2026 → 2027`）、`anthropic_engineering` `349,163`（同字节、`md5` 变 `1ca83927`，可见文本 `2026 → 2027`）。 **这是付费档权益、不是免费额度**（避坑 `462`）。 [附录 117](details.html) |")

patch(r41, 75, [
    ("**本期 `volcengine.html` 退化为 JS 骨架壳**：`1,973,723 → 1,088,948`（`−884,775`、`md5 7e8ce59a`），可见文本仅 `1,546` 字符",
     "**`volcengine.html` 仍是 JS 骨架壳**：`1,088,948`（`+0`、`md5` 变 `fe152341`、可见文本零 diff），可见文本仅约 `1,546` 字符"),
    ("同日 `volcengine_free.html` 仍完整 `1,973,723`（同字节、`md5` 变 `debe29d7`、可见文本 `20,926` 字符**零 diff**；",
     "同日 `volcengine_free.html` 仍完整 `1,973,723`（同字节、`md5` 变 `34a1db56`、可见文本**零 diff**；"),
])

patch(r41, 76, [
    ("`sf_models` `546,748`（同字节、`md5` 变 `0f17daff`，旧 API Key 失效公告仍为「`2027 年 1 月 1 日 0 点失效`」）；`HF` 两仓 `10,681` / `756` 与 `5,381` / `67`（合计 `16,062` / `823`）",
     "`sf_models` `546,748 → 545,223`（`−1,525`、`md5 2010c867`），旧 API Key 失效公告（「`2027 年 1 月 1 日 0 点失效`」）已随 `1/1 00:00` 期满从可见文本消失；`HF` 两仓 `12,120` / `763` 与 `5,671` / `68`（合计 `17,791` / `831`）"),
])

# =====================================================================
# 4.2 整行覆盖 / 定点改写
# =====================================================================

patch(r42, 1, [
    ("发布页 `583,859` 字节（`−63`）", "发布页 `584,038` 字节（`+179`、`md5 922565e8`，可见文本 diff 仅 `2015–2026 → 2015–2027`）"),
    ("`openai.com/pricing` `864,700` 字节（`+1`、`md5 243c2c67`、可见文本同",
     "`openai.com/pricing` `864,825` 字节（`+125`、`md5 a0e33823`、可见文本同"),
])

patch(r42, 4, [
    ("`746,611` 字节（同字节、`md5` 变 `6043f1f8`）、`through December 8` `2` 处",
     "`746,611` 字节（同字节、`md5` 变 `e498f88e`）、`through December 8, 2026` `2` 处"),
])

setrow(r42, 9,
    "|🟢 **百度文心 `Unlimited-SVG` 开放权重（**约 `0.5B` 激活 · 图片转可编辑 `SVG` · `MIT` · 单分片 · 本地可跑**）**| **无截止日（开放权重，无活动期；建仓与更新时间只写在状态列）** | 🟢 **生效中（第 `29` 期 · 转跌）。 `downloads 74,469`（`−3,067`）/ `likes 3,676`（`+1`）、`20` 文件、`MIT`、单分片**；`lastModified 12/16 07:41Z` 未变、`created 11/25 03:40Z`。 **读数统一以落盘 JSON 为准**；**总参未读出，不写。** [附录 117](details.html) |")

setrow(r42, 16,
    "|🟢 **`OpenRouter` 免费档（**官方 API 目录口径 · `489/17/14/18`**）**| 未公布（动态目录） | 🟢 **`489`（`+1`）：进 `1` / 出 `0` / 留 `488`；五格 `max_price=0` `17`、`:free` `14`、`prompt=0` `18`、`:batch` `92`、`:tee` `27 → 28`（仅 `:tee` 加 `1`）。** **进 `1`：`z-ai/glm-5.4:tee`（`Z.ai: GLM 5.4 (TEE)`，`created 2026-12-02 04:47 UTC`，`$1.4` / `$4.4`、缓存 `$0.25998`、上下文 `262,144`、上限 `131,072`、`is_open_weight true`、`hf_id zai-org/GLM-5.4`、`is_moderated false`）**；出 `0`；**零价 `18` 与 `:free 14` 逐条不变（`zero diff` / `free diff` 均空）**；同抓次 `pricing` 字典 `12` 行变动（全数字行、`field-only 0`）：`google/gemini-3.6-flash` / `:batch` / `3.7-flash` / `:batch` / `3.8-flash` / `:batch` 六行**全字段 `+100.0%`**（`prompt` / `completion` / `internal_reasoning` / `input_cache_read` / `input_cache_write` / `audio` / `image` / `input_audio_cache` 同步翻倍；`3.6` 与 `3.7` `$0.75 → $1.5`、`$3.75 → $7.5`；`3.8` `$0.825 → $1.65`、`$4.125 → $8.25`）、`~z-ai/glm-latest:tee` 输入 `$1.8 → $1.4`（`−22.2%`）/ 输出 `$5.75 → $4.4`（`−23.5%`）/ 缓存 `$0.45 → $0.25998`（`−42.2%`）、`deepseek/deepseek-v4.1-flash` 输入 `$0.05 → $0.13`（`+160.0%`）/ 输出 `$0.24 → $0.59`（`+145.8%`）/ 缓存 `$0.024 → $0.002`（`−91.7%`）、`amazon/ergo-1.0:batch` 输入 `$0.468 → $0.409` / 输出 `$1.403 → $1.226`（各 `−12.6%`）、`openai/gpt-oss-safeguard-20b` 输入 `$0.17 → $0.07`（`−58.8%`）/ 输出 `$0.36 → $0.2`（`−44.4%`）/ 缓存 `$0.09 →（删）`、`qwen/qwen3.5-27b` 输入 `$0.26 → $0.195`（`−25.0%`）/ 输出 `$2.6 → $1.56`（`−40.0%`）、`qwen/qwen3.6-27b` 输入 `$0.45 → $0.32`（`−28.9%`）/ 缓存 `$0.1 →（删）`；另 `12` 处非价格字段：**`openai/gpt-5.1`、`gpt-5.1:batch`、`gpt-5.3-codex`、`gpt-5.4-nano`、`gpt-5.4-nano:batch` 五条新增 `expiration_date 2027-04-01`**，`gpt-oss-safeguard-20b` `top_provider.is_moderated False → True` 与上限 `65,536 → 117,964`，`qwen3.5-27b` 上限 `81,920 → 65,536`，`qwen3.6-27b` `32,768 → 81,920`，`~z-ai/glm-latest:tee` 上下文 `1,048,576 → 262,144`（两处）与上限 `943,718 → 131,072`；全量 `alias` `29` 持平、`is_open_weight` `199 → 200`（随 `glm-5.4:tee` 进）、`is_moderated` `143 → 144`、`expiration_date` `19 → 24`（`+5` 即上述五条）、`is_moderated` 口径同 `116`；`:free 14` 名单未动；`tencent/hy4.1-flash` 与 `1214` 均不在变动表（未动）。 [附录 117](details.html) |")

setrow(r42, 21,
    "|🟡 **`OpenCode` 免费模型清单（`Free models` 段 `11` 条）**| **未公布（`limited time` 均无结束日）** | 🟡 **`137,198 → 136,055`（`−1,143`、`md5 7f94504b`）**；免费段 `11` 个唯一 `id` **逐条不变**（`crux-alpha-free` / `deepseek-v4.1-flash-free` / `flint-v1.1-free` / `hy4-flash-free` / `iceman-free` / `jev-1.13-free` / `mimo-v2.6-flash-free` / `muse-ember-1.1-free` / `nemotron-3.5-lightning-free` / `nemotron-3.5-super-vl-free` / `tidepool-alpha-free`）；原始 `-free` `12` 处、`Free models` `4` 处、`limited time` `16 → 14` 处。 可见 diff：**删 `GLM 5.3 Fast`（`glm-5.3-fast`，`$2.80` / `$8.80` / `$0.52`）与 `Kimi K3.1 Pro Fast`（`kimi-k3.1-pro-fast`，`$4.00` / `$20.00` / `$0.40`）两条付费快速版**（页尾说明保留 `Kimi K3.1 Pro Fast December 30, 2026` / `GLM 5.3 Fast December 30, 2026`，并写 `This fast version is temporary and only available for a limited time`）；**`Prices double on January 1, 2027.` 已兑现并删句**（两条主行 `$0.50 / $9.00 → $1.00 / $18.00`、`$0.50 / $6.00 → $1.00 / $12.00`）；删去 `Gemini 3.8 Flash, Gemini 3.7 Flash, and Gemini 3.6 Flash: The 50% discount applies through December 31, 2026` 与 `Jev 1.16` 同段，连同三处 `(50% off)` 与折后价 `$0.75` / `$3.75` / `$0.075`；`©2026 → ©2027`。 **免费段 `11` 条本期一字未动；删的是付费条目与已到期折扣**（避坑 `490`）。 [附录 117](details.html) |")

setrow(r42, 33,
    "|🟢 **百度开源 `ERNIE-5.5-Flash-Base`（**060 期首次登记 · `FP8` 与 `BF16` 双仓库 · `280B` 总参 / `14B` 激活 · `33.5T` tokens · `43` 层 · `128K` 训练上下文 / `1M` 推理上下文 · **未经中训练与后训练的 `Base` 权重**）**| **无结束日（`license:other` 自定义许可，无活动期）** | 🟢 **`060` 期首次登记。 本期主仓 `5,119`（`−212`）、`BF16` `3,151`（`−133`）、`likes` `305` + `48`（`353`，`0`）**；`?author=baidu` `43` 仓。 **主仓与 `BF16` 双跌（`−212` / `−133`）、点赞两仓均 `0`**；**基座权重面向训练者，不是「拿来就跑」的档**（避坑 `363`）。 [附录 117](details.html) |")

setrow(r42, 34,
    "|🟢 **百度 `ERNIE-5.5-Flash-Preview` 开放权重（**`Apache-2.0` · `280B` 总参 / `14B` 激活 · `1M` 上下文 · `062` 期补登**）**| **无结束日（`Apache-2.0` 开放权重；建仓时点见状态列）** | 🟢 **三仓 `25,708` / `2,442` / `5,936`（合计 `34,086`，`−1,145`）、`likes` `413` + `23` + `19`（`455`，`0`）**；`?author=baidu` 仍 `43` 仓。 `Apache-2.0`、主仓 `143` 文件。 **三仓续跌（`−895` / `−84` / `−166`）、`likes` 三仓全平**。 [附录 117](details.html) |")

setrow(r42, 37,
    "|🟡 **`AIHOT` 的「Token 羊毛」免费额度聚合页（**第三方聚合层 · 逐项标注核实日**）**| 未公布（动态页面） | 🟡 **`49` 项（`−4`）/ `¥686`（`−65`）/ 页 `196,402 → 186,283`（`−10,119`、`md5 a4726fbf`）/ `28` 项 API（`−5`）；`dateModified 2027-01-01T07:42:11.859Z`**。 描述改为「截至1月1日，共 49 项免费大模型额度（可折算 ¥686），其中 28 项能通过 API 调用」。 **集合比对 `116` / `117` 的 `Offer`：`in 3` / `out 7`** —— `in`：`腾讯云开发 · 微信小程序成长计划三期可单领 14 亿视频 Token（14 亿 Token）`、`腾讯云开发 · 微信小程序成长计划三期送 10 亿 Token 和 10 万张生图（10 亿 Token）`（均 `validThrough 2027-06-30T15:59:00Z`）、`Sybil 网页对话和模型接口限时免费（免费）`（`validThrough 2027-01-01T17:00:00Z`）；`out`：`腾讯云 TokenHub 新人领 50 积分生成人像视频（≈¥50）`、`硅基流动实名认证送 16 元代金券（¥16）`、`超算互联网新用户免费领 1 亿 Token（1 亿 Token）`、`腾讯云 TokenHub 语言与多模态各送 100 万 Token（免费）`、`腾讯云 TokenHub · 腾讯云混元生 3D 新人领 100 或 500 积分（免费）`、`腾讯云开发 · 微信小程序送 10 亿 Token 与 10 万张生图（10 亿 Token）`、`ScaleDown 12 月限免五款专用模型（免费）` → **`6` 张 `12/31` 到期下架（`validThrough` 均 `2026-12-31T15:59Z`–`16:00Z`）+ `1` 张改名换新卡（微信小程序旧卡下、同发布方上 2 张「三期」新卡）**；`position` 变动 `26` 处；逐卡核实日（`ld+json`）：`1月1日` `32` 张、`12月31日` `4` 张、`6月30日` `2` 张、`12月29日` `2` 张、`12月28日` `2` 张、`2月28日` `1` 张、`12月27日` / `12月24日` / `12月11日` / `12月5日` / `3月31日` / `1月31日` 各 `1` 张；页内字符串 `1月1日核实` 出现 `35` 次（含更新日志条目）；`42` 张转 `1/1` 后余 `7` 张旧核实日。**只引页面自报折算，不配平**。 [附录 117](details.html) |")

patch(r42, 39, [
    ("`md5` 变 `3f18db24`、完整）", "`md5` 变 `e80686b5`、完整）"),
    ("`md5` 变 `4aa4ccac`，可见文本零 diff；", "`md5` 变 `485b4e4b`，可见文本零 diff；"),
])

patch(r42, 46, [
    ("`453,258`（`−13,136`）/ `5,112` 赞（`+36`，详情口径；`?author=tmlab` 列表 `5,112` 同值）",
     "`444,071`（`−9,187`）/ `5,118` 赞（`+6`，详情口径；`?author=tmlab` 列表 `5,118` 同值）"),
    ("`19,022` 下载（`+748`）/ `709` 赞（`+3`，详情口径；列表 `709` 同值）",
     "`19,679` 下载（`+657`）/ `710` 赞（`+1`，详情口径；列表 `710` 同值）"),
])

patch(r42, 50, [
    ("**三仓 `28,482` / `3,264` / `4,058`（合计 `35,804`，`−152`）、`likes` `630` + `30` + `33`（`693`，`+2`）**。 **三仓下载一涨两跌（主仓 `−186`、`FP8 +17`、`base +17`）；全族五仓合计 `53,297`（`−85`）、likes `918`（`+6`）；三仓 `lastModified 12/23 12:35–12:38Z` 未动**。",
     "**三仓 `28,327` / `3,258` / `4,083`（合计 `35,668`，`−136`）、`likes` `630` + `30` + `33`（`693`，`0`）**。 **三仓下载两跌一涨（主仓 `−155`、`FP8 −6`、`base +25`）；全族五仓合计 `53,238`（`−59`）、likes `919`（`+1`）；三仓 `lastModified 12/23 12:35–12:38Z` 未动**。"),
])

patch(r42, 51, [
    ("两仓 `Hy4` / `Hy4-base` 为 `15,723` / `1,770`（合计 `17,493`，`+67`）、`likes` `210` + `15`（`225`，`+4`）**。 **`Hy4` 下载 `+101` / 点赞 `+3`、`Hy4-base` 下载 `−34` / 点赞 `+1`；",
     "两仓 `Hy4` / `Hy4-base` 为 `15,813` / `1,757`（合计 `17,570`，`+77`）、`likes` `211` + `15`（`226`，`+1`）**。 **`Hy4` 下载 `+90` / 点赞 `+1`、`Hy4-base` 下载 `−13` / 点赞 `0`；"),
])

patch(r42, 63, [
    ("`www.minimaxi.com/pricing` 本期 `289,188` 字节（同字节、`md5` 变 `76f53216`）：`1660` `2` 处、`2026-11-18` `0` 命中、`4K` `14` 处、`5 折` `4` 处 / `5折` `12` 处**。",
     "`www.minimaxi.com/pricing` 本期 `289,188` 字节（同字节、`md5` 变 `1d251ba2`）：`1660` `2` 处、`2026-11-18` `0` 命中、`4K` `14` 处、`5 折` `4` 处 / `5折` `12` 处**；`?author=MiniMaxAI` 仍 `24` 仓，`MiniMax-H3-Image` 列表 `1,175,350`（`+20,862`）/ 点赞 `1,726`。"),
])

setrow(r42, 65,
    "|🟢 **DeepSeek `V4.1-Flash-1214` 开放权重（**`MIT` · `763.2B` 总参（`safetensors` 实算）· `1M` 上下文 · `85` 个文件 / `48` 分片**）**| **无截止日（开放权重；`MIT`）** | 🟢 **`HF` `created 2026-12-12T15:40:56Z`、`lastModified 2026-12-14T15:00:11Z`、`mit`、`gated false`、`downloads 279,586`（`+10,952`）/ `likes 5,750`（`+37`）、`safetensors.total 763,205,315,794`**；`?author=deepseek` 列表 `279,586` / `5,743`（点赞滞后 `7`）、`limit=30` 版 `5,748`（滞后 `2`）。`OpenRouter` 的 `1214` **本期不在变动表（未动）**：输入 `$0.15` / 输出 `$0.60` / 缓存 `$0.003` 与 `6` 段 `overrides` 逐项保持（周末全天与工作日 UTC `00–01` / `04–06` / `10–24` 为 `$0.15` / `$0.60` / `$0.003`，工作日 UTC `01–04` / `06–10` 为 `$0.30` / `$1.20` / `$0.006`）；`1214:batch` `$0.05` / `$0.15` / `$0`、`max_completion_tokens 384,000` 同；官方 `deepseek` 价目页 `29,632` 字节（同字节、`md5` 变 `74b10ea6`，换过文件；可见文本同）。 [附录 117](details.html) |")

setrow(r42, 66,
    "|🟢 **`XingChen-AGI` `Xing-VL2.0-Decision-20261215`（**`Qwen3.8-27B` 底座 · 图像多选决策模型 · `26.1B` 总参 · `Apache-2.0`**）**| **无截止日（开放权重；官方未给回收日）** | 🟢 **`created 2026-12-15T12:16:47Z`（北京 `12/15 20:16`、窗口外）、`lastModified 12/15 12:30Z`、`zero-shot-classification`、`48` 文件、`safetensors.total 26,085,330,160`、`usedStorage 52,224,546,216 B`、`downloads 92`（`+4`）/ `likes 0`（`0`）**。 README 自报 `Decision Index 0.3 Public Vision Suite` **`83.84`**（`self-reported`，私有集另行评测）；**只做图像多选分类（`1–255` 个选项），不生成文本、坐标或检测框**。 [附录 117](details.html) |")

setrow(r42, 67,
    "|🟢 **腾讯 `LIVoice-Simul-4B`（**流式同传 · `6.3B` · `audio-to-audio` · `gated: auto`**）**| **无截止日（开放权重；官方未给回收日）** | 🟢 **`created 2026-12-14T11:42:36Z`（北京 `12/14 19:42`，`100` 期窗口内漏登、`101` 期补登）、`lastModified 12/17 09:22Z`、`BF16` `6,318,465,280` 参、`usedStorage 15,069,027,174 B`、`27` 文件、`audio-to-audio`、`gated: auto`、`downloads 489`（`+7`）/ `likes 34`（`+1`）**。 卡头 `license: apache-2.0`；**README 为 `gated: auto` 授权制，只记仓元数据、不引文案**。 [附录 117](details.html) |")

setrow(r42, 68,
    "|🟢 **`Perplexity` `Hydra 1 Flash` 开放权重（**`321B` MoE（`288` 专家取 `8`）· 由 `zai-org/GLM-5.3-Flash` 经异步 RL 后训练 · `MIT` · `FP8-GPTQ` · `328 GB`**）**| **无截止日（开放权重；官方未给回收日）** | 🟢 **`created 2026-12-15T21:06:56Z`（北京 `12/16 05:06`，`101` 窗口内漏登、`103` 期补登）、`lastModified 12/22 22:24Z`、`downloads 5,048`（`+86`）/ `likes 389`（`0`）、`safetensors.total 321,323,031,390`、`74` 个文件、`gated false`**。 README：纯 RL 后训练（`rank-32 LoRA`、`CISPO`）；自报 `WANDR K=1` 比 `GLM-5.3-Flash` 高 `35pp+`、`Vals AI` 独立评测 `Legal Research Bench v2` `55.77% @ $0.09`（`#1 open-weight`）、`Finance Agent v2.1` `63.52% @ $0.06`。 **权重与边界见第三章与 `103` 期原文**。 [附录 117](details.html) |")

patch(r42, 70, [
    ("`downloads 60,383`（`+2,796`）、`likes 3,288`（`+87`，详情口径；列表 `3,288` 同值）",
     "`downloads 63,506`（`+3,123`）、`likes 3,317`（`+29`，详情口径；列表 `3,311` 滞后 `6`）"),
    ("`downloads 14,269`（`+665`）/ `likes 1,203`（`+33`，详情口径；列表 `1,203` 同值）",
     "`downloads 15,021`（`+752`）/ `likes 1,210`（`+7`，详情口径；列表 `1,207` 滞后 `3`）"),
])

patch(r42, 71, [
    ("`downloads 2,903`（`+99`）/ `likes 504`（`+2`）", "`downloads 2,975`（`+72`）/ `likes 506`（`+2`）"),
    ("`ggml-org/…-GGUF` `4,542` 下载（`+113`）/ `4` 赞（`0`）", "`ggml-org/…-GGUF` `4,659` 下载（`+117`）/ `4` 赞（`0`）"),
    ("第 `16` 天两仓下载续涨（主仓 `+99`、`GGUF +113`）、主仓点赞 `+2`", "第 `16` 天两仓下载续涨（主仓 `+72`、`GGUF +117`）、主仓点赞 `+2`"),
])

patch(r42, 72, [
    ("`downloads 106,653`（`+7,390`）/ `likes 2,590`（`+146`，详情口径；`?author=meta-models` 列表 `106,653`/`2,557`，点赞滞后 `33`）、`24` 文件、`gated false`、`BF16 29,776,626,688`、`apache-2.0`）；同族 `8` 仓中 `GGUF` 单仓 `2,471,668` / `644`、`NVFP4` `46,108` / `598`；",
     "`downloads 115,570`（`+8,917`）/ `likes 2,617`（`+27`，详情口径；`?author=meta-models` 列表 `115,570` / `2,617` 同值）、`24` 文件、`gated false`、`BF16 29,776,626,688`、`apache-2.0`）；同族 `8` 仓中 `GGUF` 单仓 `2,640,274` / `649`（`+168,606` / `+5`）、`NVFP4` `48,823` / `598`；"),
])

setrow(r42, 73,
    "|🟢 **`Prime Intellect` `INTELLECT-4` 开放权重（**`284B` MoE / `13B` 激活 · `MIT` · `1M` 上下文 · 递归语言模型（`RLM`）· 由 `DeepSeek-V4-Flash-Base` 后训练**）**| **无截止日（开放权重；`MIT`）** | 🟢 **`PrimeIntellect/INTELLECT-4`（`created 12/18 04:49:23Z`、`lastModified 12/24 13:24Z`（早于本期窗口）、`downloads 6,305`（`+392`）/ `likes 412`（`+3`）、`safetensors.total 284,334,567,511`、`55` 文件、`gated false`）；同批 `…-BF16`（`created 12/19 01:22:38Z`、`lastModified 12/24 13:24Z`、`downloads 1,122`（`+50`）/ `likes 11`（`0`））。`OpenRouter` `prime-intellect/intellect-4` `$0.10`/`$0.40`、`:free` `$0`/`$0`、`1M` 本期未动**。 [附录 117](details.html) |")

setrow(r42, 74,
    "|🟢 **`Nex-AGI` `Nex-IC` 开放权重（**半导体 IC 设计多模态 Agent · `MIT` · 约 `749B`（`F8_E4M3` 约 `747B`）· `262,144` 上下文 · 基座 `DeepSeek-V4-Flash`**）**| **无截止日（开放权重；`MIT`；同族 `-Flash` 为 `license: other`）** | 🟢 **`nex-agi/Nex-IC`（`created 12/14 15:12:14Z`、`lastModified 12/17 01:19:48Z`（未变）、`downloads 897`（`+61`）/ `likes 12`（`0`）、`68` 文件、`safetensors.total 748,979,953,264`）；同族 `nex-agi/Nex-IC-Flash`（`created 12/14 15:12:15Z`、`lastModified 12/16 08:57:49Z`、`downloads 323`（`+19`）/ `likes 9`（`0`）、`135` 文件、`safetensors.total 179,999,981,459`、`license: other`）；`OpenRouter` `nex-agi/nex-ic` 本期未在变动表（`$0.60`/`$2.40`、`262,144` 上下文同）**。 [附录 117](details.html) |")

setrow(r42, 75,
    "|🟢 **`NVIDIA` `Nemotron-Labs-Cascade-3-30B-A3B` 开放权重（**`31.6B` `BF16` · MoE · `reasoning` / `agentic-coding` / `agentic-tool-use` 三用途 · `openmdw-1.1`**）**| **无截止日（开放权重；`openmdw-1.1` 须读原文）** | 🟢 **`nvidia/Nemotron-Labs-Cascade-3-30B-A3B`（`created 12/18 05:31:50Z`、`lastModified 12/23 22:19Z`（未变）、`downloads 29,808`（`+2,553`）/ `likes 1,468`（`+19`，详情口径；`?author=nvidia` 列表 `1,467`，点赞滞后 `1`）、`40` 文件、`safetensors.total 31,577,937,344`、`license: other` → `openmdw-1.1`）；本抓次 `OpenRouter` 全量 `489` 条仍无对应 id**。 同组织 `Dory2.0-4B` 四仓第 `11` 期读数见第三章第 `1` 节。 [附录 117](details.html) |")

patch(r42, 76, [
    ("`md5` 变 `55d84a9d`）、`Opus 5.6` / `Sonnet 5.6` 各 `3` 处、`Free` `46` 全同；`anthropic_news` `349,867`（同字节、`md5` 变 `e66271be`、日期 `December 31, 2026`）、`opus56` `554,476`（同字节同 `md5 e42fc7eb` 逐字节未变）",
     "`md5` 变 `af617e21`）、`Opus 5.6` / `Sonnet 5.6` 各 `3` 处、`Free` `46` 全同；`anthropic_news` `349,867 → 349,863`（`−4`、`md5 0a00d1e1`、日期 `January 1, 2027`）、`opus56` `554,476`（同字节、`md5` 变 `a46b3b36`，可见文本 `2026 → 2027`）"),
])

patch(r42, 77, [
    ("本期 `OpenRouter` `488` 条仍含", "本期 `OpenRouter` `489` 条仍含"),
    ("`moonshot.html` `368,157`（`+29`、`md5 6314ad0a`，仅 JSON 内差异）、`kimi_blog` `301,775`（`−167`、`md5 20accdd7`，可见 diff 仅 `金融行业解决方案 → 行业解决方案` ×2）、`kimi_home` `80,035`（`+4`、`md5 ec2137ff`）",
     "`moonshot.html` `368,157`（同字节、`md5` 变 `942ccd56`）、`kimi_blog` `301,775`（同字节、`md5` 变 `17432e75`，可见文本零 diff）、`kimi_home` `80,035`（同字节同 `md5 ec2137ff` 逐字节未变）"),
])

setrow(r42, 78,
    "|🟢 **`NVIDIA` `Nemotron-Labs-Dory2.0-4B` 开放权重（**`4B` 级 · 四仓 `BF16` / `NVFP4` / `GGUF` / `NVFP4-GGUF` · `license: other` · `108` 期首见**）**| **无截止日（开放权重；`license: other` 须读原文）** | 🟢 **生效中（第 `11` 期）。** 三仓详情（本期重取）：`…-GGUF` `206,344 → 227,064`（`+20,720`）/ `722 → 756` 赞（`+34`；`created 12/22 16:14:25Z`、`lastModified 12/31 06:12:20Z`、`13` 文件、`license other`）；`…-NVFP4` `5,023 → 5,519`（`+496`）/ `199 → 203`（`+4`；`lastModified 12/31 06:03:37Z`、`22` 文件）；`…-BF16` `12,247 → 14,275`（`+2,028`）/ `470 → 477`（`+7`；`lastModified 12/31 06:02:09Z`、`21` 文件）；三仓合计 `246,858` / `1,436`（`+23,244` / `+45`）。 **第 `4` 仓 `…-NVFP4-GGUF`** 本期只取到 `?author=nvidia` 列表值 `4,064` / `14`（`+1,995` / `+3`，**详情本抓次未单取**）；四仓合计 `250,922` / `1,450`（`+25,239` / `+48`）；`?author=nvidia` 列表 `4,064` / `756` / `203` / `477`（NVFP4-GGUF / GGUF / NVFP4 / BF16）与三仓详情同值；**四仓 `lastModified` 仍 `12/31 06:02–06:17Z`（早于本期窗口、未变）**。 [附录 117](details.html) |")

setrow(r42, 79,
    "|🟢 **腾讯混元 `Hy4.1 flash` 开放权重（**`220.26B` 实测总参（`safetensors`）/ `INT4` 量化 `91.74B` · `151` 个文件 · `1M` 上下文（`OpenRouter`）· `Tencent Hy License`**）**| **无截止日（开放权重；`license: other` → `tencent-hy-license`，须读 `LICENSE` 原文）** | 🟢 **生效中（首记 · 第 `10` 天）。** `HF` 两仓：`tencent/Hy4.1-flash`（`created 12/22 12:27:47Z`、`lastModified 12/24 08:06:30Z`（**本期未变**）、`downloads 12,120` / `likes 763`（`+1,439` / `+7`；详情口径；`?author=tencent` 列表 `12,120` / `759`，点赞滞后 `4`）、`151` 文件、`safetensors.total 220,257,630,765`、`image-text-to-text`、`gated false`）；`tencent/Hy4.1-flash-INT4`（`created 12/22 12:28:13Z`、`lastModified 12/24 08:06:46Z`、`downloads 5,671` / `68`（`+290` / `+1`）、`151` 文件、`safetensors.total 220,628,826,669`）；两仓合计 `17,791` / `831`（`+1,729` / `+8`）。 `OpenRouter` `tencent/hy4.1-flash` 本期不在变动表（`$0.035` / `$0.1405`、`1M`、`is_open_weight true` 同）。 [附录 117](details.html) |")

setrow(r42, 80,
    "|🟢 **智谱 `zai-org/GLM-5.4` 开放权重（**首个 `Loop Transformer` 旗舰 · `GlmLoopForConditionalGeneration` / `model_type glm_loop` · `292` 文件 / `282` 分片 · `mxfp8` · `arXiv 2602.15763`**）| **无截止日（开放权重；`license: other` 须读原文）** | 🟢 **生效中（首记 · 第 `9` 天）。 主仓 `downloads 26,325`（`+2,983`）/ `likes 1,460`（`+10`）、`created 12/1 12:44:53Z`、`lastModified 12/31 05:21:01Z`（**早于本期窗口、未变**）、`292` 文件、`safetensors.total 753,985,860,610`、`gated false`；`BF16` `26,509`（`+1,944`）/ `likes 224`（`0`）、`lastModified 12/31 05:24:02Z`；`FP8` `13,189`（`+1,564`）/ `likes 33`（`+2`）、`lastModified 12/31 05:24:02Z`，三仓合计 `66,023` / `1,717`（`+6,491` / `+12`）；`?author=zai` `30` 条、主仓列表 `26,325` / `1,453`（点赞滞后 `7`）、`BF16` `224`、`FP8` `33`；`?search=GLM-5.4` `30` 条（`zai` `3` 条、社区 `27` 条，首位 `AtomicChat/GLM-5.4-Uncensored-GSQ-RCO-GGUF` `101,620` / `392`）；**`OpenRouter` 本期新增 `z-ai/glm-5.4:tee`（`$1.4` / `$4.4`、`262,144`），主行 `z-ai/glm-5.4` 未在变动表**；`Devin` 已上 `GLM-5.4` High/Low/Max。 [附录 117](details.html) |")

# ---------------- 统一附录指针 ----------------
for rows in (r41, r42):
    for i, r in enumerate(rows):
        rows[i] = r.replace("[附录 116](details.html)", "[附录 117](details.html)")
        rows[i] = rows[i].replace("[附录 115](details.html)", "[附录 117](details.html)")

# ---------------- 输出 b117_rows.py ----------------
out = []
out.append("# -*- coding: utf-8 -*-")
out.append("R41 = [")
for n, r in enumerate(r41, 1):
    out.append("    %r," % r)
out.append("]")
out.append("R42 = [")
for n, r in enumerate(r42, 1):
    out.append("    %r," % r)
out.append("]")
out.append("NEW41 = []")
out.append("NEW42 = []")
io.open("b117_rows.py", "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
print("written b117_rows.py rows", len(r41), len(r42))
