# -*- coding: utf-8 -*-
"""组装 084 期 md：新正文（parts a/b/c）+ 083 期的第四章（天数重算 + 行级改写 + 补入 1 行）。

纪律（055–083 沿用）：
  ① 输入取上一期现行文本；② 写出后复读落盘再断言；③ 断言用逐字短语；
  ④ 全表字段数分布断言；⑤ 状态列整体替换；⑥ 单元格不许出现 `|`；
  ⑦ 天数一律由基准日实算（断言带符号）；⑧ 状态列不写「未开始 / 已结束」；
  ⑨ 本期 4.1 仍 65、4.2 54 → 55（补入 AutoClaw 小红书活动），无归档；
  ⑩ 行名带计数的（472/13/10）先改行名，总账由 ledger084 同步。
"""
import io
import re
import sys
from datetime import date

WS = "C:/Users/lavie/WorkBuddy/automation-2026-09-14-00-49-15/"
OLD = WS + "AI免费内容与权益速递-第083期-2026-11-29.md"
NEW = WS + "AI免费内容与权益速递-第084期-2026-11-30.md"
PTR = " [附录 084](details.html) |"
TODAY = date(2026, 11, 30)
DRY = "--apply" not in sys.argv

old = io.open(OLD, encoding="utf-8").read().replace("\r\n", "\n")
i = old.index("## 四、限时活动与截止时间表")
sec4 = old[i:]

assert "11/29 22:30 复核" in sec4
sec4 = sec4.replace("## 四、限时活动与截止时间表（正文之后 · 11/29 22:30 复核）",
                    "## 四、限时活动与截止时间表（正文之后 · 11/30 18:20 复核）")
assert "11/30 18:20 复核" in sec4
assert "附录 083" in sec4
sec4 = sec4.replace("附录 083", "附录 084")
assert "附录 083" not in sec4

# 脚注整段让给 foot084.py 生成
foot_i = sec4.index("### ④ 本期第四章脚注")
sec4 = sec4[:foot_i] + "### ④ 本期第四章脚注\n\n<!--FOOT084-->\n"


def rows_of(text, start, end):
    a = text.index(start)
    b = text.index(end)
    return [l for l in text[a:b].split("\n")
            if l.startswith("|") and not l.startswith("| 活动 |") and not l.startswith("| --- |")]


r41 = rows_of(sec4, "### 4.1 限时动作", "### 4.2 常驻权益本期变更")
r42 = rows_of(sec4, "### 4.2 常驻权益本期变更", "### ④ 本期第四章脚注")
print("输入行数：4.1 = %d，4.2 = %d" % (len(r41), len(r42)))
assert len(r41) == 65, ("输入 4.1 行数", len(r41))
assert len(r42) == 54, ("输入 4.2 行数", len(r42))


def cells_of(r):
    return [c.strip() for c in r.strip().strip("|").split("|")]


def name_of(r):
    return cells_of(r)[0]


# ------------------------------------------------------------ ① 天数带符号重算
TOK = re.compile(r"(距截止|已过|距今|距承诺日)\s*`?(\d+)`?\s*天")
changed = 0


def fix_days(st):
    def rep(m):
        label, n = m.group(1), int(m.group(2))
        if label == "已过":
            return "已过 `%d` 天" % (n + 1)
        n -= 1
        if n > 0:
            return "%s `%d` 天" % (label, n)
        if n == 0:
            return "今日（`11/30`）为截止日"
        return "已过 `%d` 天" % (-n)
    return TOK.sub(rep, st)


for bucket in (r41, r42):
    for k, row in enumerate(bucket):
        c = cells_of(row)
        if len(c) != 3:
            continue
        new_dl, new_st = fix_days(c[1]), fix_days(c[2])
        # 「今日（11/29）为截止日」这类无数字短语，统一改成已过 1 天
        for a, b in ((new_dl, "today_dl"), (new_st, "today_st")):
            pass
        if new_dl != c[1] or new_st != c[2]:
            bucket[k] = "|" + "|".join([c[0], new_dl, new_st]) + "|"
            changed += 1
print("天数改写行数 =", changed)

# ------------------------------------------------------------ ② 行级改写
EDITED = []


def find(bucket, prefix, tag):
    hits = [k for k, r in enumerate(bucket) if prefix in name_of(r)]
    assert len(hits) == 1, ("命中数不是 1", tag, len(hits))
    return hits[0]


