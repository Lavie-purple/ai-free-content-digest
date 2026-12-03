# -*- coding: utf-8 -*-
"""组装 087 期 md：新正文（parts a/b/c）+ 086 期的第四章（天数重算 + 行级改写，行数不变 68/60）。

纪律（050–086 沿用）：
  ① 输入取上一期现行文本；② 写出后复读落盘再断言；③ 断言用逐字短语；
  ④ 全表字段数分布断言；⑤ 状态列整体替换；⑥ 单元格不许出现 `|`；
  ⑦ 天数一律由基准日实算（断言带符号）；⑧ 状态列不写「未开始 / 已结束」；
  ⑨ 本期 4.1 68 / 4.2 60 不变（无补入、无归档、无改期）；
  ⑩ `### ④` 只允许出现 1 次。
"""
import io
import re
from datetime import date

WS = "C:/Users/lavie/WorkBuddy/automation-2026-09-14-00-49-15/"
OLD = WS + "AI免费内容与权益速递-第086期-2026-12-02.md"
NEW = WS + "AI免费内容与权益速递-第087期-2026-12-03.md"
PTR = " [附录 087](details.html) |"
TODAY = date(2026, 12, 3)

old = io.open(OLD, encoding="utf-8").read().replace("\r\n", "\n")
i = old.rindex("## 四、限时活动与截止时间表")
sec4 = old[i:]

assert "12/02 17:50 复核" in sec4
sec4 = sec4.replace("## 四、限时活动与截止时间表（正文之后 · 12/02 17:50 复核）",
                    "## 四、限时活动与截止时间表（正文之后 · 12/03 21:30 复核）")
assert "12/03 21:30 复核" in sec4
assert "附录 086" in sec4
sec4 = sec4.replace("附录 086", "附录 087")
assert "附录 086" not in sec4

foot_i = sec4.index("### ④ 本期第四章脚注")
sec4 = sec4[:foot_i] + "### ④ 本期第四章脚注\n\n<!--FOOT087-->\n"


def rows_of(text, start, end):
    a = text.rindex(start)
    b = text.rindex(end)
    return [l for l in text[a:b].split("\n")
            if l.startswith("|") and not l.startswith("| 活动 |") and not l.startswith("| --- |")]


r41 = rows_of(sec4, "### 4.1 限时动作", "### 4.2 常驻权益本期变更")
r42 = rows_of(sec4, "### 4.2 常驻权益本期变更", "### ④ 本期第四章脚注")
print("输入行数：4.1 = %d，4.2 = %d" % (len(r41), len(r42)))
assert len(r41) == 68, ("输入 4.1 行数", len(r41))
assert len(r42) == 60, ("输入 4.2 行数", len(r42))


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
            return "今日（`12/03`）为截止日"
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
        "🔴 **必办（已过 `64` 天，Q04 连续第 `60` 期未决 · 高危窗口第 `51` 天）。 厂商仍只给「9 月底」这一模糊口径，未给确切停服日。 `hunyuan.tencent.com` 本期 **`6,318` 字节（`0` 变化，第 `9` 期同字节）**，仍是 `app-skeleton` 骨架屏（`3` 处），六项关键词各 `0` 命中（第 `19` 期）**；`TokenHub` 两处入口仍无迁移截止。",
        deadline="**2026 年 9 月底**")

set_row("Hy4 flash 限免", "腾讯混元 `Hy4 flash` · `WorkBuddy` 限时免费",
        "🟢 **生效中（口径变更：同一张 `AIHOT` 卡 `11/29` → `12/31`，核实日 `12/3`）。 三仓 `18,743` / `3,835` / `1,766`（`+2,120` / `+291` / `+96`）**；**限免只限 `WorkBuddy` 内的 `Hy4 flash`，`TokenHub` 侧仍是限时 `5` 折、两渠道不联动**。 **卡片不区分「延期」与「新一轮」，只记两次读数**（避坑 `380`）；**官方活动页本期未核**。",
        r41,
        deadline="**`12/31`（`AIHOT` 卡逐字「到 12月31日」 · 距今 `28` 天）**")

