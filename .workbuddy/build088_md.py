# -*- coding: utf-8 -*-
"""组装 088 期 md：新正文（parts a/b/c）+ 087 期的第四章（天数重算 + 行级改写，行数不变 68/60）。

纪律（050–087 沿用）：
  ① 输入取上一期现行文本；② 写出后复读落盘再断言；③ 断言用逐字短语；
  ④ 全表字段数分布断言；⑤ 状态列整体替换；⑥ 单元格不许出现 `|`；
  ⑦ 天数一律由基准日实算（断言带符号）；⑧ 状态列不写「未开始 / 已结束」；
  ⑨ 本期 4.1 68 / 4.2 60 不变（无补入、无归档、无改期）；
  ⑩ `### ④` 只允许出现 1 次；
  ⑪ **带小时的倒计时不能靠 `fix_days` 推**（它只加减小数天数，小时位不会动）→ 四个表达式单独覆写。
"""
import io
import re
from datetime import date

WS = "C:/Users/lavie/WorkBuddy/automation-2026-09-14-00-49-15/"
OLD = WS + "AI免费内容与权益速递-第087期-2026-12-03.md"
NEW = WS + "AI免费内容与权益速递-第088期-2026-12-04.md"
PTR = " [附录 088](details.html) |"
TODAY = date(2026, 12, 4)

old = io.open(OLD, encoding="utf-8").read().replace("\r\n", "\n")
i = old.rindex("## 四、限时活动与截止时间表")
sec4 = old[i:]

assert "12/03 21:30 复核" in sec4
sec4 = sec4.replace("## 四、限时活动与截止时间表（正文之后 · 12/03 21:30 复核）",
                    "## 四、限时活动与截止时间表（正文之后 · 12/04 14:00 复核）")
assert "12/04 14:00 复核" in sec4
assert "附录 087" in sec4
sec4 = sec4.replace("附录 087", "附录 088")
assert "附录 087" not in sec4

foot_i = sec4.index("### ④ 本期第四章脚注")
sec4 = sec4[:foot_i] + "### ④ 本期第四章脚注\n\n<!--FOOT088-->\n"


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
            return "今日（`12/04`）为截止日"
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

# ------------------------------------------------------------ ①-b 带小时的四条单独覆写
HOUR_FIX = [
    ("已过 `2` 天 `5` 小时", "已过 `1` 天 `22` 小时"),   # Runway Black Friday
    ("已过 `3` 天 `8` 小时", "已过 `3` 天 `1` 小时"),    # Runway Kling
    ("距今 `2` 天 `2` 小时", "距今 `2` 天 `10` 小时"),   # hy4-preview 12/7 00:00
    ("距今 `6` 天 `3` 小时", "距今 `6` 天 `11` 小时"),   # Runware pruna
]
for bucket in (r41, r42):
    for k, row in enumerate(bucket):
        new = row
        for a_s, b_s in HOUR_FIX:
            if a_s in new:
                new = new.replace(a_s, b_s)
        if new != row:
            bucket[k] = new
            print("  小时改写：", b_s)
assert not any("已过 `2` 天 `5` 小时" in r for r in r41 + r42)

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
        "🔴 **必办（已过 `65` 天，Q04 连续第 `61` 期未决 · 高危窗口第 `52` 天）。 厂商仍只给「9 月底」这一模糊口径，未给确切停服日。 `hunyuan.tencent.com` 本期 **`6,318` 字节（`0` 变化，第 `10` 期同字节）**，仍是 `app-skeleton` 骨架屏（`3` 处），六项关键词各 `0` 命中（第 `20` 期）**；`TokenHub` 两处入口仍无迁移截止。",
        deadline="**2026 年 9 月底**")

set_row("Hy4 flash 限免", "腾讯混元 `Hy4 flash` · `WorkBuddy` 限时免费",
        "🟢 **生效中（`AIHOT` 卡核实时点仍是 `12/3 01:09Z`，本期未刷新 —— 属于「没有新读数」，不是「读数变了」）。 三仓 `18,743` / `3,835` / `1,766`（`0` 变化）、`likes` `584` / `28` / `25`**；**官方页核不到：`workbuddy.tencent.com` 是 `17,671` 字节 `SPA` 壳、`workbuddy.ai` `20,229` 字节，九个关键词各 `0` 命中**（第五章第 `4` 条）。",
        r41,
        deadline="**`12/31`（`AIHOT` 卡逐字「到 12月31日」 · 距今 `27` 天）**")

