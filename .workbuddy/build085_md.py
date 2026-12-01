# -*- coding: utf-8 -*-
"""组装 085 期 md：新正文（parts a/b/c）+ 084 期的第四章（天数重算 + 行级改写 + 4.1 补入 1 行 + 4.2 补入 1 行）。

纪律（050–084 沿用）：
  ① 输入取上一期现行文本；② 写出后复读落盘再断言；③ 断言用逐字短语；
  ④ 全表字段数分布断言；⑤ 状态列整体替换；⑥ 单元格不许出现 `|`；
  ⑦ 天数一律由基准日实算（断言带符号）；⑧ 状态列不写「未开始 / 已结束」；
  ⑨ 本期 4.1 65 → 66（补入 Runway Black Friday），4.2 55 → 56（补入 Unlimited-SVG），无归档；
  ⑩ `### ④` 只允许出现 1 次（084 出现 2 次，本期收敛）。
"""
import io
import re
import sys
from datetime import date

WS = "C:/Users/lavie/WorkBuddy/automation-2026-09-14-00-49-15/"
OLD = WS + "AI免费内容与权益速递-第084期-2026-11-30.md"
NEW = WS + "AI免费内容与权益速递-第085期-2026-12-01.md"
PTR = " [附录 085](details.html) |"
TODAY = date(2026, 12, 1)

old = io.open(OLD, encoding="utf-8").read().replace("\r\n", "\n")
i = old.index("## 四、限时活动与截止时间表")
sec4 = old[i:]

assert "11/30 18:20 复核" in sec4
sec4 = sec4.replace("## 四、限时活动与截止时间表（正文之后 · 11/30 18:20 复核）",
                    "## 四、限时活动与截止时间表（正文之后 · 12/01 18:00 复核）")
assert "12/01 18:00 复核" in sec4
assert "附录 084" in sec4
sec4 = sec4.replace("附录 084", "附录 085")
assert "附录 084" not in sec4
sec4 = sec4.replace("本章只留两类", "本章只留两类")

# 084 的重复小标题：收敛为 1 处
dup = "### ④ 本期第四章脚注\n\n### ④ 本期第四章脚注"
assert dup in sec4, "没找到重复标题"
sec4 = sec4.replace(dup, "### ④ 本期第四章脚注")

foot_i = sec4.index("### ④ 本期第四章脚注")
sec4 = sec4[:foot_i] + "### ④ 本期第四章脚注\n\n<!--FOOT085-->\n"


def rows_of(text, start, end):
    a = text.index(start)
    b = text.index(end)
    return [l for l in text[a:b].split("\n")
            if l.startswith("|") and not l.startswith("| 活动 |") and not l.startswith("| --- |")]


r41 = rows_of(sec4, "### 4.1 限时动作", "### 4.2 常驻权益本期变更")
r42 = rows_of(sec4, "### 4.2 常驻权益本期变更", "### ④ 本期第四章脚注")
print("输入行数：4.1 = %d，4.2 = %d" % (len(r41), len(r42)))
assert len(r41) == 65, ("输入 4.1 行数", len(r41))
assert len(r42) == 55, ("输入 4.2 行数", len(r42))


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
            return "今日（`12/01`）为截止日"
        return "已过 `%d` 天" % (-n)
    return TOK.sub(rep, st)


for bucket in (r41, r42):
    for k, row in enumerate(bucket):
        c = cells_of(row)
        if len(c) != 3:
            continue
        new_dl, new_st = fix_days(c[1]), fix_days(c[2])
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
        "🔴 **必办（已过 `62` 天，Q04 连续第 `58` 期未决 · 高危窗口第 `49` 天）。 厂商仍只给「9 月底」这一模糊口径，未给确切停服日。 `hunyuan.tencent.com` 本期 **`6,318` 字节（`0` 变化，第 `7` 期同字节）**，仍是 `app-skeleton` 骨架屏（`3` 处），六项关键词各 `0` 命中（第 `17` 期）**；迁移目标 `TokenHub` 的两处入口本期均未给出新的迁移截止。",
        deadline="**2026 年 9 月底**")