set_row("ERNIE 5.5", "百度 `ERNIE 5.5 Flash Preview` 发布",
        "⚪ **已兑现（`11/23 17:00` 上线三仓，已过 `8` 天）。 三仓 `10,418` / `1,807` / `2,279`（**`+3,123` / `+291` / `+643`**）、`likes` `389` / `30` / `26`。 `?author=baidu` 仍 `43` 仓；**`likes` 本期整列重算，只读绝对值、不与上期相减**（避坑 `378`）。",
        r41, deadline="**`11/25` 前（官方逐字 `权重将于11月25日前开源` —— 是「前」不是「当天」；媒体统一写成 `11月25日` · 已过 `8` 天）**")

set_row("Runway Kling", "Runway 平台 `Kling 4.0`",
        "🔴 **已到期（`expiresAt 12/1 05:00Z` ＝ 北京 `12/1 13:00`，已过 `2` 天 `8` 小时）。 长抓 `1,304,572` 字节、`Kling` `18` 处、`25% off` `6` 处、`expiresAt` `2`** —— **跨 `2` 天仍在页，可写「不会随到期自动消失」**；**首抓 `596,015` 字节时 `Kling` `0` 命中，是截断，不是撤下**（避坑 `379`）。 **只在 `Standard` / `Pro`；折扣不是免费。**",
        r41, deadline="**`expiresAt 2026-12-01T05:00:00Z`（＝北京 `12/1 13:00`；文案逐字 `Kling 4.0 generations until November 30` · 已过 `2` 天 `8` 小时）**")

set_row("Runway 企业版", "Runway 企业版",
        "🟠 **生效中（距截止 `28` 天）。 （068 期补入）三个要件缺两个：`up to`（上限不是保底）、条件（`terms` 页此前 `404`）**。 长抓 `1,304,572` 字节，`up to 2 months` **`4` 处**、`Sign by 12/31` **`4` 处**，与上期同值。",
        r41, deadline="**`12/31`（官方逐字 `Sign by 12/31`；`expiresAt 2027-01-01T05:00:00Z` ＝ 北京 `1/1 13:00` · 距今 `28` 天）**")

set_row("Runway Black Friday", "`Runway` `Black Friday 44%`",
        "🔴 **已到期并被摘除（`expiresAt 12/2 08:00Z` ＝ 北京 `12/2 16:00`，已过 `1` 天 `5` 小时）。 `promoBanners` 里这条已不在、`expiresAt` 计数停在 `2`；页里只剩 `bfcmSaleBannerDesktop` / `Mobile` 两条 `i18n` 文案** —— **文案模板 ≠ 在架促销**。 门是「年付首年」，不是生成折扣。",
        r41, deadline="**`expiresAt 2026-12-02T08:00:00Z`（＝北京 `12/2 16:00`；文案日 `Ends Dec 1.` · 已过 `1` 天 `5` 小时）**")

set_row("Antigravity 三模型", "`Google Antigravity` 免费档三个第三方模型",
        "🔴 **已执行（第 `3` 期读数）。 免费档 `Models included` 仍是 `1` 个（`Gemini 4 Hydrogen`）、`Will be removed` `0` 处、页 `182,066` 字节（`0` 变化，第 `2` 期同字节）**。 **`Gemini 3.8 Flash` 仍未回来**；`Baseline agent quota` 仍无数字（第 `18` 期）。 三档改名保持（Individuals / Builders / Developers）。",
        r41, deadline="**`11/30`（官方脚注逐字 `Will be removed on November 30, 2026.` · 已过 `3` 天，本期为执行后第 `3` 期读数）**")

set_row("MiniMax 退役", "MiniMax `M2.5` / `M2.7` 系列退役",
        "⚠️ **两个节点分开算：`11/18` 已过 `15` 天（`M2.5` / `M2.7` 退役）；此后请求被自动改路由**。 ⚠️「自动改路由」对做对比测试的人是硬伤 —— **同一 `prompt` 隔天跑，命中的可能不是同一个模型**。 本期未再取官方公告页。",
        r41, deadline="**`11/18`（两个节点同日：退役 + 自动改路由 · 已过 `15` 天）**")

set_row("M11W4", "智谱 `AutoClaw` 国内站 `M11W4`",
        "⚪ **已收口（`11/29 23:59`，已过 `4` 天）。 页 `48,240` 字节（`0` 变化）。 `M11W5` 第 `12` 期仍 `404`（截至 `12/3 21:30`），博客列表最新仍是 `M11W4`** —— **本周（`11/30`–`12/6`）已过 `4` 天仍无周更，断档第 `4` 天**；**「连续缺席」要等整周过完才可写。**",
        r41, deadline="**`11/29 23:59`（北京时间 · 官方逐字「活动时间 11 月 23 日（周一）00:00— 11 月 29 日（周日）23:59」· 已过 `4` 天）**")