set_row("ERNIE 5.5", "百度 `ERNIE 5.5 Flash Preview` 发布",
        "⚪ **已兑现（`11/23 17:00` 上线三仓，已过 `9` 天）。 三仓 `10,418` / `1,807` / `2,279`（`0` 变化）、`likes` `425` / `30` / `26`。 `?author=baidu` 仍 `43` 仓**；**下载整列冻结、点赞整列上涨**（见第三章第 `1` 条）。",
        r41, deadline="**`11/25` 前（官方逐字 `权重将于11月25日前开源` —— 是「前」不是「当天」；媒体统一写成 `11月25日` · 已过 `9` 天）**")

set_row("Runway Kling", "Runway 平台 `Kling 4.0`",
        "🔴 **已到期（`expiresAt 12/1 05:00Z` ＝ 北京 `12/1 13:00`，已过 `3` 天 `1` 小时）。 长抓 `1,305,302` 字节、`Kling` `18`、`25% off` `6`、`expiresAt` `2`** —— **跨 `3` 天仍在页，可写「不会随到期自动消失」**；**本期首抓 `791,379` 字节 `0` 命中，是截断（第 `3` 次）**（避坑 `384`）。 **折扣不是免费。**",
        r41, deadline="**`expiresAt 2026-12-01T05:00:00Z`（＝北京 `12/1 13:00`；文案逐字 `Kling 4.0 generations until November 30` · 已过 `3` 天 `1` 小时）**")

set_row("Runway 企业版", "Runway 企业版",
        "🟠 **生效中（距截止 `27` 天）。 （068 期补入）三个要件缺两个：`up to`（上限不是保底）、条件（`terms` 页此前 `404`）**。 长抓 `1,305,302` 字节，`up to 2 months` **`4` 处**、`Sign by 12/31` **`4` 处**，与上期同值。",
        r41, deadline="**`12/31`（官方逐字 `Sign by 12/31`；`expiresAt 2027-01-01T05:00:00Z` ＝ 北京 `1/1 13:00` · 距今 `27` 天）**")

set_row("Runway Black Friday", "`Runway` `Black Friday 44%`",
        "🔴 **已到期并被摘除（`expiresAt 12/2 08:00Z` ＝ 北京 `12/2 16:00`，已过 `1` 天 `22` 小时）。 `promoBanners` 本期仍是 `3` 条（企业版 / `How I AI` / `Kling`），这条不在其中；页里只剩 `bfcmSaleBannerDesktop` / `Mobile` 两条 `i18n` 文案** —— **文案模板 ≠ 在架促销**。",
        r41, deadline="**`expiresAt 2026-12-02T08:00:00Z`（＝北京 `12/2 16:00`；文案日 `Ends Dec 1.` · 已过 `1` 天 `22` 小时）**")

set_row("Antigravity 三模型", "`Google Antigravity` 免费档三个第三方模型",
        "🔴 **已执行（第 `4` 期读数）。 免费档 `Models included` 仍是 `1` 个（`Gemini 4 Hydrogen`）、`Will be removed` `0` 处、页 `181,988` 字节（`−78`，首次非零变化）**。 **`Gemini 3.8 Flash` 仍未回来**；`Baseline agent quota` 仍无数字（第 `19` 期）。",
        r41, deadline="**`11/30`（官方脚注逐字 `Will be removed on November 30, 2026.` · 已过 `4` 天，本期为执行后第 `4` 期读数）**")

set_row("MiniMax 退役", "MiniMax `M2.5` / `M2.7` 系列退役",
        "⚠️ **两个节点分开算：`11/18` 已过 `16` 天（`M2.5` / `M2.7` 退役）；此后请求被自动改路由**。 ⚠️「自动改路由」对做对比测试的人是硬伤 —— **同一 `prompt` 隔天跑，命中的可能不是同一个模型**。 本期未再取官方公告页。",
        r41, deadline="**`11/18`（两个节点同日：退役 + 自动改路由 · 已过 `16` 天）**")