set_row("Hy4 flash 限免", "腾讯混元 `Hy4 flash` · `WorkBuddy` 限时免费",
        "⚪ **已收口（`11/29` 到期，已过 `2` 天）。 限免只限 `WorkBuddy` 内的 `Hy4 flash`**；`TokenHub` 侧是**限时 `5` 折**，两个渠道的期限不联动。 三仓 `downloads` `15,579` / `3,428` / `1,626`（**本期全部上跳，`+789` / `+130` / `+39`**），`likes` `846` / `31` / `25`（`+21` / `0` / `0`）。 **到期后能用的是权重，不是本行额度**；`OpenCode` 免费段里那条 `hy4-flash-free` 是另一个渠道、另计期。",
        r41,
        deadline="**`11/29`（聚合层逐字「到 `11月29日`」；媒体逐字「`11月30日前`」——两个日期并排写、不合并 · 已过 `2` 天）**")

set_row("ERNIE 5.5", "百度 `ERNIE 5.5 Flash Preview` 发布",
        "⚪ **已兑现（`11/23 17:00` 上线三仓，已过 `6` 天）。 三仓 `downloads` `5,959` / `1,297` / `1,347`（**`+1,248` / `+185` / `+200`**），`likes` `512` / `33` / `29`（`+33` / `0` / `+1`）**。 `?author=baidu` 已 `43` 仓（上期 `42`）—— **补进来的是 `baidu/Unlimited-SVG`（`11/25` 建仓、`12/1` 才可用），不是 `ERNIE` 新档**。 **`likes : downloads` 从 `0.077 : 1` 回到 `0.086 : 1`**，仍是「下载远多于点赞」（避坑 `345`）。",
        r41, deadline="**`11/25` 前（官方逐字 `权重将于11月25日前开源` —— 是「前」不是「当天」；媒体统一写成 `11月25日` · 已过 `6` 天）**")

set_row("MiniMax 4K", "MiniMax `H3-Image` `4K` 生图限时",
        "⚪ **旧版已过期（`11/18 00:00` 到期）；现行版本是第二版（无截止日、`1660` 万像素门槛），见 `4.2`。 本行只记「旧版过期」。** 第二版第 `13` 天**字节 `310,954`（`−403`）**，六个关键词与六档折后价一字未变，**不代表该折扣已停**。 截止日不跨版本。",
        r41, deadline="**`11/18 00:00`（北京 · 旧版逐字「即日起至 2026 年 11 月 18 日 00:00」· 已过 `13` 天）**")

set_row("Runway Kling", "Runway 平台 `Kling 4.0`",
        "🔴 **已到期（`expiresAt 2026-12-01T05:00:00Z` ＝ 北京 `12/1 13:00`，已过 `5` 小时）。 页 `1,307,367` 字节、`Kling` `18` 处、`25% off` `6` 处、`expiresAt` `3` 处 —— 文案与 `expiresAt` 都还在页上，`Kling` 那条已过了时点**；`084` 记的「仍在架」当时成立，本期不推翻它。 **文案日 `11/30` 与时点日 `12/1 05:00Z` 差 `13` 小时**（避坑 `369`）。 （068 期补入）原本只在 `Standard` / `Pro` 两个付费档下列出，免费档（`125` 一次性 credits）没有这一条；与 `Runware` 那条是两个分发商的两场活动，不可合并。 **折扣不是免费。**",
        r41, deadline="**`expiresAt 2026-12-01T05:00:00Z`（＝北京 `12/1 13:00`；文案逐字 `Kling 4.0 generations until November 30` · 已过 `5` 小时）**")

set_row("Runway 企业版", "Runway 企业版",
        "🟠 **生效中（距截止 `30` 天）。 （068 期补入）三个要件缺两个：`up to`（上限不是保底）、条件（`terms` 页此前 `404`）**。 页 `1,307,367` 字节，`up to 2 months` **`4` 处**、`Sign by 12/31` **`4` 处** —— **与 `083` 的 `2` 处不可比**（同一 URL 两份载荷差一倍，避坑 `361`）。",
        r41, deadline="**`12/31`（官方逐字 `Sign by 12/31`；`expiresAt 2027-01-01T05:00:00Z` ＝ 北京 `1/1 13:00` · 距截止 `30` 天）**")