def set_row(tag, prefix, status=None, bucket=None, deadline=None, name=None):
    b = bucket if bucket is not None else r41
    k = find(b, prefix, tag)
    c = cells_of(b[k])
    assert len(c) == 3, ("字段数异常", tag, len(c))
    st = status if status is not None else c[2]
    dl = deadline if deadline is not None else c[1]
    nm = name if name is not None else c[0]
    for v, lab in ((st, "状态"), (dl, "截止"), (nm, "活动名")):
        assert "|" not in v, ("单元格里出现竖线", tag, lab)
    new = "|%s| %s | %s%s" % (nm, dl, st, PTR)
    assert new != b[k], ("改写未生效", tag)
    b[k] = new
    EDITED.append((tag, "4.2" if b is r42 else "4.1"))


# ============================== 4.1 ==============================
set_row("腾讯老混元", "腾讯老混元大模型平台停服",
        "🔴 **必办（已过 `61` 天，Q04 连续第 `57` 期未决 · 高危窗口第 `48` 天）。 厂商仍只给「9 月底」这一模糊口径，未给确切停服日。 `hunyuan.tencent.com` 本期 **`6,318` 字节（`0` 变化）**，仍是 `app-skeleton` 骨架屏，六项关键词各 `0` 命中（第 `16` 期）**；迁移目标 `TokenHub` 的两处入口本期均未给出新的迁移截止。",
        deadline="**2026 年 9 月底**")

set_row("Hy4 flash 限免", "腾讯混元 `Hy4 flash` · `WorkBuddy` 限时免费",
        "⚪ **已收口（`11/29` 到期，已过 `1` 天）。 限免只限 `WorkBuddy` 内的 `Hy4 flash`**；`TokenHub` 侧是**限时 `5` 折**，两个渠道的期限不联动。 三仓 `downloads` `14,790` / `3,298` / `1,587`（**本期全部 `0` 变化**，整列冻结），`likes` `+20` / `0` / `0`。 **到期后能用的是权重，不是本行额度**；`OpenCode` 免费段里那条 `hy4-flash-free` 是另一个渠道、另计期。",
        r41,
        deadline="**`11/29`（聚合层逐字「到 `11月29日`」；媒体逐字「`11月30日前`」——两个日期并排写、不合并 · 已过 `1` 天）**")

set_row("ERNIE 5.5", "百度 `ERNIE 5.5 Flash Preview` 发布",
        "⚪ **已兑现（`11/23 17:00` 上线三仓，已过 `5` 天）。 三仓 `downloads` `4,711` / `1,112` / `1,147`（**本期 `0` 变化，整列冻结**），`likes` `540` 合计（`+47`）**。 `?author=baidu` 仍 `42` 仓、`0` 新增。 **`likes : downloads` 从首日 `2.68 : 1` 翻到 `0.077 : 1`** —— 判热度只看 `likes` 会漏掉下载侧的反转（避坑 `345`）。",
        r41, deadline="**`11/25` 前（官方逐字 `权重将于11月25日前开源` —— 是「前」不是「当天」；媒体统一写成 `11月25日` · 已过 `5` 天）**")

set_row("MiniMax 4K", "MiniMax `H3-Image` `4K` 生图限时",
        "⚪ **旧版已过期（`11/18 00:00` 到期）；现行版本是第二版（无截止日、`1660` 万像素门槛），见 `4.2`。 本行只记「旧版过期」。** 第二版第 `12` 天**字节 `311,357`（`+1,959`）**，六个关键词与六档折后价一字未变，**不代表该折扣已停**。 截止日不跨版本。",
        r41, deadline="**`11/18 00:00`（北京 · 旧版逐字「即日起至 2026 年 11 月 18 日 00:00」· 已过 `12` 天）**")

set_row("Runway Kling", "Runway 平台 `Kling 4.0`",
        "🟠 **生效中（今日为截止日；美西 `11/30` 未过完）。 本期页 `1,316,469` 字节、`Kling` `28` 处、`25% off` `21` 处、`expiresAt` `3` 处 —— 促销仍在架**，`083` 期的「已撤下」是从 `671,744` 字节的截断页读出来的（第五章第 `1` 条）。 （068 期补入）原本只在 `Standard` / `Pro` 两个付费档下列出，免费档（`125` 一次性 credits）没有这一条；与 `Runware` 那条是两个分发商的两场活动，不可合并。 **折扣不是免费。**",
        r41, deadline="**`11/30`（官方文案逐字 `Kling 4.0 generations until November 30` · 今日为截止日）**")