set_row("M11W4", "智谱 `AutoClaw` 国内站 `M11W4`",
        "⚪ **已收口（`11/29 23:59`，已过 `5` 天）。 页 `48,240` 字节（`0` 变化）。 `M11W5` 第 `13` 期仍 `404`（截至 `12/4 14:00`），博客列表最新仍是 `M11W4`** —— **本周（`11/30`–`12/6`）已过 `5` 天仍无周更，断档第 `5` 天**；**整周 `12/6` 结束才可写「连续缺席」。**",
        r41, deadline="**`11/29 23:59`（北京时间 · 官方逐字「活动时间 11 月 23 日（周一）00:00— 11 月 29 日（周日）23:59」· 已过 `5` 天）**")

set_row("微信小程序", "🟢 **微信小程序（云开发）送",
        "🟢 **生效中（`AIHOT` 羊毛页，核实日 `11/30`）。 子期限：`hy4-preview` 在 `12/7 00:00` 下线（距今 `2` 天 `10` 小时），换模型要在那之前** —— **活动到年底、模型只到 `12/7`，两个日期不是一回事**。",
        r41, deadline="**`12/31`（聚合层逐字「到 `12月31日`」· 距今 `27` 天）**")

set_row("电信星辰", "🟢 **电信星辰 `MaaS` 领 `10` 亿 Token",
        "🟢 **生效中（`AIHOT` 卡核实日 `12/2`）。 第二条免费渠道本期补上：硅基流动 `12/1` 公告逐字「即日起至 12 月 15 日……免费调用」，`12/16`–`12/20` 转 `2` 折** —— **两条渠道同一天结束免费，不是巧合**；「每账号限一次」+「电脑端核销」仍会卡人。",
        r41, deadline="**`12/15`（聚合层逐字「到 `12月15日`」· 距今 `11` 天）**")

# ============================== 4.2 ==============================
set_row("OpenRouter 免费档", "OpenRouter 免费档（**官方 API 目录口径",
        "🟢 **第 `2` 期 `468`（`0` 变化）：出 `1` 进 `1`；`:free` `12`、`prompt=0` `15`、`:batch` `90`（第 `3` 期）、`:tee` `4` 全部未动**。 **`minimax/minimax-m4` 进（`12/3 23:24` 北京、`1M`、`$0.8`/`$3.1`）、`tngtech/deepseek-r1t2-chimera` 出；但价目动了 `12` 条**（`ling-3.1-flash` 输入 `4×`、`sakana-namazu` `2×`、`ripple-65b` `2×`）—— **总量不变、价格变，两个维度分开记**。",
        r42)

set_row("OpenCode 免费清单", "`OpenCode` 免费模型清单",
        "🟡 **`109,584` 字节（`0` 变化，第 `3` 期同字节）、免费段 `10` 个唯一 `id`（与上期逐字相同，`beam-free` 未回归）**。 **「字节没变、名单也没变」第 `3` 期 —— 这个页面已三周没动。**",
        r42)

set_row("Token 羊毛", "`AIHOT` 的「Token 羊毛」",
        "🟡 **第 `26` 期：`¥773`（`0`）、项目 `67` 项 / 卡册 `67` 张（`+2`）** —— 钱不动、卡加两张：**硅基流动 `Xing4.1-Preview` 限免（`12/15` 止）**、**`TRAE` 邀请双方各 `500` 积分（`12/7 00:00` 止）**，下架 `MobileClaw` 每日 `1M` 一张。 **金额只对可折价卡求和，两个数不互校。**",
        r42)

set_row("Antigravity 个人免费档", "`Google Antigravity` 个人免费档",
        "🟢 **逐字 `$0/month`（`181,988` 字节，`−78`，第 `4` 期首次非零变化）。 免费档仍是 `1` 个模型（`Gemini 4 Hydrogen`）、`Will be removed` `0` 处（第 `4` 期）**；三档名保持。 `Baseline agent quota` 仍无数字（第 `19` 期）。",
        r42)

set_row("ERNIE Base", "百度开源 `ERNIE-5.5-Flash-Base`",
        "🟢 **`060` 期首次登记 · `FP8` 与 `BF16` 双仓。 本期 `7,791` / `3,239`（`0` 变化）、`likes` `318` / `51`（只读绝对值）**。 **基座权重面向训练者，不是「拿来就跑」的档**（避坑 `363`）。",
        r42)