set_row("Gemini 4 Argon", "Google `Gemini 4 Argon`",
        "🟠 **已过 `1` 天（官方口径「`11` 月底」：首发优惠价到期）。 本期未取定价页，未见官方改口径；**只记「按官方口径已到期」，不写「价格已变」**。",
        r41, deadline="**`11/30`（官方口径「11 月底」：首发优惠价到期 · 已过 `1` 天）**")

set_row("元器", "腾讯智能体平台「元器」停止服务",
        "🔴 **停服日（`11/9`）截至本期基准日已过 `22` 天。 三个日期继续分开排**：`10/29` 已停止新建、**`11/9` 已停服**、`2027/1/9` 数据导出截止。 **本报告只报日期，不报「已停 / 未停」**。",
        r41, deadline="**`11/9`（停服）；`10/29`（停止新建）；`2027 年 1 月 9 日`（数据导出截止 · 已过 `22` 天）**")

set_row("M11W3", "智谱 `AutoClaw` 国内站 `M11W3`",
        "⚪ **已收口（`11/22 23:59` 收口，已过 `9` 天）。 官方逐字 `11 月 16 日至 11 月 22 日` 登录领 `100M`（`10,000` 积分），奖励同日 `23:59` 失效**。 **锁客户端、导不出 `API`。**",
        r41, deadline="**`11/22 23:59`（北京时间 · 官方逐字「活动时间 11 月 16 日（周一）00:00— 11 月 22 日（周日）23:59」· 已过 `9` 天）**")

set_row("M11W4", "智谱 `AutoClaw` 国内站 `M11W4`",
        "⚪ **已收口（`11/29 23:59` 收口，已过 `2` 天）。 `11/23`–`11/29` 登录领 `100M`（`10,000` 积分），奖励已随 `23:59` 失效**。 页 `48,247` 字节（`−120`，仍未写「已结束」）—— **周档页发完即冻结，本期首次回落**。 **`M11W5` 第 `10` 期仍 `404`（截至 `12/1 18:00`），且不在博客列表里（列表最新 `M11W4`）；本报不写「本周停办」。**",
        r41, deadline="**`11/29 23:59`（北京时间 · 官方逐字「活动时间 11 月 23 日（周一）00:00— 11 月 29 日（周日）23:59」· 已过 `2` 天）**")

set_row("天猫", "天猫「AI 空间站」",
        "🟡 **价保窗口已关（`11/28 23:59`，已过 `3` 天）。 折的是付费卡、不是免费额度；本期未再取页面。**",
        r41, deadline="**`11/28 23:59`（价保截止 · 已过 `3` 天）**")

set_row("虎鲸", "虎鲸文娱「鲸锐 AI 创作大赛」",
        "🟢 **已过 `9` 天（`11/22` 作品征集截止，未见延期公告）。 ⚠️（063 期新登记 · 媒体口径）** 总奖金池 `1000` 万元、`265` 个获奖名额、单项最高 `200` 万元。 **官方报名页本期仍未核到**。",
        r41, deadline="**`11/22`（作品征集截止；媒体一手 `量子位` `2026-11-09 10:19` 逐字「作品征集将在 11 月 22 日截止」· 已过 `9` 天）**")

set_row("Claude Fable", "Anthropic `Claude Fable 5.2`",
        "🟠 **已到期（`11/17 15:59` 北京 · 已过 `14` 天）。** 定价页本期未取；**未见「`Fable` 一周」促销字样**，**未逐字比对该段，不作因果判断**。 `Max` / `Ultra` / 高级席位的 `1–3` 次重置到 `2027-03-08 23:59 PT`。",
        r41, deadline="**`11/17 15:59`（北京 · 官方逐字 `11/16 23:59 PT`：`Pro` / `Team` 标准席位含 `Fable` 一周 · 已过 `14` 天）；`2027-03-08 23:59 PT`（`Max` / `Ultra` / 高级席位的 `1–3` 次 `Fable` 重置到期）**")

