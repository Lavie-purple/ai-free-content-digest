# -*- coding: utf-8 -*-
"""组装 086 期 md：新正文（parts a/b/c）+ 085 期的第四章（天数重算 + 行级改写 + 4.1 补 2 行 + 4.2 补 4 行）。

纪律（050–085 沿用）：
  ① 输入取上一期现行文本；② 写出后复读落盘再断言；③ 断言用逐字短语；
  ④ 全表字段数分布断言；⑤ 状态列整体替换；⑥ 单元格不许出现 `|`；
  ⑦ 天数一律由基准日实算（断言带符号）；⑧ 状态列不写「未开始 / 已结束」；
  ⑨ 本期 4.1 66 → 68（补入微信小程序羊毛、电信星辰 MaaS），4.2 56 → 60（补入 Ergo / CellGemma / DR Tulu 2 / Debian 门户），无归档；
  ⑩ `### ④` 只允许出现 1 次。
"""
import io
import re
from datetime import date

WS = "C:/Users/lavie/WorkBuddy/automation-2026-09-14-00-49-15/"
OLD = WS + "AI免费内容与权益速递-第085期-2026-12-01.md"
NEW = WS + "AI免费内容与权益速递-第086期-2026-12-02.md"
PTR = " [附录 086](details.html) |"
TODAY = date(2026, 12, 2)

old = io.open(OLD, encoding="utf-8").read().replace("\r\n", "\n")
i = old.rindex("## 四、限时活动与截止时间表")
sec4 = old[i:]

assert "11/30 18:20 复核" not in sec4
sec4 = sec4.replace("## 四、限时活动与截止时间表（正文之后 · 12/01 18:20 复核）",
                    "## 四、限时活动与截止时间表（正文之后 · 12/02 17:50 复核）")
assert "12/02 17:50 复核" in sec4
assert "附录 085" in sec4
sec4 = sec4.replace("附录 085", "附录 086")
assert "附录 085" not in sec4

foot_i = sec4.index("### ④ 本期第四章脚注")
sec4 = sec4[:foot_i] + "### ④ 本期第四章脚注\n\n<!--FOOT086-->\n"


def rows_of(text, start, end):
    a = text.rindex(start)
    b = text.rindex(end)
    return [l for l in text[a:b].split("\n")
            if l.startswith("|") and not l.startswith("| 活动 |") and not l.startswith("| --- |")]


r41 = rows_of(sec4, "### 4.1 限时动作", "### 4.2 常驻权益本期变更")
r42 = rows_of(sec4, "### 4.2 常驻权益本期变更", "### ④ 本期第四章脚注")
print("输入行数：4.1 = %d，4.2 = %d" % (len(r41), len(r42)))
assert len(r41) == 66, ("输入 4.1 行数", len(r41))
assert len(r42) == 56, ("输入 4.2 行数", len(r42))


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
            return "今日（`12/02`）为截止日"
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
        assert "未开始" not in v and "已结束" not in v, ("禁用词", tag, lab)
    new = "|%s| %s | %s%s" % (nm, dl, st, PTR)
    assert new != b[k], ("改写未生效", tag)
    b[k] = new
    EDITED.append((tag, "4.2" if b is r42 else "4.1"))


# ============================== 4.1 ==============================
set_row("腾讯老混元", "腾讯老混元大模型平台停服",
        "🔴 **必办（已过 `63` 天，Q04 连续第 `59` 期未决 · 高危窗口第 `50` 天）。 厂商仍只给「9 月底」这一模糊口径，未给确切停服日。 `hunyuan.tencent.com` 本期 **`6,318` 字节（`0` 变化，第 `8` 期同字节）**，仍是 `app-skeleton` 骨架屏（`3` 处），六项关键词各 `0` 命中（第 `18` 期）**；`TokenHub` 两处入口仍无迁移截止。",
        deadline="**2026 年 9 月底**")

set_row("Hy4 flash 限免", "腾讯混元 `Hy4 flash` · `WorkBuddy` 限时免费",
        "⚪ **已收口（`11/29` 到期，已过 `3` 天）。 限免只限 `WorkBuddy` 内的 `Hy4 flash`**；`TokenHub` 侧是**限时 `5` 折**，两个渠道不联动。 三仓 `16,623` / `3,544` / `1,670`（**`+1,044` / `+116` / `+44`**）、`likes` `851` / `31` / `25`。 **到期后能用的是权重，不是本行额度**；`OpenCode` 的 `hy4-flash-free` 是另一渠道、另计期。",
        r41,
        deadline="**`11/29`（聚合层逐字「到 `11月29日`」；媒体逐字「`11月30日前`」——两个日期并排写、不合并 · 已过 `3` 天）**")