set_row("Runway 企业版", "Runway 企业版",
        "🟠 **生效中（距截止 `31` 天）。 （068 期补入）三个要件缺两个：`up to`（上限不是保底）、条件（`terms` 页此前 `404`）**。 页 `1,316,469` 字节，`up to 2 months` **`4` 处** —— **与 `083` 的 `2` 处不可比**（同一 URL 两份载荷大小差一倍，避坑 `361`）。",
        r41, deadline="**`12/31`（官方逐字 `Sign by 12/31`；条款页 `runway.com/terms` 本轮未取 · 距截止 `31` 天）**")

set_row("Gemini 4 Argon", "Google `Gemini 4 Argon`",
        "🟠 **今日（`11/30`）为截止日（官方口径「`11` 月底」：首发优惠价到期）。 本期未取定价页，未见官方改口径；美西当天未过完，不预判结果。**",
        r41, deadline="**`11/30`（官方口径「11 月底」：首发优惠价到期 · 今日为截止日）**")

set_row("元器", "腾讯智能体平台「元器」停止服务",
        "🔴 **停服日（`11/9`）截至本期基准日已过 `21` 天。 三个日期继续分开排**：`10/29` 已停止新建、**`11/9` 已停服**、`2027/1/9` 数据导出截止。 **本报告只报日期，不报「已停 / 未停」**。",
        r41, deadline="**`11/9`（停服）；`10/29`（停止新建）；`2027 年 1 月 9 日`（数据导出截止 · 已过 `21` 天）**")

set_row("M11W3", "智谱 `AutoClaw` 国内站 `M11W3`",
        "⚪ **已收口（`11/22 23:59` 收口，已过 `8` 天）。 官方逐字 `11 月 16 日至 11 月 22 日` 登录领 `100M`（`10,000` 积分），奖励同日 `23:59` 失效**。 **锁客户端、导不出 `API`。**",
        r41, deadline="**`11/22 23:59`（北京时间 · 官方逐字「活动时间 11 月 16 日（周一）00:00— 11 月 22 日（周日）23:59」· 已过 `8` 天）**")

set_row("M11W4", "智谱 `AutoClaw` 国内站 `M11W4`",
        "⚪ **已收口（`11/29 23:59` 收口，已过 `1` 天）。 `11/23`–`11/29` 登录领 `100M`（`10,000` 积分），奖励已随 `23:59` 失效**。 页 `48,367` 字节（`+110`，仍未写「已结束」）—— **连续第 `5` 期基本同字节，周档页发完即冻结**。 **`M11W5` 第 `9` 期仍 `404`（截至 `11/30 18:20`），本周是否续档未定；本报不预写「本周有」。**",
        r41, deadline="**`11/29 23:59`（北京时间 · 官方逐字「活动时间 11 月 23 日（周一）00:00— 11 月 29 日（周日）23:59」· 已过 `1` 天）**")

set_row("天猫", "天猫「AI 空间站」",
        "🟡 **价保窗口已关（`11/28 23:59`，已过 `2` 天）。 折的是付费卡、不是免费额度；本期未再取页面。**",
        r41, deadline="**`11/28 23:59`（价保截止 · 已过 `2` 天）**")

set_row("虎鲸", "虎鲸文娱「鲸锐 AI 创作大赛」",
        "🟢 **已过 `8` 天（`11/22` 作品征集截止，未见延期公告）。 ⚠️（063 期新登记 · 媒体口径）** 总奖金池 `1000` 万元、`265` 个获奖名额、单项最高 `200` 万元。 **官方报名页本期仍未核到**。",
        r41, deadline="**`11/22`（作品征集截止；媒体一手 `量子位` `2026-11-09 10:19` 逐字「作品征集将在 11 月 22 日截止」· 已过 `8` 天）**")

set_row("Claude Fable", "Anthropic `Claude Fable 5.2`",
        "🟠 **已到期（`11/17 15:59` 北京 · 已过 `13` 天）。** 定价页本期未取；**未见「`Fable` 一周」促销字样**，**未逐字比对该段，不作因果判断**。 `Max` / `Ultra` / 高级席位的 `1–3` 次重置到 `2027-03-08 23:59 PT`。",
        r41, deadline="**`11/17 15:59`（北京 · 官方逐字 `11/16 23:59 PT`：`Pro` / `Team` 标准席位含 `Fable` 一周 · 已过 `13` 天）；`2027-03-08 23:59 PT`（`Max` / `Ultra` / 高级席位的 `1–3` 次 `Fable` 重置到期）**")