set_row("微信小程序", "🟢 **微信小程序（云开发）送",
        "🟢 **生效中（`AIHOT` 羊毛页，核实日 `11/30`）。 子期限：`hy4-preview` 在 `12/7 00:00` 下线，换模型要在那之前** —— **活动到年底、模型只到 `12/7`，两个日期不是一回事**。",
        r41, deadline="**`12/31`（聚合层逐字「到 `12月31日`」· 距今 `28` 天）**")

set_row("电信星辰", "🟢 **电信星辰 `MaaS` 领 `10` 亿 Token",
        "🟢 **生效中（`AIHOT` 羊毛页，核实日 `11/28`）。 「每账号限一次」+「电脑端核销」两条限制都会卡人**；**权重是开放的（`Apache-2.0`），额度是另一件事**。",
        r41, deadline="**`12/15`（聚合层逐字「到 `12月15日`」· 距今 `12` 天）**")

# ============================== 4.2 ==============================
set_row("OpenRouter 免费档", "OpenRouter 免费档（**官方 API 目录口径",
        "🟢 **全量 `465 → 468`（`+3`）：出 `4` 进 `7`；`:free` `10 → 12`、`prompt=0` `15`、`:batch` `90 → 90`**。 **`recursive/flint-v1.0:free` 出，`flint-v1.1:free` 与别名 `~flint-latest:free` 双进，`particle-1:free` 回归；新增 `:tee` 变体 `4` 条（付费）；`glm-5.3-flash` 零售仍 `$0.15` / `$0.50`。**",
        r42, name="🟢 **OpenRouter 免费档（**官方 API 目录口径 · `468/15/12`**）**")

set_row("OpenCode 免费清单", "`OpenCode` 免费模型清单",
        "🟡 **`109,584` 字节（`0` 变化，第 `2` 期同字节）、免费段 `10` 个唯一 `id`（`11 → 10` 后停住，`beam-free` 未回归）**。 **「字节没变、名单也没变」是第三种形态**（避坑 `373` 的第三个观测）。",
        r42)

set_row("Token 羊毛", "`AIHOT` 的「Token 羊毛」",
        "🟡 **第 `25` 期：`¥773`（`−1`）、卡册 `65` 张（`+3`）** —— 钱跌卡涨；九期读数没有稳定关系，**金额被单张高面值卡支配，两个数不能互校**。 新挂两张带日期卡：`ScaleDown` 五款模型 `12/31`、`TRAE Kuka-T` `12/17`（见第三章）。",
        r42)

set_row("Antigravity 个人免费档", "`Google Antigravity` 个人免费档",
        "🟢 **逐字 `$0/month`（`182,066` 字节，`0` 变化）。 免费档仍是 `1` 个模型（`Gemini 4 Hydrogen`）、`Will be removed` `0` 处（第 `3` 期）**；三档名保持。 `Baseline agent quota` 仍无数字（第 `18` 期）。",
        r42)

set_row("ERNIE Base", "百度开源 `ERNIE-5.5-Flash-Base`",
        "🟢 **`060` 期首次登记 · `FP8` 与 `BF16` 双仓。 本期 `7,791` / `3,239`（`+674` / `+424`）、`likes` `318` / `51`（整列重算，只读绝对值）**。 **基座权重面向训练者，不是「拿来就跑」的档**（避坑 `363`）。",
        r42)

set_row("ERNIE Preview", "百度 `ERNIE-5.5-Flash-Preview` 开放权重",
        "🟢 **已开放权重。 三仓 `10,418` / `1,807` / `2,279`（`+3,123` / `+291` / `+643`）、`likes` `389` / `30` / `26`**；`?author=baidu` 仍 `43` 仓。 `Apache-2.0`、`128` 分片。 **`likes` 本期只读绝对值。**",
        r42)

set_row("Inkling Mini", "`thinkingmachines/Inkling-2-Mini` 开放权重",
        "🟢 **`300,528` 下载（`+35,699`，占十五仓总增量 `50.8%`）、`likes` `3,957`（只读绝对值）**。 **趋势榜第 `3`**；社区 `unsloth` 的 `GGUF` 版 `5,151,924`，**是官方仓的 `17.1` 倍**（上期 `17.2` 倍）。",
        r42)