set_row("Antigravity 三模型", "`Google Antigravity` 免费档三个第三方模型",
        "🔴 **已执行（`11/30` 条款到期后第一次读数）。 免费档 `$0/month` 的 `Models included` 从 `5` 个缩到 `1` 个（只剩 `Gemini 4 Hydrogen`）；`Will be removed` `13` 处 → `0` 处，`November 30` `3` 处 → `0` 处；页 `182,016` 字节（`−6,072`），连续 `6` 期同字节的记录中断**。 掉的不只 `4` 个第三方模型 —— `Gemini 3.8 Flash` 也一起没了。 **整张价目表同时改名（For Individuals / For Builders / For Developers），所以「脚注归零」不能单独当证据**（避坑 `368`）。 ⚠️ **行名沿用 080 期的「三个第三方模型」**，当时的实际是 `4` 个，本期起按「整个清单 `5 → 1`」读。",
        r41, deadline="**`11/30`（官方脚注逐字 `Will be removed on November 30, 2026.` · 已过 `1` 天，本期读数确认执行）**")

# ---- 4.1 补入：Runway Black Friday（年付首年 44%）
NEW41 = ("|🟡 **`Runway` `Black Friday 44%`（**年付首年省 `44%` · 官方横幅逐字 `Black Friday: save 44% on your first year vs. a monthly plan. Ends Dec 1.`**）** "
         "| **`expiresAt 2026-12-02T08:00:00Z`（＝北京 `12/2 16:00`；文案日 `Ends Dec 1.` · 距截止 `1` 天）** "
         "| 🟡 **生效中（`12/1` 新读到，`084` 那版页面上没有这一条）。 门是「年付首年」，不是「任意订阅」**；同页另一条 `Kling 4.0 25% off` 已在 `12/1 13:00` 到期，**两条不是一类折扣（一个是订阅、一个是生成用量）**。 条款 `/code-terms/bf2-yearly-30off-terms` 未逐条读。"
         + PTR)
r41.insert(r41.index([r for r in r41 if "Runway 企业版" in r][0]) + 1, NEW41)
EDITED.append(("Runway Black Friday(补入)", "4.1"))

# ============================== 4.2 ==============================
set_row("OpenRouter 免费档", "OpenRouter 免费档（**官方 API 目录口径",
        "🟢 **全量 `472 → 472`（`0`）、免费三项 `10 / 13 / 13`**。 `:free` 连续第 `3` 期停 `10`；`prompt = 0` 的 `13` 条**本期全部双零**（`084` 是 `12` 条，口径③ `+1`，未留明细不指认具体档案）。 `:batch` `95 → 94`；`glm-5.2` 输出 `$6.80 → $5.80`、输入仍 `$0.007`；`glm-5.3-flash` 零售未回弹（`$0.0356` / `$0.0815`）、`:batch` 仍 `0.646×` / `0.834×`。 **⚠️ 未留 `084` 全量 `id` 快照，本期不做「进出各 `0`」的断言。**",
        r42, name="🟢 **OpenRouter 免费档（**官方 API 目录口径 · `472/13/10`**）**")

set_row("OpenCode 免费清单", "`OpenCode` 免费模型清单",
        "🟡 **`110,420` 字节（`−215`）、免费段 `11` 个唯一 `id`（条数不变）**。 `−215` 的变动不在这 `11` 条里 —— **集合未增减，是页面其它区块的抖动**，**所以本期不写「同字节」**。 免费段含 `hy4-flash-free`（与 `WorkBuddy` 那条是两个渠道、各自计期）。",
        r42)

set_row("Token 羊毛", "`AIHOT` 的「Token 羊毛」",
        "🟡 **第 `23` 期：`¥772`（`−46`）、卡册 `63` 张（`−4`）** —— 钱与卡本期同向减少；七期读数 `845/65 → 847/61 → 845/65 → 784/67 → 818/70 → 818/67 → 772/63`，**没有稳定关系**。 **金额被单张高面值卡支配**（`50x` 一张 `¥665` ＝ 总面值 `81%`），**两个数不能互校**。 本期起**不再记页字节**（`443,307 → 326,959` 只掉 `¥46`，两者不相关）。",
        r42)