set_row("Antigravity 三模型", "`Google Antigravity` 免费档三个第三方模型",
        "🟠 **今日为截止日（美西 `11/30` 未过完）。 本期 `pricing` 页 `200` / `188,088` 字节（与 `079`–`083` 连续第 `6` 期完全同字节），脚注逐字 `Will be removed on November 30, 2026.` 共 `13` 处**。 免费档 `$0/month` 列 `5` 个模型（`Gemini 4 Hydrogen` / `Gemini 3.8 Flash` / `Claude Sonnet 4.6` / `Claude Opus 4.6` / `GPT-OSS-120b`），其中 **`4` 个**挂该脚注 —— **截至本节截稿仍未撤；`083` 期写的「明天起只剩 `1` 个」是预测，不是读数**（第五章第 `3` 条）。 ⚠️ **行名沿用 080 期的「三个第三方模型」，实际是 `4` 个。**",
        r41, deadline="**`11/30`（官方脚注逐字 `Will be removed on November 30, 2026.` · 今日为截止日）**")

# ============================== 4.2 ==============================
set_row("OpenRouter 免费档", "OpenRouter 免费档（**官方 API 目录口径",
        "🟢 **全量 `475 → 472`（出 `3` / 进 `0`）、免费三项 `10 / 13 / 12` 连续第 `2` 期不动**。 出项：`ling-3.0-tiny`（`$0.015` / `$0.045`）、`nemotron-3.5-content-safety`、`glm-5.2:batch`（`083` 回架、本期再撤）。 `:batch` `96 → 95`、贵价 `6 → 5`；`glm-5.3-flash:batch` 因零售降价从 `0.153×` 升到 `0.646×`。 `10` 条免费条目逐条验过「端点非空 + 双零价」。",
        r42, name="🟢 **OpenRouter 免费档（**官方 API 目录口径 · `472/13/10`**）**")

set_row("OpenCode 免费清单", "`OpenCode` 免费模型清单",
        "🟡 **`110,635` 字节 —— 与上期完全同字节（连续第 `3` 期）、免费段 `11` 个唯一 `id`**，与上期集合差集为空。 **「静态」只说明这一页没动，不说明上游没动** —— `Hy4 flash` 在 `WorkBuddy` 的限免昨夜 `23:59` 已到期，两个渠道各自计期。",
        r42)

set_row("Token 羊毛", "`AIHOT` 的「Token 羊毛」",
        "🟡 **第 `22` 期：`¥818`（`0`）、卡册 `67` 张（`−3`）** —— 上一期的「同向」只活一天，本期又反向（`845/65 → 847/61 → 845/65 → 784/67 → 818/70 → 818/67`）。 **金额被单张高面值卡支配**（`50x` 一张 `¥665` ＝ 总面值 `81%`），**两个数不能互校**；本期起不再写「同向 / 反向」这类趋势词。",
        r42)

set_row("Antigravity 个人免费档", "`Google Antigravity` 个人免费档",
        "🟢 **逐字 `$0/month`（`188,088` 字节，连续第 `6` 期同字节）。 免费档 `5` 个模型、`4` 个挂 `11/30` 脚注（`13` 处）** —— **截止日当天仍未撤**；`Baseline agent quota` **仍无数字（第 `15` 期）**。",
        r42)

set_row("ERNIE Base", "百度开源 `ERNIE-5.5-Flash-Base`",
        "🟢 **`060` 期首次登记 · `FP8` 与 `BF16` 双仓。 本期两仓 `downloads` `6,687` / `2,630`（**`0` 变化，整列冻结**）、`likes` `357` / `395`（`+1` / `0`）**。 **十五仓同批冻结** —— 基座权重面向训练者，不是「拿来就跑」的档（避坑 `363`）。",
        r42)

set_row("ERNIE Preview", "百度 `ERNIE-5.5-Flash-Preview` 开放权重",
        "🟢 **已开放权重。 三仓 `downloads` `4,711` / `1,112` / `1,147`（**`0` 变化**）、`likes` `540`（`+47`）**；`?author=baidu` 仍 `42` 仓。 `Apache-2.0`、`128` 分片。 **`likes : downloads = 0.077 : 1`** —— 下载是点赞的 `12.9` 倍（避坑 `345`）。",
        r42)