set_row("inkling API", "`thinkingmachines/inkling-2-mini` 进入",
        "🟡 **（076 期观测位）端点 `6`、provider `4`、价点 `6` —— 连续第 `7` 期相同**；地板 `Darkbloom` `$0.02625` / `$0.105`，顶档 `PrimeIntellect` `$0.15` / `$0.60`，**`5.71×` 未变**。 六个端点 `status` 全为 `0`。 **价点是快照，不作趋势**；无 `:free`（第 `16` 天）。",
        r42)

set_row("Inkling Small", "`thinkingmachines/Inkling-2-Small` 开放权重",
        "🟢 **`159,878` 下载（`+16,658`）、`likes` `652`（只读绝对值）**。 **同门 `Mini` 的累计是它的 `1.88` 倍**（上期 `1.85` 倍）。",
        r42)

set_row("Hy4 flash 权重", "腾讯混元 `Hy4 flash` 开放权重",
        "🟢 **（072 期补入）三仓 `gated: false`。 本期 `18,743` / `3,835` / `1,766`（**合计 `24,344`，`+2,507`**）、`likes` `552` / `28` / `25`（只读绝对值）**。 许可 `Apache 2.0` 派生 + `§10`：对外 `MaaS` 过 `$50M` 或 `1` 亿 `MAU` 须另签。",
        r42)

set_row("Hy4 770B", "腾讯混元 `Hy4`（旗舰",
        "🟢 **（075 期补登）两仓 `Hy4` / `Hy4-base` 为 `6,894` / `1,575`（合计 `8,469`，`+736`）、`likes` `165` / `11`；同门 `Hy4-preview` 另计 `10,004` / `551`**。 **`BF16` 约 `1.5TB`、`FP8` 约 `770GB` —— 开放≠可本地跑**；量化走 `AngelSlim/Hy4-GGUF`。",
        r42)

set_row("LongCat-2.5", "美团 `LongCat-2.5`",
        "🟢 **已公开。 `downloads` `4,947`（`+420`）、`likes` `142`（只读绝对值）**。 **同门 `LongCat-2.0` 本期 `2,490`（`−22`）—— 第二次转负**；`083` 起定的规矩是「不解释、只记方向」。",
        r42)

set_row("GPT-6.2", "OpenAI `GPT-6.2 Astra`",
        "🟡 **名单 `Plus` / `Pro` / `Enterprise` / `Edu`，`Free` 不在其中。 `OpenRouter` 仍 `8` 条（`4` 个模型 + `4` 条 `:batch`）、无 `:free`（第 `17` 天）**；`chatgpt.com/pricing` 第 `17` 期读不到正文。",
        r42)

set_row("MiniMax 第二版", "`MiniMax H3-Image` `4K` 五折 · 第二版",
        "🟠 **第二版第 `15` 天仍在架（页 `313,103`，`+2,137` 字节，六个关键词与六档折后价一字未变）。 `1660` 门槛 `2` 处仍在**，`2026-11-18` / `截止` / `结束` 各 `0` 命中。 **四日四值 `+1,959` / `−403` / `+12` / `+2,137` 都不是条目变化**（避坑 `343`）；**文案里没有任何日期 —— 不替它排日。**",
        r42)

set_row("Ling", "`inclusionAI` `Ling` 家族",
        "🟠 **`:free` 摘除后本期 `5` 条在目录**：`ling-3.2-air` `$0.50/$1.00`、`ling-3.1-flash`、`ling-3.0-flash`、`ling-3.0-flash-vl`、`lingsante-3.1-air-vl`。 **本期无进出**；`ling-3.2-flash` 与 `ling-3.0-tiny` 均未回归。",
        r42, name="🟠 **`inclusionAI` `Ling` 家族 `:free` 摘除（**`5` 条仍在目录 · 本期无进出 · 权重仓 `MIT`**）**")

set_row("Phai-A1", "范式（`Phai`）`Phai-A1-35B-1M`",
        "🟢 **（073 期补入）`35.1B` 全 `BF16`、`apache-2.0`、`29` 文件、`897` 下载 / `46` 赞（只读绝对值）**。 同门 `Phai-M1` 本期 `2,181` 下载 / `12` 赞，`LICENSE` 是 **`LTX-2.x Community License`**（基座 `LTX-2.5`）—— 同门两个许可，不能互套。",
        r42)