set_row("ERNIE Preview", "百度 `ERNIE-5.5-Flash-Preview` 开放权重",
        "🟢 **已开放权重。 三仓 `10,418` / `1,807` / `2,279`（`0` 变化）、`likes` `425` / `30` / `26`**；`?author=baidu` 仍 `43` 仓。 `Apache-2.0`、`128` 分片。 **下载冻结、点赞上涨（见第三章第 `1` 条）。**",
        r42)

set_row("Inkling Mini", "`thinkingmachines/Inkling-2-Mini` 开放权重",
        "🟢 **`300,528` 下载（`0` 变化）、`likes` `4,058`（`+101`）**。 **趋势榜第 `3`**；社区 `unsloth` 的 `GGUF` 版 `5,151,924`，**是官方仓的 `17.2` 倍**。 **同门 `Small` 的 `1.88` 倍不变。**",
        r42)

set_row("inkling API", "`thinkingmachines/inkling-2-mini` 进入",
        "🟡 **（076 期观测位）端点 `6`、provider `4`、价点 `6` —— 第 `8` 期相同**；地板 `Darkbloom` `$0.02625` / `$0.105`，顶档 `PrimeIntellect` `$0.15` / `$0.60`，**`5.71×` 未变**。 **六个端点里首次出现一个 `status: -2`**，其余 `0`。 **价点是快照，不作趋势**；无 `:free`（第 `17` 天）。",
        r42)

set_row("Inkling Small", "`thinkingmachines/Inkling-2-Small` 开放权重",
        "🟢 **`159,878` 下载（`0` 变化）、`likes` `660`（`+8`）**。 **同门 `Mini` 的累计仍是它的 `1.88` 倍**；`lastModified` 仍停 `11/20 14:09Z`。",
        r42)

set_row("Hy4 flash 权重", "腾讯混元 `Hy4 flash` 开放权重",
        "🟢 **（072 期补入）三仓 `gated: false`。 本期 `18,743` / `3,835` / `1,766`（合计 `24,344`，`0` 变化）、`likes` `584` / `28` / `25`（合计 `637`，`+32`）**。 许可 `Apache 2.0` 派生 + `§10`：对外 `MaaS` 过 `$50M` 或 `1` 亿 `MAU` 须另签。",
        r42)

set_row("Hy4 770B", "腾讯混元 `Hy4`（旗舰",
        "🟢 **（075 期补登）两仓 `Hy4` / `Hy4-base` 为 `6,894` / `1,575`（合计 `8,469`，`0` 变化）、`likes` `167` / `11`**。 **`BF16` 约 `1.5TB`、`FP8` 约 `770GB` —— 开放≠可本地跑**；量化走 `AngelSlim/Hy4-GGUF`。",
        r42)

set_row("LongCat-2.5", "美团 `LongCat-2.5`",
        "🟢 **已公开。 `downloads` `4,947`（`0` 变化）、`likes` `142`（`0`）**。 **同门 `LongCat-2.0` 本期 `2,490`（`0`）、`likes` `285`（`0`）—— 第一次两个字段同时不动**；`083` 起定的规矩是「不解释、只记方向」。",
        r42)

set_row("Phai-A1", "范式（`Phai`）`Phai-A1-35B-1M`",
        "🟢 **（073 期补入）`35.1B` 全 `BF16`、`apache-2.0`、`29` 文件、`897` 下载 / `46` 赞（`0` 变化，只读绝对值）**。 同门 `Phai-M1` 本期 `2,181` 下载 / `12` 赞（`0`），`LICENSE` 是 **`LTX-2.x Community License`**（基座 `LTX-2.5`）—— 同门两个许可，不能互套。",
        r42)

set_row("Ergo", "亚马逊 `Ergo` 开放权重",
        "🟢 **四仓 `10,312` / `2,097` / `1,941` / `1,088`（下载全 `0` 变化）、`likes` `2,073` / `131` / `47` / `35`（合计 `2,286`，`+271`）**。 **`lastModified 12/4 03:30Z`，权重仍在补文件**；许可允许商用，**但 MaaS 年营收超 `$20M` 须另签**；`Bedrock` `$1`/`$3`。 **跑分不替它算。**",
        r42)