set_row("Antigravity 个人免费档", "`Google Antigravity` 个人免费档",
        "🟢 **逐字 `$0/month`（`182,016` 字节，`−6,072`）。 免费档 `1` 个模型（`Gemini 4 Hydrogen`）、`Will be removed` `0` 处** —— **`11/30` 条款已执行**；三个档位改名（For Individuals / For Builders / For Developers），`Pro` 档含 `Claude Sonnet 5.5` / `Claude Opus 5.5`。 `Baseline agent quota` **仍无数字（第 `16` 期）**。",
        r42)

set_row("ERNIE Base", "百度开源 `ERNIE-5.5-Flash-Base`",
        "🟢 **`060` 期首次登记 · `FP8` 与 `BF16` 双仓。 本期两仓 `downloads` `6,904` / `2,699`（**`+217` / `+69`，随十五仓解冻**）、`likes` `358` / `395`（`+1` / `0`）**。 **基座权重面向训练者，不是「拿来就跑」的档**（避坑 `363`）。",
        r42)

set_row("ERNIE Preview", "百度 `ERNIE-5.5-Flash-Preview` 开放权重",
        "🟢 **已开放权重。 三仓 `downloads` `5,959` / `1,297` / `1,347`（**`+1,248` / `+185` / `+200`**）、`likes` `512` / `33` / `29`（`+33` / `0` / `+1`）**；`?author=baidu` 已 `43` 仓。 `Apache-2.0`、`128` 分片。 **`likes : downloads = 0.086 : 1`** —— 下载是点赞的 `11.6` 倍（避坑 `345`）。",
        r42)

set_row("Inkling Mini", "`thinkingmachines/Inkling-2-Mini` 开放权重",
        "🟢 **`241,735` 下载（`+29,892`）、`likes` `7,013`（`+192`）**。 **趋势榜第 `1`（第 `3` 期）**；社区 `unsloth` 的 `GGUF` 版 `4,246,128` 下载，**是官方仓的 `17.6` 倍**（上期 `18.5` 倍）。",
        r42)

set_row("inkling API", "`thinkingmachines/inkling-2-mini` 进入",
        "🟡 **（076 期新增观测位）端点 `6`、provider `4`、价点 `6` —— 价点与地板价连续第 `5` 期相同**；地板价仍 `Darkbloom` `$0.02625 / $0.105`，顶档 `PrimeIntellect` `$0.15 / $0.60`；**最贵/最便宜 `5.71×` 未变**。 ⚠️ **`Darkbloom` 那条 `status` 为 `-2`**，其余五条为 `0`。 **价点是瞬时快照，不作趋势**（避坑 `346`）；无 `:free`（第 `14` 天）。",
        r42)

set_row("Inkling Small", "`thinkingmachines/Inkling-2-Small` 开放权重",
        "🟢 **`132,214` 下载（`+10,603`）、`likes` `1,670`（`+30`）**。 **同门 `Mini` 的累计是它的 `1.83` 倍**（上期 `1.74` 倍）。",
        r42)

set_row("Hy4 flash 权重", "腾讯混元 `Hy4 flash` 开放权重",
        "🟢 **（072 期补入）三仓 `gated: false`。 本期 `downloads` `15,579` / `3,428` / `1,626`（**合计 `20,633`，`+958`**）、`likes` `846` / `31` / `25`（`+21` / `0` / `0`）**。 许可 `Apache 2.0` 派生 + `§10`：对外 `MaaS` 过 `$50M` 或 `1` 亿 `MAU` 须另签。",
        r42)

set_row("Hy4 770B", "腾讯混元 `Hy4`（旗舰",
        "🟢 **（075 期补登）三仓 `downloads` `5,480` / `1,406` / `1,741`（合计 `8,627`，`+555`）、`likes` `369` / `12` / `19`**。 **`BF16` 约 `1.5TB`、`FP8` 约 `770GB` —— 开放≠可本地跑**；量化走 `AngelSlim/Hy4-GGUF`。",
        r42)