set_row("Ergo", "亚马逊 `Ergo` 开放权重",
        "🟢 **主仓 `10,312` 下载（`41 → 10,312`，约 `251×`）/ `1,838` 赞；四仓合计 `15,438`**。 **`lastModified 12/2 17:52Z`，权重仍在补文件**；许可允许商用，**但 MaaS 年营收超 `$20M` 须另签**；`Bedrock` `$1`/`$3`，`OpenRouter` 同名条目同价。 **四仓分精度，主仓只占 `66.8%`。**",
        r42)

set_row("Unlimited-SVG", "百度文心 `Unlimited-SVG` 开放权重",
        "🟢 **生效中（第 `3` 期）。 `downloads 20,060`（`+19,854`）/ `likes 1,480`（只读绝对值）、`19` 文件、`MIT`、单分片** —— **「赞多下载少」本期彻底翻转：下载已是点赞的 `13.6` 倍**。 总参未读出，不写；`lastModified` 仍是 `12/1 10:09Z`。",
        r42)

set_row("AutoClaw 小红书", "智谱 `AutoClaw` 小红书分享活动",
        "🟢 **生效中（第 `4` 天）。 每人限一次、笔记须保持公开；`10M` 是周福利的 `1/10`**。 **同站周更 `M11W5` 第 `12` 期 `404`（本周已过 `4` 天）、`M11W4` 已收口 —— 这条分享活动是当前唯一在架的领额度入口。**",
        r42)

for r in r42:
    assert len(cells_of(r)) == 3, ("4.2 字段数", len(cells_of(r)), r[:60])

# ------------------------------------------------------------ ③ 回写 sec4（逐行替换）
lines = sec4.split("\n")
ptr41 = [k for k, l in enumerate(lines) if "### 4.1 限时动作" in l][0]
ptr42 = [k for k, l in enumerate(lines) if "### 4.2 常驻权益本期变更" in l][0]
ptrf = [k for k, l in enumerate(lines) if "### ④ 本期第四章脚注" in l][0]

old41 = [l for l in lines[ptr41:ptr42] if l.startswith("|") and not l.startswith("| 活动 |") and not l.startswith("| --- |")]
old42 = [l for l in lines[ptr42:ptrf] if l.startswith("|") and not l.startswith("| 活动 |") and not l.startswith("| --- |")]
assert len(old41) == 68, len(old41)
assert len(old42) == 60, len(old42)
assert len(r41) == 68 and len(r42) == 60, (len(r41), len(r42))

pos41 = [lines.index(x) for x in old41]
for pos, row in zip(pos41, r41):
    lines[pos] = row
pos42 = [lines.index(x) for x in old42]
for pos, row in zip(pos42, r42):
    lines[pos] = row
sec4 = "\n".join(lines)
assert len(rows_of(sec4, "### 4.1 限时动作", "### 4.2 常驻权益本期变更")) == 68
assert len(rows_of(sec4, "### 4.2 常驻权益本期变更", "### ④ 本期第四章脚注")) == 60

sec4 = sec4.replace("### 4.1 限时动作（有确切截止日 · 68 条）", "### 4.1 限时动作（有确切截止日 · 68 条）")
sec4 = sec4.replace("全量 202 条移入", "全量 202 条移入")
assert "全量 202 条移入" in sec4

# ------------------------------------------------------------ ④ 组装
parts = []
for name in ("a", "b", "c"):
    p = WS + ".workbuddy/parts087_" + name + ".md"
    parts.append(io.open(p, encoding="utf-8").read().rstrip("\n"))

md = "\n\n".join(parts) + "\n\n" + sec4
io.open(NEW, "w", encoding="utf-8", newline="\n").write(md)

disk = io.open(NEW, encoding="utf-8").read()
assert "第 087 期" in disk
assert "####" not in disk
for h in ("## 摘要（3 秒版）", "## 一、", "## 二、", "## 三、", "## 四、限时活动与截止时间表",
          "## 五、", "## 六、", "## 七、", "## 八、", "## 九、"):
    assert disk.count(h) == 1, (h, disk.count(h))
assert len(re.findall(r"^### ④ 本期第四章脚注", disk, flags=re.M)) == 1
assert "附录 086" not in disk
assert "FOOT087" in disk
print("written", NEW, len(disk.encode("utf-8")), "bytes")
print("改写 4.1 =", len([e for e in EDITED if e[1] == "4.1"]),
      "｜4.2 =", len([e for e in EDITED if e[1] == "4.2"]))
print("附录指针 =", disk.count("附录 087"))