set_row("ERNIE 5.5", "百度 `ERNIE 5.5 Flash Preview` 发布",
        "⚪ **已兑现（`11/23 17:00` 上线三仓，已过 `7` 天）。 三仓 `7,295` / `1,516` / `1,636`（**`+1,336` / `+219` / `+289`**）、`likes` `546` / `33` / `29`**。 `?author=baidu` 仍 `43` 仓（未增）；**`likes : downloads` 从 `0.086 : 1` 回到 `0.075 : 1`**，仍是「下载远多于点赞」（避坑 `345`）。",
        r41, deadline="**`11/25` 前（官方逐字 `权重将于11月25日前开源` —— 是「前」不是「当天」；媒体统一写成 `11月25日` · 已过 `7` 天）**")

set_row("Runway Kling", "Runway 平台 `Kling 4.0`",
        "🔴 **已到期（`expiresAt 12/1 05:00Z` ＝ 北京 `12/1 13:00`，已过 `1` 天 `5` 小时）。 页 `1,304,607` 字节、`Kling` `18` 处、`25% off` `6` 处、`expiresAt` `3 → 2`** —— **同页 `Black Friday` 到点即摘、这条仍留**，**跨 `1` 天写「本期仍在」**（避坑 `374`）。 只在 `Standard` / `Pro`；**折扣不是免费。**",
        r41, deadline="**`expiresAt 2026-12-01T05:00:00Z`（＝北京 `12/1 13:00`；文案逐字 `Kling 4.0 generations until November 30` · 已过 `1` 天 `5` 小时）**")

set_row("Runway 企业版", "Runway 企业版",
        "🟠 **生效中（距截止 `29` 天）。 （068 期补入）三个要件缺两个：`up to`（上限不是保底）、条件（`terms` 页此前 `404`）**。 页 `1,304,607` 字节，`up to 2 months` **`4` 处**、`Sign by 12/31` **`4` 处**，与上期同值。",
        r41, deadline="**`12/31`（官方逐字 `Sign by 12/31`；`expiresAt 2027-01-01T05:00:00Z` ＝ 北京 `1/1 13:00` · 距截止 `29` 天）**")

set_row("Runway Black Friday", "`Runway` `Black Friday 44%`",
        "🔴 **已到期并被摘除（`expiresAt 12/2 08:00Z` ＝ 北京 `12/2 16:00`，已过 `1` 小时 `50` 分）。 `promoBanners` 里这条已不在、`expiresAt` 计数 `3 → 2`；页里只剩 `bfcmSaleBannerDesktop` / `Mobile` 两条 `i18n` 文案** —— **文案模板 ≠ 在架促销**。 门是「年付首年」，不是生成折扣。",
        r41, deadline="**`expiresAt 2026-12-02T08:00:00Z`（＝北京 `12/2 16:00`；文案日 `Ends Dec 1.` · 已过 `1` 小时 `50` 分）**")

set_row("Antigravity 三模型", "`Google Antigravity` 免费档三个第三方模型",
        "🔴 **已执行（第 `2` 期读数）。 免费档 `Models included` 仍是 `1` 个（`Gemini 4 Hydrogen`）、`Will be removed` `0` 处、页 `182,066` 字节（`+50`）**。 **`Gemini 3.8 Flash` 仍未回来**；`Baseline agent quota` 仍无数字（第 `17` 期）。 三档改名保持（Individuals / Builders / Developers）。",
        r41, deadline="**`11/30`（官方脚注逐字 `Will be removed on November 30, 2026.` · 已过 `2` 天，本期为执行后第 `2` 期读数）**")

set_row("MiniMax 退役", "MiniMax `M2.5` / `M2.7` 系列退役",
        "⚠️ **两个节点分开算：`11/18` 已过 `14` 天（`M2.5` / `M2.7` 退役）；此后请求被自动改路由**。 ⚠️「自动改路由」对做对比测试的人是硬伤 —— **同一 `prompt` 隔天跑，命中的可能不是同一个模型**。 本期未再取官方公告页。",
        r41, deadline="**`11/18`（两个节点同日：退役 + 自动改路由 · 已过 `14` 天）**")