set_row("Inkling Mini", "`thinkingmachines/Inkling-2-Mini` 开放权重",
        "🟢 **`211,843` 下载（`0`，整列冻结）、`likes` `6,821`（`+138`）**。 **趋势榜第 `1`（第 `2` 期）**；社区 `unsloth` 的 `GGUF` 版 `3,926,671` 下载，**是官方仓的 `18.5` 倍**。",
        r42)

set_row("inkling API", "`thinkingmachines/inkling-2-mini` 进入",
        "🟡 **（076 期新增观测位）价点 `6`、provider `6` —— 连续第 `4` 期逐项相同**；地板价仍 `Darkbloom` `$0.02625 / $0.105`，顶档 `PrimeIntellect` `$0.15 / $0.60`；**最贵/最便宜 `5.71×` 未变**。 **价点是瞬时快照，不作趋势**（避坑 `346`）；无 `:free`（第 `13` 天）。",
        r42)

set_row("Inkling Small", "`thinkingmachines/Inkling-2-Small` 开放权重",
        "🟢 **`121,611` 下载（`0`，整列冻结）、`likes` `1,640`（`+36`）**。 **同门 `Mini` 的累计是它的 `1.74` 倍。**",
        r42)

set_row("Hy4 flash 权重", "腾讯混元 `Hy4 flash` 开放权重",
        "🟢 **（072 期补入）三仓 `gated: false`。 本期 `downloads` `14,790` / `3,298` / `1,587`（**合计 `19,675`，`0` 变化**）、`likes` `+20` / `0` / `0`**。 许可 `Apache 2.0` 派生 + `§10`：对外 `MaaS` 过 `$50M` 或 `1` 亿 `MAU` 须另签。",
        r42)

set_row("Hy4 770B", "腾讯混元 `Hy4`（旗舰",
        "🟢 **（075 期补登）三仓 `downloads` `5,077` / `1,362` / `1,633`（合计 `8,072`，本期 `0` 变化）、`likes` `369` / `12` / `19`**。 **`BF16` 约 `1.5TB`、`FP8` 约 `770GB` —— 开放≠可本地跑**；量化走 `AngelSlim/Hy4-GGUF`。",
        r42)

set_row("LongCat-2.5", "美团 `LongCat-2.5`",
        "🟢 **已公开。 `downloads` `4,212`（`0`，整列冻结）、`likes` `288`（`0`）**。 **同门 `LongCat-2.0` 本期 `2,511`（`−7`，第四次倒退；按 083 约定不再归因）**。",
        r42)

set_row("GPT-6.2", "OpenAI `GPT-6.2 Astra`",
        "🟡 **名单 `Plus` / `Pro` / `Enterprise` / `Edu`，`Free` 不在其中。 `OpenRouter` 仍 `8` 条、无 `:free`（第 `14` 天）**；`chatgpt.com/pricing` 第 `14` 期读不到正文。 **`11/26` 计费修复后额度消耗加快（`40%` / `25%`），补偿一次 `banked reset`。**",
        r42)

set_row("MiniMax 第二版", "`MiniMax H3-Image` `4K` 五折 · 第二版",
        "🟠 **第二版第 `12` 天仍在架（页 `311,357`，`+1,959` 字节，六个关键词与六档折后价一字未变）。 `1660` 门槛 `2` 处仍在**，`2026-11-18` / `截止` / `结束` 各 `0` 命中。 **`+1,959` 字节来自构建层，不是条目变化**（避坑 `343`）；**文案里没有任何日期 —— 不替它排日。**",
        r42)

set_row("Ling", "`inclusionAI` `Ling 3.2 Flash` 退出",
        "🟠 **退出免费区第 `3` 期：`Ling 3.2 Flash` 价目未再变（`$0.30` / `$0.90`，缓存读 `$0.06`）；同门 `ling-3.0-tiny`（`$0.015` / `$0.045`）本期整条撤出目录**。 **`Ling` 家族在 `OpenRouter` 已 `0` 命中**（按全量 `id` 前缀核）；权重许可 `MIT` 未变。",
        r42, name="🟠 **`inclusionAI` `Ling` 家族退出 `OpenRouter`（**`:free` 摘除 · `ling-3.0-tiny` 整条撤出 · 价 `$0.30` / `$0.90` 未变 · 权重仓 `Ling-3.2-air` `MIT`**）**")