set_row("LongCat-2.5", "美团 `LongCat-2.5`",
        "🟢 **已公开。 `downloads` `4,338`（`+126`）、`likes` `288`（`0`）**。 **同门 `LongCat-2.0` 本期 `2,524`（`+13`）—— 连跌 `5` 期后第一次回正**；`083` 起定的规矩是「不解释、只记方向」。",
        r42)

set_row("GPT-6.2", "OpenAI `GPT-6.2 Astra`",
        "🟡 **名单 `Plus` / `Pro` / `Enterprise` / `Edu`，`Free` 不在其中。 `OpenRouter` 仍 `8` 条、无 `:free`（第 `15` 天）**；`chatgpt.com/pricing` 第 `15` 期读不到正文。 **`11/26` 计费修复后额度消耗加快（`40%` / `25%`），补偿一次 `banked reset`。**",
        r42)

set_row("MiniMax 第二版", "`MiniMax H3-Image` `4K` 五折 · 第二版",
        "🟠 **第二版第 `13` 天仍在架（页 `310,954`，`−403` 字节，六个关键词与六档折后价一字未变）。 `1660` 门槛 `2` 处仍在**，`2026-11-18` / `截止` / `结束` 各 `0` 命中。 **`−403` 与上期 `+1,959` 方向相反、量级更小，两次都不是条目变化**（避坑 `343`）；**文案里没有任何日期 —— 不替它排日。**",
        r42)

set_row("Ling", "`inclusionAI` `Ling` 家族",
        "🟠 **（本期改名：原「`Ling` 家族退出 `OpenRouter`」口径过大）`:free` 摘除后 `5` 条仍在目录**：`ling-3.2-air`（`$0.50` / `$1.00`）、`ling-3.2-flash`（`$0.30` / `$0.90`）、`ling-3.1-flash`（`$0.075` / `$0.225`）、`ling-3.0-flash`（`$0.021` / `$0.063`）、`lingsante-3.1-air-vl`（`$0.06` / `$0.18`）。 **真正撤出的只有 `ling-3.0-tiny`（`$0.015` / `$0.045`），本期仍未回归**；权重许可 `MIT` 未变。",
        r42, name="🟠 **`inclusionAI` `Ling` 家族 `:free` 摘除（**`5` 条仍在目录 · `ling-3.0-tiny` 未回归 · `Ling-3.2-Flash` 价 `$0.30` / `$0.90` 未变 · 权重仓 `MIT`**）**")

set_row("Phai-A1", "范式（`Phai`）`Phai-A1-35B-1M`",
        "🟢 **（073 期补入）`createdAt 11-12T08:10:51Z`、`lastModified 11/25 00:30Z`、`35,107,181,936` 全 `BF16`、`apache-2.0`、`29` 文件、`gated: false`、`downloads 822` / `likes 66`**。 **同门 `Phai-M1`（`text-to-video`）本期 `1,788` 下载 / `11` 赞、`34` 文件；`tags` 无 `license:`，读 `LICENSE` 原文为 `LTX-2.x Community License`（基座 `Lightricks/LTX-2.5`）** —— **同门两个许可，不能互套**。 **「单卡 `3090`」须量化：`BF16` `70.2 GB` vs `24 GB` 显存**（避坑 `316`）。",
        r42)

# ---- 4.2 补入：百度 Unlimited-SVG
NEW42 = ("| 🟢 **百度文心 `Unlimited-SVG` 开放权重（**约 `0.5B` 激活 · 图片转可编辑 `SVG` · `MIT` · 单分片 · 本地可跑**）** "
         "| **无截止日（开放权重，无活动期；建仓与更新时间只写在状态列）** "
         "| 🟢 **生效中（`12/1 17:25` 媒体发稿，仓已可用）。 `19` 个文件、`modeling_unlimitedsvg.py` + `modeling_deepseekv2.py`、`pipeline_tag: image-text-to-text`；`downloads 0` / `likes 347`** —— **点赞先到、下载未记**（避坑 `345` 第四例）。 **总参未从 `config.json` 读出，不写**；「超越 `GPT-6.2` 视觉」是媒体修辞，不抄。"
         + PTR)