set_row("M11W4", "智谱 `AutoClaw` 国内站 `M11W4`",
        "⚪ **已收口（`11/29 23:59`，已过 `3` 天）。 页 `48,240` 字节（`−7`）。 `M11W5` 第 `11` 期仍 `404`（截至 `12/2 17:50`），博客列表最新仍是 `M11W4`** —— **本周（`11/30`–`12/6`）已过 `3` 天仍无周更，「周更断档」本期成立。**",
        r41, deadline="**`11/29 23:59`（北京时间 · 官方逐字「活动时间 11 月 23 日（周一）00:00— 11 月 29 日（周日）23:59」· 已过 `3` 天）**")

# ---- 4.1 补入 2 行
NEW41A = ("|🟢 **微信小程序（云开发）送 `10` 亿 Token + `10` 万张生图（**聚合层逐字 · 限云开发内、需实名 · 生文 `hy4-flash`/`hy4`/`hy4-preview`/`hy3`/`DeepSeek V4.1 Flash`**）** "
          "| **`12/31`（聚合层逐字「到 `12月31日`」· 距今 `29` 天）** "
          "| 🟢 **生效中（`AIHOT` 羊毛页，本期首次进表，核实日 `11/30`）。 子期限：`hy4-preview` 在 `12/7 00:00` 下线**，**换模型要在那之前** —— **两个日期不是一回事**（活动到年底、模型只到 `12/7`）。"
          + PTR)
NEW41B = ("|🟢 **电信星辰 `MaaS` 领 `10` 亿 Token（**`Xing4.1-Preview` · 每账号限领一次 · 电脑端核销**）** "
          "| **`12/15`（聚合层逐字「到 `12月15日`」· 距今 `13` 天）** "
          "| 🟢 **生效中（`AIHOT` 羊毛页，核实日 `11/28`）。 「每账号限一次」+「电脑端核销」两条限制都会卡人**；**权重是开放的（`Apache-2.0`），额度是另一件事**。"
          + PTR)
r41.append(NEW41A)
r41.append(NEW41B)
EDITED.append(("微信小程序羊毛(补入)", "4.1"))
EDITED.append(("电信星辰 MaaS(补入)", "4.1"))

# ============================== 4.2 ==============================
set_row("Unlimited-SVG", "百度文心 `Unlimited-SVG` 开放权重",
        "🟢 **生效中（第 `2` 期）。 `downloads 206`（`+206`）/ `likes 1,077`（`+730`）、`19` 文件、`MIT`、单分片** —— **「赞多下载少」本期被推翻一半：下载起了，赞涨得更快**。 总参未读出，不写；`lastModified` 仍是 `12/1 10:09Z`。",
        r42)

set_row("AutoClaw 小红书", "智谱 `AutoClaw` 小红书分享活动",
        "🟢 **生效中（第 `3` 天）。 每人限一次、笔记须保持公开；`10M` 是周福利的 `1/10`**。 **同站周更 `M11W5` 第 `11` 期 `404`（本周已过 `3` 天）、`M11W4` 已收口 —— 这条分享活动是当前唯一在架的领额度入口。**",
        r42)

set_row("OpenRouter 免费档", "OpenRouter 免费档（**官方 API 目录口径",
        "🟢 **全量 `472 → 465`（`−7`）：出 `10` 进 `3`；`10 / 13 / 13` 三项不变，`:batch` `94 → 90`**。 **免费池 `10` 但「出 `1` 进 `1`」（`particle-1:free` 出、`toolcall:free` 进）；`glm-5.4` 与 `amazon/ergo-1.0` 同日上架；`glm-5.3-flash` 零售 `$0.0356 → $0.15`，`:batch` 比值变 `0.153×`。**",
        r42, name="🟢 **OpenRouter 免费档（**官方 API 目录口径 · `465/13/10`**）**")

set_row("OpenCode 免费清单", "`OpenCode` 免费模型清单",
        "🟡 **`109,584` 字节（`−836`）、免费段 `10` 个唯一 `id`（`11 → 10`，`beam-free` 掉出）**。 **`085` 的「字节变了但名单没变」本期不再成立 —— 字节判不了名单**（避坑 `373`）。",
        r42)