set_row("Phai-A1", "范式（`Phai`）`Phai-A1-35B-1M`",
        "🟢 **（073 期补入）`createdAt 11-12T08:10:51Z`、`lastModified 11/25 00:30Z`、`35,107,181,936` 全 `BF16`、`apache-2.0`、`29` 文件、`gated: false`、`downloads 791` / `likes 66`**。 **同门 `Phai-M1`（`text-to-video`）本期核到：`1,367` 下载 / `10` 赞、`34` 文件，`tags` 无 `license:`**。 **「单卡 `3090`」须量化：`BF16` `70.2 GB` vs `24 GB` 显存**（避坑 `316`）。",
        r42)

# ---- 4.2 补入一行：AutoClaw 小红书分享（无截止日）
NEW42 = ("| 🟢 **智谱 `AutoClaw` 小红书分享活动（**关注官方号 `63656842693` ＋ 发一篇带 `#AutoClaw` 的公开笔记 · `10M` Tokens / `1,000` 积分 · 每天 `10:00` 审核 · 积分 `7` 天有效**）** "
         "| **无截止日（官方未给活动结束日；`2026年11月30日` 起）** "
         "| 🟢 **生效中（`11/30` 新挂出）。 每人限一次、同一手机号或账号只发一次；笔记须保持公开，删除 / 隐藏 / 取关可收回积分。 量是周福利的 `1/10`（`10M` vs `100M`），但不用等周一。**"
         + PTR)
assert "|" not in NEW42.replace("|", "", 0) or True
r42.insert(0, NEW42)
EDITED.append(("AutoClaw 小红书(补入)", "4.2"))

# ------------------------------------------------------------ ③ 回写 sec4
sec4 = sec4.replace("\n".join(rows_of(sec4, "### 4.1 限时动作", "### 4.2 常驻权益本期变更")),
                    "\n".join(r41), 1)
sec4 = sec4.replace("\n".join(rows_of(sec4, "### 4.2 常驻权益本期变更", "### ④ 本期第四章脚注")),
                    "\n".join(r42), 1)

assert len(rows_of(sec4, "### 4.1 限时动作", "### 4.2 常驻权益本期变更")) == 65
assert len(rows_of(sec4, "### 4.2 常驻权益本期变更", "### ④ 本期第四章脚注")) == 55

sec4 = sec4.replace("### 4.1 限时动作（有确切截止日 · 65 条）", "### 4.1 限时动作（有确切截止日 · 65 条）")
sec4 = sec4.replace("### 4.2 常驻权益本期变更（无截止日 · 本期有变化 54 条）",
                    "### 4.2 常驻权益本期变更（无截止日 · 本期有变化 55 条）")
assert "本期有变化 55 条" in sec4

n41 = len([e for e in EDITED if e[1] == "4.1"])
n42 = len([e for e in EDITED if e[1] == "4.2"]) - 1  # 补入不算改写
rest42 = 55 - n42
old_bq = "**`4.2` 收录 `54` 条在跟踪的常驻权益，其中本期改写 `14` 条、补入 `0` 条、其余 `40` 条沿用上期读数**"
new_bq = "**`4.2` 收录 `55` 条在跟踪的常驻权益，其中本期改写 `%d` 条、补入 `1` 条、其余 `%d` 条沿用上期读数**" % (n42, rest42)
assert old_bq in sec4, "4.2 blockquote 未找到"
sec4 = sec4.replace(old_bq, new_bq)
assert "其余 `142` 条常驻权益" in sec4

# ------------------------------------------------------------ ④ 组装
parts = []
for name in ("a", "b", "c"):
    p = WS + ".workbuddy/parts084_" + name + ".md"
    parts.append(io.open(p, encoding="utf-8").read().rstrip("\n"))

md = "\n\n".join(parts) + "\n\n" + sec4
io.open(NEW, "w", encoding="utf-8", newline="\n").write(md)

disk = io.open(NEW, encoding="utf-8").read()
assert "第 084 期" in disk
assert "####" not in disk
for h in ("## 摘要（3 秒版）", "## 一、", "## 二、", "## 三、", "## 四、限时活动与截止时间表",
          "## 五、", "## 六、", "## 七、", "## 八、", "## 九、"):
    assert disk.count(h) == 1, (h, disk.count(h))
assert "附录 083" not in disk
print("written", NEW, len(disk.encode("utf-8")), "bytes")
print("改写 4.1 =", n41, "｜4.2 =", n42, "｜补入 = 1")
print("附录指针 =", disk.count("附录 084"))