set_row("Unlimited-SVG", "百度文心 `Unlimited-SVG` 开放权重",
        "🟢 **生效中（第 `4` 期）。 `downloads 20,060`（`0` 变化）/ `likes 1,636`（`+156`，只读绝对值）、`19` 文件、`MIT`、单分片** —— **下载已冻结、点赞仍在涨**；`lastModified` 仍是 `12/1 10:09Z`。 总参未读出，不写。",
        r42)

set_row("AutoClaw 小红书", "智谱 `AutoClaw` 小红书分享活动",
        "🟢 **生效中（第 `5` 天）。 每人限一次、笔记须保持公开；`10M` 是周福利的 `1/10`**。 **同站周更 `M11W5` 第 `13` 期 `404`（本周已过 `5` 天）、`M11W4` 已收口 —— 这条分享活动是当前唯一在架的领额度入口。**",
        r42)

set_row("MiniMax 第二版", "`MiniMax H3-Image` `4K` 五折 · 第二版",
        "🟠 **第二版第 `16` 天仍在架（页 `313,054`，`−49` 字节，六个关键词与六档折后价一字未变）。 `1660` 门槛 `2` 处仍在**，`2026-11-18` / `截止` / `结束` 各 `0` 命中。 **五日五值 `+1,959` / `−403` / `+12` / `+2,137` / `−49` 都不是条目变化**（避坑 `343`）；**文案里没有任何日期 —— 不替它排日。**",
        r42)

set_row("Ling", "`inclusionAI` `Ling` 家族",
        "🟠 **`:free` 摘除后本期 `5` 条在目录**：`ling-3.2-air` `$0.50/$1.00`、`ling-3.1-flash`（**本期上调到 `$0.30/$0.90`**）、`ling-3.0-flash`、`ling-3.0-flash-vl`、`lingsante-3.1-air-vl`。 **无进出**；`ling-3.2-flash` 与 `ling-3.0-tiny` 均未回归。",
        r42)

set_row("GPT-6.2", "OpenAI `GPT-6.2 Astra`",
        "🟡 **名单 `Plus` / `Pro` / `Enterprise` / `Edu`，`Free` 不在其中。 `OpenRouter` 仍 `8` 条（`4` 个模型 + `4` 条 `:batch`）、无 `:free`（第 `18` 天）**；`chatgpt.com/pricing` 连续读不到正文。",
        r42)

set_row("Qwen4-Max", "🟡 **阿里 `Qwen4-Max` 发布",
        "🟡 **承诺已兑现：`Qwen4-35B-A3B` `apache-2.0`、`35B`/`3B`、`1M`、`33` 分片、`12/3 10:45` 建仓（早于 `087` 截止 `10` 小时 `45` 分，上期漏报，见第五章第 `3` 条）**。 `OpenRouter` 端点价 `$1.425` / `$4.275` ＝ 官方价 `0.95` 倍且 `discount: 0` —— **两套报价并排、不合并**。",
        r42,
        deadline="**无截止日（付费旗舰；小尺寸 `Qwen4` 已开源 —— 型号与许可证见状态列）**")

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

assert "全量 202 条移入" in sec4

# ------------------------------------------------------------ ④ 组装
parts = []
for name in ("a", "b", "c"):
    p = WS + ".workbuddy/parts088_" + name + ".md"
    parts.append(io.open(p, encoding="utf-8").read().rstrip("\n"))

md = "\n\n".join(parts) + "\n\n" + sec4
io.open(NEW, "w", encoding="utf-8", newline="\n").write(md)

disk = io.open(NEW, encoding="utf-8").read()
assert "第 088 期" in disk
assert "####" not in disk
for h in ("## 摘要（3 秒版）", "## 一、", "## 二、", "## 三、", "## 四、限时活动与截止时间表",
          "## 五、", "## 六、", "## 七、", "## 八、", "## 九、"):
    assert disk.count(h) == 1, (h, disk.count(h))
assert len(re.findall(r"^### ④ 本期第四章脚注", disk, flags=re.M)) == 1
assert "附录 087" not in disk
assert "FOOT088" in disk
print("written", NEW, len(disk.encode("utf-8")), "bytes")
print("改写 4.1 =", len([e for e in EDITED if e[1] == "4.1"]),
      "｜4.2 =", len([e for e in EDITED if e[1] == "4.2"]))
print("附录指针 =", disk.count("附录 088"))