set_row("Token 羊毛", "`AIHOT` 的「Token 羊毛」",
        "🟡 **第 `24` 期：`¥774`（`+2`）、卡册 `62` 张（`−1`）** —— 钱涨卡跌；八期读数没有稳定关系，**金额被单张高面值卡支配，两个数不能互校**。 本期页内两条带日期的额度（微信小程序 `10` 亿、电信星辰 `10` 亿）已进 `4.1`。",
        r42)

set_row("Antigravity 个人免费档", "`Google Antigravity` 个人免费档",
        "🟢 **逐字 `$0/month`（`182,066` 字节，`+50`）。 免费档仍是 `1` 个模型（`Gemini 4 Hydrogen`）、`Will be removed` `0` 处（第 `2` 期）**；三档名保持。 `Baseline agent quota` 仍无数字（第 `17` 期）。",
        r42)

set_row("ERNIE Base", "百度开源 `ERNIE-5.5-Flash-Base`",
        "🟢 **`060` 期首次登记 · `FP8` 与 `BF16` 双仓。 本期 `7,117` / `2,815`（`+213` / `+116`）、`likes` `359` / `395`（`+1` / `0`）**。 **基座权重面向训练者，不是「拿来就跑」的档**（避坑 `363`）。",
        r42)

set_row("ERNIE Preview", "百度 `ERNIE-5.5-Flash-Preview` 开放权重",
        "🟢 **已开放权重。 三仓 `7,295` / `1,516` / `1,636`（`+1,336` / `+219` / `+289`）、`likes` `546` / `33` / `29`**；`?author=baidu` 仍 `43` 仓。 `Apache-2.0`、`128` 分片。 **`likes : downloads = 0.075 : 1`** —— 下载是点赞的 `13.4` 倍（避坑 `345`）。",
        r42)

set_row("Inkling Mini", "`thinkingmachines/Inkling-2-Mini` 开放权重",
        "🟢 **`264,829` 下载（`+23,094`）、`likes` `7,207`（`+194`）**。 **趋势榜第 `1`（第 `4` 期）**；社区 `unsloth` 的 `GGUF` 版 `4,564,134`，**是官方仓的 `17.2` 倍**（上期 `18.5` 倍）。",
        r42)

set_row("inkling API", "`thinkingmachines/inkling-2-mini` 进入",
        "🟡 **（076 期观测位）端点 `6`、provider `4`、价点 `6` —— 连续第 `6` 期相同**；地板 `Darkbloom` `$0.02625` / `$0.105`，顶档 `PrimeIntellect` `$0.15` / `$0.60`，**`5.71×` 未变**。 ⚠️ `Darkbloom` 的 `status` 本期为 `0`（上期 `-2`）。 **价点是快照，不作趋势**；无 `:free`（第 `15` 天）。",
        r42)

set_row("Inkling Small", "`thinkingmachines/Inkling-2-Small` 开放权重",
        "🟢 **`143,220` 下载（`+11,006`）、`likes` `1,681`（`+11`）**。 **同门 `Mini` 的累计是它的 `1.85` 倍**（上期 `1.83` 倍）。",
        r42)

set_row("Hy4 flash 权重", "腾讯混元 `Hy4 flash` 开放权重",
        "🟢 **（072 期补入）三仓 `gated: false`。 本期 `16,623` / `3,544` / `1,670`（**合计 `21,837`，`+1,204`**）、`likes` `851` / `31` / `25`（`+5` / `0` / `0`）**。 许可 `Apache 2.0` 派生 + `§10`：对外 `MaaS` 过 `$50M` 或 `1` 亿 `MAU` 须另签。",
        r42)

set_row("Hy4 770B", "腾讯混元 `Hy4`（旗舰",
        "🟢 **（075 期补登）三仓 `5,934` / `1,475` / `1,883`（合计 `9,292`，`+665`）、`likes` `372` / `12` / `19`**。 **`BF16` 约 `1.5TB`、`FP8` 约 `770GB` —— 开放≠可本地跑**；量化走 `AngelSlim/Hy4-GGUF`。",
        r42)

set_row("LongCat-2.5", "美团 `LongCat-2.5`",
        "🟢 **已公开。 `downloads` `4,527`（`+189`）、`likes` `289`（`+1`）**。 **同门 `LongCat-2.0` 本期 `2,512`（`−12`）—— 上期 `+13` 只正了一期**；`083` 起定的规矩是「不解释、只记方向」。",
        r42)