r42.insert(0, NEW42)
EDITED.append(("Unlimited-SVG(补入)", "4.2"))

# ------------------------------------------------------------ ③ 回写 sec4
sec4 = sec4.replace("\n".join(rows_of(sec4, "### 4.1 限时动作", "### 4.2 常驻权益本期变更")),
                    "\n".join(r41), 1)
sec4 = sec4.replace("\n".join(rows_of(sec4, "### 4.2 常驻权益本期变更", "### ④ 本期第四章脚注")),
                    "\n".join(r42), 1)

assert len(rows_of(sec4, "### 4.1 限时动作", "### 4.2 常驻权益本期变更")) == 66
assert len(rows_of(sec4, "### 4.2 常驻权益本期变更", "### ④ 本期第四章脚注")) == 56

sec4 = sec4.replace("### 4.1 限时动作（有确切截止日 · 65 条）", "### 4.1 限时动作（有确切截止日 · 66 条）")
sec4 = sec4.replace("### 4.2 常驻权益本期变更（无截止日 · 本期有变化 55 条）",
                    "### 4.2 常驻权益本期变更（无截止日 · 本期有变化 56 条）")
assert "66 条" in sec4 and "本期有变化 56 条" in sec4

n41 = len([e for e in EDITED if e[1] == "4.1"]) - 1   # 补入不算改写
n42 = len([e for e in EDITED if e[1] == "4.2"]) - 1
rest42 = 56 - n42
old_bq = ("**`4.2` 收录 `55` 条在跟踪的常驻权益，其中本期改写 `16` 条、补入 `1` 条、"
          "其余 `39` 条沿用上期读数**")
new_bq = ("**`4.2` 收录 `56` 条在跟踪的常驻权益，其中本期改写 `%d` 条、补入 `1` 条、"
          "其余 `%d` 条沿用上期读数**" % (n42, rest42))
if old_bq not in sec4:
    # 084 原文用的是 16 / 1 / 39，先做兜底替换
    sec4 = re.sub(r"\*\*`4\.2` 收录 `55` 条在跟踪的常驻权益，其中本期改写 `\d+` 条、补入 `\d+` 条、其余 `\d+` 条沿用上期读数\*\*",
                  new_bq, sec4)
else:
    sec4 = sec4.replace(old_bq, new_bq)
assert "收录 `56` 条" in sec4, "4.2 blockquote 未替换"
sec4 = sec4.replace("这 `54` 条与总账是同源副本", "这 `56` 条与总账是同源副本")
sec4 = sec4.replace("全量见《[常驻权益总账](常驻权益总账.md)》（`196` 条）",
                    "全量见《[常驻权益总账](常驻权益总账.md)》（`198` 条）")

# ------------------------------------------------------------ ④ 组装
parts = []
for name in ("a", "b", "c"):
    p = WS + ".workbuddy/parts085_" + name + ".md"
    parts.append(io.open(p, encoding="utf-8").read().rstrip("\n"))

md = "\n\n".join(parts) + "\n\n" + sec4
io.open(NEW, "w", encoding="utf-8", newline="\n").write(md)

disk = io.open(NEW, encoding="utf-8").read()
assert "第 085 期" in disk
assert "####" not in disk
for h in ("## 摘要（3 秒版）", "## 一、", "## 二、", "## 三、", "## 四、限时活动与截止时间表",
          "## 五、", "## 六、", "## 七、", "## 八、", "## 九、"):
    assert disk.count(h) == 1, (h, disk.count(h))
assert len(re.findall(r"^### ④ 本期第四章脚注", disk, flags=re.M)) == 1
assert "附录 084" not in disk
assert "FOOT085" in disk
print("written", NEW, len(disk.encode("utf-8")), "bytes")
print("改写 4.1 =", n41, "｜4.2 =", n42, "｜补入 = 2")
print("附录指针 =", disk.count("附录 085"))