set_row("GPT-6.2", "OpenAI `GPT-6.2 Astra`",
        "🟡 **名单 `Plus` / `Pro` / `Enterprise` / `Edu`，`Free` 不在其中。 `OpenRouter` 仍 `8` 条（`4` 个模型 + `4` 条 `:batch`）、无 `:free`（第 `16` 天）**；`chatgpt.com/pricing` 第 `16` 期读不到正文。",
        r42)

set_row("MiniMax 第二版", "`MiniMax H3-Image` `4K` 五折 · 第二版",
        "🟠 **第二版第 `14` 天仍在架（页 `310,966`，`+12` 字节，六个关键词与六档折后价一字未变）。 `1660` 门槛 `2` 处仍在**，`2026-11-18` / `截止` / `结束` 各 `0` 命中。 **三日三值 `+1,959` / `−403` / `+12` 都不是条目变化**（避坑 `343`）；**文案里没有任何日期 —— 不替它排日。**",
        r42)

set_row("Ling", "`inclusionAI` `Ling` 家族",
        "🟠 **（口径更正）`:free` 摘除后本期 `5` 条在目录**（上期实为 `6` 条，漏记 `ling-3.0-flash-vl`）：`ling-3.2-air` `$0.50/$1.00`、`ling-3.1-flash`、`ling-3.0-flash`、`ling-3.0-flash-vl`、`lingsante-3.1-air-vl`。 **本期掉的是 `ling-3.2-flash`（`$0.30/$0.90`）**；`ling-3.0-tiny` 仍未回归。",
        r42, name="🟠 **`inclusionAI` `Ling` 家族 `:free` 摘除（**`5` 条仍在目录 · 本期掉 `ling-3.2-flash` · 权重仓 `MIT`**）**")

set_row("Phai-A1", "范式（`Phai`）`Phai-A1-35B-1M`",
        "🟢 **（073 期补入）`35.1B` 全 `BF16`、`apache-2.0`、`29` 文件、`857` 下载 / `66` 赞（`+35` / `0`）**。 同门 `Phai-M1` 本期 `2,045` 下载 / `12` 赞，`LICENSE` 是 **`LTX-2.x Community License`**（基座 `LTX-2.5`）—— 同门两个许可，不能互套。",
        r42)

# ---- 4.2 补入 4 行（插到表首）
NEW42 = [
    ("| 🟢 **亚马逊 `Ergo` 开放权重（**`1.1T` 总参 / `55B` 激活 / `1M` 上下文 · `MXFP4` `626 GB` 起 · 自有许可可商用**）** "
     "| **无截止日（开放权重；三档精度同时公开）** "
     "| 🟢 **本期发布（官方模型卡 `Release date: December 1, 2026`）。 仓 `created 11/23 19:59Z`、`41` 下载 / `1,060` 赞、`65` 分片；许可允许商用，**但 MaaS 年营收超 `$20M` 须另签**；`Bedrock` `$1`/`$3`，`OpenRouter` 同名条目同价。 **`626 GB` 不是本地能跑。**" + PTR),
    ("| 🟢 **Google DeepMind `CellGemma`（**`Gemma 4 E4B` · 单细胞扰动预测 · `Apache-2.0` · 单卡可跑**）** "
     "| **无截止日（开放权重）** "
     "| 🟢 **本期发布。 仓 `created 9/27`（早 `68` 天）、`36` 下载 / `135` 赞、`5.64` 亿细胞状态训练**；官方称 `32` 项基准全部优于均值基线。 详情接口连续 `3` 次 `429`，读数取列表接口。" + PTR),
    ("| 🟢 **Ai2 `DR Tulu 2`（**`4B` 深度研究智能体 · `Qwen3.5-4B` 基座 · `Apache-2.0`**）** "
     "| **无截止日（开放权重）** "
     "| 🟢 **本期发布（`12/1 23:57` 媒体）。 `0` 下载 / `15` 赞、`created 11/30`**，卡上挂 `web`/`science`/`finance` 三个数据集。 **`DR-Anything` 代码仓未核到，不写「框架已开源」。**" + PTR),
    ("| 🟢 **Debian 推理门户（**`Scaleway` + `Inferact` 两家赞助 · 只给 `DD`/`DM` 的免费推理额度**）** "
     "| **无截止日（按月配额，用完即停）** "
     "| 🟢 **`12/1` 新登记：`Inferact` 加入，提供 `Kimi-K3.1`/`MiniMax-M3.1-Flash`/`DeepSeek-v4.1-flash-1017`；`11/24` `Scaleway` 追加 `50%` 月度配额；月度额度 `11/23` 用完、`12/1` 重启**。 **身份门槛（`DD`/`DM`）+ 月度上限，不是公开免费 API。**" + PTR),
]
for j, row in enumerate(NEW42):
    r42.insert(j, row)
    EDITED.append(("补入 4.2 #%d" % (j + 1), "4.2"))

for r in r42:
    assert len(cells_of(r)) == 3, ("4.2 字段数", len(cells_of(r)), r[:60])

# ------------------------------------------------------------ ③ 回写 sec4（逐行替换，整块 join 不是连续子串）
lines = sec4.split("\n")
ptr41 = [k for k, l in enumerate(lines) if "### 4.1 限时动作" in l][0]
ptr42 = [k for k, l in enumerate(lines) if "### 4.2 常驻权益本期变更" in l][0]
ptrf = [k for k, l in enumerate(lines) if "### ④ 本期第四章脚注" in l][0]

old41 = [l for l in lines[ptr41:ptr42] if l.startswith("|") and not l.startswith("| 活动 |") and not l.startswith("| --- |")]
old42 = [l for l in lines[ptr42:ptrf] if l.startswith("|") and not l.startswith("| 活动 |") and not l.startswith("| --- |")]
assert len(old41) == 66, len(old41)
assert len(old42) == 56, len(old42)
assert len(r41) == 68 and len(r42) == 60, (len(r41), len(r42))

# 4.1：逐行替换 66 条，再在最后一条之后插入新增 2 条
pos41 = [lines.index(x) for x in old41]
for pos, row in zip(pos41, r41[:66]):
    lines[pos] = row
lines[pos41[-1] + 1:pos41[-1] + 1] = r41[66:]

# 4.2：逐行替换 56 条，再在第一条之前插入新增 4 条
pos42 = [lines.index(x) for x in old42]
for pos, row in zip(pos42, r42[4:]):
    lines[pos] = row
lines[pos42[0]:pos42[0]] = r42[:4]
sec4 = "\n".join(lines)
assert len(rows_of(sec4, "### 4.1 限时动作", "### 4.2 常驻权益本期变更")) == 68
assert len(rows_of(sec4, "### 4.2 常驻权益本期变更", "### ④ 本期第四章脚注")) == 60

sec4 = sec4.replace("### 4.1 限时动作（有确切截止日 · 66 条）", "### 4.1 限时动作（有确切截止日 · 68 条）")
sec4 = sec4.replace("### 4.2 常驻权益本期变更（无截止日 · 本期有变化 56 条）",
                    "### 4.2 常驻权益本期变更（无截止日 · 本期有变化 60 条）")
assert "68 条" in sec4 and "本期有变化 60 条" in sec4

sec4 = sec4.replace("全量 196 条移入", "全量 202 条移入")
assert "全量 202 条移入" in sec4
sec4 = sec4.replace("这 `56` 条与总账是同源副本", "这 `60` 条与总账是同源副本")
sec4 = sec4.replace("全量见《[常驻权益总账](常驻权益总账.md)》（`198` 条）",
                    "全量见《[常驻权益总账](常驻权益总账.md)》（`202` 条）")

# ------------------------------------------------------------ ④ 组装
parts = []
for name in ("a", "b", "c"):
    p = WS + ".workbuddy/parts086_" + name + ".md"
    parts.append(io.open(p, encoding="utf-8").read().rstrip("\n"))

md = "\n\n".join(parts) + "\n\n" + sec4
io.open(NEW, "w", encoding="utf-8", newline="\n").write(md)

disk = io.open(NEW, encoding="utf-8").read()
assert "第 086 期" in disk
assert "####" not in disk
for h in ("## 摘要（3 秒版）", "## 一、", "## 二、", "## 三、", "## 四、限时活动与截止时间表",
          "## 五、", "## 六、", "## 七、", "## 八、", "## 九、"):
    assert disk.count(h) == 1, (h, disk.count(h))
assert len(re.findall(r"^### ④ 本期第四章脚注", disk, flags=re.M)) == 1
assert "附录 085" not in disk
assert "FOOT086" in disk
print("written", NEW, len(disk.encode("utf-8")), "bytes")
print("改写 4.1 =", len([e for e in EDITED if e[1] == "4.1"]) - 2,
      "｜4.2 =", len([e for e in EDITED if e[1] == "4.2"]) - 4, "｜补入 = 6")
print("附录指针 =", disk.count("附录 086"))
