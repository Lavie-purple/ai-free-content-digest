# -*- coding: utf-8 -*-
"""组装 092 期 md：新正文（parts092_a）+ 091 期第四章（天数重算 + 行级改写，行数不变 68/60）。

纪律（沿用 091，另加本期新规）：
  ① 输入取上一期现行文本；② 写出后复读落盘再断言；③ 断言用逐字短语；
  ④ 全表字段数分布断言；⑤ 状态列整体替换；⑥ 单元格不许出现 `|`；
  ⑦ 天数一律由基准日实算；⑧ 带小时的表达式先占位、再单独覆写；
  ⑨ 期数计数器整体 +1（Anthropic 政策那一行的「第 1 天」是历史文本，排除）。
"""
import io
import re
from datetime import date

WS = "C:/Users/lavie/WorkBuddy/automation-2026-09-14-00-49-15/"
OLD = WS + "AI免费内容与权益速递-第091期-2026-12-07.md"
NEW = WS + "AI免费内容与权益速递-第092期-2026-12-08.md"
BODY = WS + ".workbuddy/parts092_a.md"
PTR = " [附录 092](details.html) |"
TODAY = date(2026, 12, 8)

body = io.open(BODY, encoding="utf-8").read().replace("\r\n", "\n")
assert body.startswith("# AI 免费内容与权益速递 · 第 092 期")

old = io.open(OLD, encoding="utf-8").read().replace("\r\n", "\n")
i = old.rindex("## 四、限时活动与截止时间表")
sec4 = old[i:]

assert "12/07 19:38 复核" in sec4
sec4 = sec4.replace("## 四、限时活动与截止时间表（正文之后 · 12/07 19:38 复核）",
                    "## 四、限时活动与截止时间表（正文之后 · 12/08 09:06 复核）")
assert "12/08 09:06 复核" in sec4
assert "附录 091" in sec4
sec4 = sec4.replace("附录 091", "附录 092")
assert "附录 091" not in sec4

foot_i = sec4.index("### ④ 本期第四章脚注")
sec4 = sec4[:foot_i] + "### ④ 本期第四章脚注\n\n<!--FOOT092-->\n"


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


# ------------------------------------------------------------ ① 带小时的表达式先占位
PH = {
    "已过 `6` 天 `6` 小时": "@@KL@@",
    "已过 `5` 天 `3` 小时": "@@BF@@",
    "距今 `22` 天 `4` 小时": "@@HY3@@",
}
cnt = {k: 0 for k in PH}
for bucket in (r41, r42):
    for k, row in enumerate(bucket):
        new = row
        for a_s, tag in PH.items():
            cnt[a_s] += new.count(a_s)
            new = new.replace(a_s, tag)
        bucket[k] = new
print("占位计数：", cnt)
assert cnt["已过 `6` 天 `6` 小时"] == 2
assert cnt["已过 `5` 天 `3` 小时"] == 2
assert cnt["距今 `22` 天 `4` 小时"] == 1

# ------------------------------------------------------------ ② 期数计数器 +1（窗口只跨一天，各计数一律 +1）
EXCLUDE_PREFIX = "Anthropic 新版使用政策"
CNT = re.compile(r"第\s*`(\d+)`\s*(期|天|次)")
bumped = 0
for bucket in (r41, r42):
    for k, row in enumerate(bucket):
        if EXCLUDE_PREFIX in name_of(row):
            continue
        new, n = CNT.subn(lambda m: "第 `%d` %s" % (int(m.group(1)) + 1, m.group(2)), row)
        if n:
            bucket[k] = new
            bumped += n
print("期数计数器 +1 处数 =", bumped)

# ------------------------------------------------------------ ③ 天数带符号重算
TOK = re.compile(r"(距截止|已过|距今|距承诺日)\s*`?(\d+)`?\s*天")


def fix_days(st):
    def rep(m):
        label, n = m.group(1), int(m.group(2))
        if label == "已过":
            return "已过 `%d` 天" % (n + 1)
        n -= 1
        if n > 0:
            return "%s `%d` 天" % (label, n)
        if n == 0:
            return "今日（`12/08`）为截止日"
        return "已过 `%d` 天" % (-n)
    return TOK.sub(rep, st)


changed = 0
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

# ------------------------------------------------------------ ④ 还原占位（12/8 09:06 实算）
RESTORE = {
    "@@KL@@": "已过 `6` 天 `20` 小时",    # 12/1 13:00
    "@@BF@@": "已过 `5` 天 `17` 小时",    # 12/2 16:00
    "@@HY3@@": "距今 `21` 天 `14` 小时",  # 12/30 00:00
}
for bucket in (r41, r42):
    for k, row in enumerate(bucket):
        new = row
        for tag, val in RESTORE.items():
            new = new.replace(tag, val)
        bucket[k] = new
assert not any("@@" in r for r in r41 + r42)
assert not any("已过 `6` 天 `6` 小时" in r for r in r41 + r42)
assert not any("已过 `5` 天 `3` 小时" in r for r in r41 + r42)

# ------------------------------------------------------------ ⑤ 行级改写
EDITED = []


def find(bucket, prefix, tag):
    hits = [k for k, r in enumerate(bucket) if prefix in name_of(r)]
    assert len(hits) == 1, ("命中数不是 1", tag, len(hits))
    return hits[0]


def set_row(tag, prefix, status, bucket, deadline=None, name=None):
    k = find(bucket, prefix, tag)
    c = cells_of(bucket[k])
    assert len(c) == 3, ("字段数异常", tag, len(c))
    st = status
    dl = deadline if deadline is not None else c[1]
    nm = name if name is not None else c[0]
    for v, lab in ((st, "状态"), (dl, "截止"), (nm, "活动名")):
        assert "|" not in v, ("单元格里出现竖线", tag, lab)
        assert "未开始" not in v and "已结束" not in v, ("禁用词", tag, lab)
    new = "|%s| %s | %s%s" % (nm, dl, st, PTR)
    assert new != bucket[k], ("改写未生效", tag)
    bucket[k] = new
    EDITED.append((tag, "4.2" if bucket is r42 else "4.1"))


# ============================== 4.1 ==============================
set_row("腾讯老混元", "腾讯老混元大模型平台停服",
        "🔴 **必办（已过 `69` 天，Q04 连续第 `65` 期未决 · 高危窗口第 `56` 天）。 厂商仍只给「9 月底」这一模糊口径，未给确切停服日。 `hunyuan.tencent.com` 本期 **`6,318` 字节（与上期逐字相同）**，仍是 `app-skeleton` 骨架屏，六项关键词各 `0` 命中（第 `24` 期）**；`TokenHub` 两处入口仍无迁移截止。",
        r41)

set_row("Hy4 flash 限免", "腾讯混元 `Hy4 flash` · `WorkBuddy` 限时免费",
        "🟢 **生效中（第 `30` 天）。 官方原文逐字「延期至 `12月31日`」，另附两条边界：图片/视频任务切模型照扣积分、每日额度分级触顶可耗积分**。 三仓 `22,655` / `4,201` / `1,932`（合计 `28,788`，`+899`）、`likes 648`（`+4`）—— **本期增量仍在三仓里均分（约 `+300`），点赞只 `+4`**。",
        r41,
        deadline="**`12/31`（官方公众号逐字「延期至 `12月31日`」· 距今 `22` 天）**")

set_row("ERNIE 5.5", "百度 `ERNIE 5.5 Flash Preview` 发布",
        "⚪ **已兑现（`11/23 17:00` 上线三仓，已过 `15` 天）。 三仓 `14,052` / `2,138` / `3,047`（合计 `19,237`，`+869`）、`likes 497`（`+1`）。 `?author=baidu` 仍 `43` 仓**；**另：`OpenRouter` 的 `:free` 端点连续第 `2` 期缺席，基座仍 `$0.28`/`$1.13`（第一章第 `1` 条）**。",
        r41,
        deadline="**`11/25` 前（官方逐字 `权重将于11月25日前开源` —— 是「前」不是「当天」· 已过 `15` 天）**")

set_row("MiniMax 4K 旧版", "MiniMax `H3-Image` `4K` 生图限时 `5` 折",
        "⚪ **旧版已过期（`11/18 00:00` 到期）；现行版本是第二版（无截止日、`1660` 万像素门槛），见 `4.2`。 本行只记「旧版过期」。** 第二版第 `20` 天、页 **`313,054` 字节（与 `088`/`091` 逐字同值）**；文案与六档折后价一字未变，**不代表该折扣已停**。 截止日不跨版本。",
        r41)

set_row("Runway Kling", "Runway 平台 `Kling 4.0`",
        "🔴 **已到期（`expiresAt 12/1 05:00Z` ＝ 北京 `12/1 13:00`，已过 `6` 天 `20` 小时）。 本期页完整（`1,337,115`、`</html>`、连抓两次同值）：`promoBanners` 三条里的那条横幅仍在（`paths: /product/models/kling-4.0`）** —— **页面没清；结算是否仍打折本报无法验证**。 **折扣不是免费。**",
        r41, deadline="**`expiresAt 2026-12-01T05:00:00Z`（＝北京 `12/1 13:00`；文案逐字 `until November 30` · 已过 `6` 天 `20` 小时）**")

set_row("Runway 企业版", "Runway 企业版",
        "🟠 **生效中（距截止 `23` 天）。 完整体里 `up to 2 months` `2` 处、`Sign by 12/31` `2` 处；三个要件仍缺两个（`up to` 是上限、`terms` 页此前 `404`）**。",
        r41, deadline="**`12/31`（官方逐字 `Sign by 12/31`；`expiresAt 2027-01-01T05:00:00Z` ＝ 北京 `1/1 13:00` · 距今 `23` 天）**")

set_row("Runway BF", "`Runway` `Black Friday 44%`",
        "🔴 **已到期并被摘除（`expiresAt 12/2 08:00Z` ＝ 北京 `12/2 16:00`，已过 `5` 天 `17` 小时）。 完整体里 `Black Friday` / `bfcm` / `44%` 三项仍均 `0` 命中** —— **摘除是单向的，三期没有回来**。",
        r41, deadline="**`expiresAt 2026-12-02T08:00:00Z`（＝北京 `12/2 16:00`；文案日 `Ends Dec. 1.` · 已过 `5` 天 `17` 小时）**")

set_row("M11W4", "智谱 `AutoClaw` 国内站 `M11W4`",
        "⚪ **已收口（`11/29 23:59`，已过 `9` 天）。 `M11W5` 第 `17` 期仍 `404`；列表 `71,885` 字节与上期逐字相同、`M11W5` / `M11W6` 命中各 `0`** —— **上周 `11/30`–`12/6` 整周 `0` 期已确认；本周 `12/7`–`12/13` 才过 `2` 天，「连续第二周」要等 `12/13 23:59` 之后才写**。",
        r41, deadline="**`11/29 23:59`（北京时间 · 官方逐字「活动时间 11 月 23 日（周一）00:00— 11 月 29 日（周日）23:59」· 已过 `9` 天）**")

set_row("Antigravity 三模型", "`Google Antigravity` 免费档三个第三方模型",
        "⚪ **已执行（第 `7` 期读数）。 `/pricing` 本期 `200`（`182,873` 字节，**与上期逐字相同**、仍无 `</html>` 收尾），个人档逐字 `Models included: Gemini 4 Hydrogen`、`$0/month` `1` 处；`Will be removed` `0` 处** —— **三个第三方模型已不在页面**；**首页本期从 `000` 恢复为 `200`**。",
        r41)

set_row("微信小程序", "微信小程序（云开发）送",
        "🟢 **生效中（`AIHOT` 羊毛页，核实日已更新为 `12/7`）。 卡片文案本期改成「`hy4-preview` `12` 月 `7` 日零点**转 `hy4`**，`hy3` `12` 月 `30` 日零点**转 `hy4-flash`**，按新模型计费」** —— **是换模型，不是关活动**（纠错第 `3` 条）；`hy4-preview` 的节点已过 `1` 天 `9` 小时，`hy3` 距今 `21` 天 `14` 小时。 **活动本身到 `12/31`。**",
        r41)

set_row("电信星辰", "电信星辰 `MaaS` 领 `10` 亿 Token",
        "🟢 **生效中（`AIHOT` 卡核实日 `12/2`）。 卡上逐字「部分模型 · 仅主账号 · 每账号限领一次 · 电脑端核销 · 到 `12月15日`」，还剩 `7` 天** —— 「每账号限一次」+「电脑端核销」仍会卡人。 **另：`Xing4.1-Preview` 本期在电信生态大会「正式发布」；权重 `11/25` 就已开放（`apache-2.0`、`59` 文件），**发布日与开源日差 `12` 天**（第一章第 `2` 条）。",
        r41, deadline="**`12/15`（聚合层逐字「到 `12月15日`」· 距今 `7` 天）**")

# ============================== 4.2 ==============================
set_row("OpenRouter 免费档", "OpenRouter 免费档（",
        "🟢 **`470`（`+6`）：`max_price=0` `14`、`:free` `11`、`prompt=0` `15` 三条第 `2` 期不动；`:batch` `90`、`:tee` `4 → 9`（`+5`）**。 **六条净增里五条对得上 `:tee`（`TEE` 隔离执行环境，不是免费）**；`glm-5.3-flash` **`$0.0356`/`$0.0815` → `$0.0399`/`$0.0784`（第 `4` 次调价，首次一涨一跌）**。",
        r42,
        name="🟢 **OpenRouter 免费档（**官方 API 目录口径 · `470/14/11`**）**")

set_row("OpenCode 免费清单", "`OpenCode` 免费模型清单",
        "🟡 **`111,569` 字节（`+456`）、免费段 `12` 个唯一 `id`（名单与 `091` 逐字相同）**。 **`OpenRouter` 本期在扩 `:tee`，`OpenCode` 一条没跟** —— 「一个在扩收费通道，一个连免费名单都没动」；**`beam-free` 第 `7` 期未回归**。",
        r42)

set_row("Token 羊毛", "`AIHOT` 的「Token 羊毛」",
        "🟡 **第 `30` 期：`¥854`（`0`）、项目 `70` 项 / 卡册 `70` 张（各 `+2`）** —— **六期里第一次「项目增、金额平」**。 自报「`12月8日更新：共 70 项（可折算 ¥854）`」；**静态渲染 `53` 张「去领」/ `18` 张「去用」（合计 `71`，连续 `2` 期比总数多 `1`），不做逐张归因**（避坑 `389`）。",
        r42)

set_row("Antigravity 个人免费档", "`Google Antigravity` 个人免费档",
        "🟢 **第 `7` 期读数：`182,873` 字节（**与上期逐字相同**）、`$0/month` `1` 处、`Models included: Gemini 4 Hydrogen`（`1` 个模型）**。 **首页 `000` 本期恢复为 `200`；`Will be removed` `0` 处。** 页无 `</html>` 收尾，字节数只做参考、不做差。",
        r42)

set_row("Hy4 flash 权重", "腾讯混元 `Hy4 flash` 开放权重",
        "🟢 **（`072` 期补入）三仓 `gated: false`。 本期 `22,655` / `4,201` / `1,932`（合计 `28,788`，`+899`）、`likes` `595` / `28` / `25`（合计 `648`，`+4`）** —— **下载随整列上涨、点赞只 `+4`**。 许可 `Apache 2.0` 派生 + `§10`：对外 `MaaS` 过 `$50M` 或 `1` 亿 `MAU` 须另签。",
        r42)

set_row("Hy4 770B", "腾讯混元 `Hy4`（旗舰",
        "🟢 **（`075` 期补登）两仓 `Hy4` / `Hy4-base` 为 `8,699` / `1,798`（合计 `10,497`，`+498`）、`likes` `179` / `11`（`190`，`+3`）**。 **`BF16` 约 `1.5TB`、`FP8` 约 `770GB` —— 开放≠可本地跑**；量化走 `AngelSlim/Hy4-GGUF`。",
        r42)

set_row("ERNIE Base", "百度开源 `ERNIE-5.5-Flash-Base`",
        "🟢 **`060` 期首次登记 · `FP8` 与 `BF16` 双仓。 本期 `7,464` / `3,335`（合计 `10,799`，**`−86`**）、`likes` `320` / `51`（`371`，`0`）**。 **连续第 `2` 期下降，但两个仓方向相反（主仓 `−147`、`BF16` `+61`）—— 「主仓在降」稳、「整仓在降」不稳**（避坑 `394`）。 **基座权重面向训练者，不是「拿来就跑」的档**（避坑 `363`）。",
        r42)

set_row("ERNIE Preview", "百度 `ERNIE-5.5-Flash-Preview` 开放权重",
        "🟢 **三仓 `14,052` / `2,138` / `3,047`（合计 `19,237`，`+869`）、`likes` `497`（`+1`）**；`?author=baidu` 仍 `43` 仓。 `Apache-2.0`、主仓 `143` 文件、`lastModified 12/07 02:36`。 **另：`OpenRouter` 的 `:free` 端点连续第 `2` 期缺席。**",
        r42)

set_row("Inkling Mini", "`thinkingmachines/Inkling-2-Mini` 开放权重",
        "🟢 **`368,402` 下载（`+18,207`）、`likes` `4,600`（`+58`）** —— **下载涨得比 `Small` 多（`6.9` 倍），点赞却只多 `58`（`Small` 只多 `4`）**。 **社区 `unsloth` 的 `GGUF` 版仍是官方仓的十余倍**；**同门 `Small` 的累计倍数降到 `1.76` 倍**。",
        r42)

set_row("Inkling Small", "`thinkingmachines/Inkling-2-Small` 开放权重",
        "🟢 **`209,788` 下载（`+2,648`）、`likes` `686`（`+4`）**。 **本期增量只有 `Mini` 的 `0.15` 倍 —— 上期「小尺寸跑赢大尺寸」没有延续**；`lastModified` 仍停 `11/20 14:09Z`。",
        r42)

set_row("Phai-A1", "范式（`Phai`）`Phai-A1-35B-1M`",
        "🟢 **（`073` 期补入）`Phai-A1` `967` 下载（`+27`）/ `47` 赞（`0`）；同门 `Phai-M1` `10,299`（`+243`）/ `14` 赞（`0`）** —— **本期两仓都涨、点赞都没动**；`M1` 是 `LTX-2.x Community License`，**同门两个许可不能互套**。",
        r42)

set_row("Ergo", "亚马逊 `Ergo` 开放权重",
        "🟢 **四仓 `27,306` / `4,143` / `2,193` / `4,024`（合计 `37,666`，`+5,583`）、`likes` `2,929`（`+76`）**。 **主仓 `+4,772`（四仓里最多）、三个量化仓 `+386` / `+172` / `+253`** —— **与 `091` 同一形态，「主仓 `0`」连续两期不复现**；许可可商用，**`MaaS` 年营收超 `$20M` 须另签**。",
        r42)

set_row("Unlimited-SVG", "百度文心 `Unlimited-SVG` 开放权重",
        "🟢 **生效中（第 `8` 期）。 `downloads 28,491`（`+3,059`）/ `likes 2,724`（`+111`）、`19` 文件、`MIT`、单分片** —— **点赞增量从 `+563` 掉到 `+111`，是本报记录以来最低**；`lastModified` 仍是 `12/1 10:09Z`。 总参未读出，不写。",
        r42)

set_row("LongCat-2.5", "美团 `LongCat-2.5`",
        "🟢 **已公开。 `downloads` `5,642`（`+169`）、`likes` `142`（`0`）**。 **同门 `LongCat-2.0` 本期 `2,259`（**`−29`**）、`likes` `285`（`0`）—— 连续第 `2` 期回算下调，但幅度从 `−123` 收窄到 `−29`**；`083` 起定的规矩是「不解释、只记方向」。",
        r42)

set_row("AutoClaw 小红书", "智谱 `AutoClaw` 小红书分享活动",
        "🟢 **生效中（第 `9` 天）。 每人限一次、笔记须保持公开；`10M` 是周福利的 `1/10`**。 **同站周更 `M11W5` 第 `17` 期 `404`（上周 `11/30`–`12/6` 整周 `0` 期）、本周 `M11W6` 第 `2` 天仍无 —— 这条分享活动仍是唯一在架的领额度入口。**",
        r42)

set_row("MiniMax 第二版", "`MiniMax H3-Image` `4K` 五折 · 第二版",
        "🟠 **第二版第 `20` 天仍在架（页 `313,054`，与 `088`/`091` 逐字同值）。 `1660` 门槛 `2` 处仍在**，`2026-11-18` / `截止` / `结束` 各 `0` 命中。 **`090` 的 `293,684` 已确定是截断，不是页面瘦身**；**文案里没有任何日期 —— 不替它排日。**",
        r42)

set_row("Qwen4-Max", "阿里 `Qwen4-Max` 发布",
        "🟡 **已兑现且起量：官方仓 `133,411` 下载（`+30,628`）/ `6,476` 赞（`+350`）、`-FP8` `91,155`（`+28,177`）/ `666`、`unsloth` 的 `GGUF` `14,430,809`（`limit=200` 打满，`≥ 200` 个变体）**。 `OpenRouter` 端点价 `$1.425` / `$4.275` ＝ 官方价 `0.95` 倍且 `discount: 0`；同族小尺寸另以 `$0.06` / `$0.36` 上架。",
        r42,
        deadline="**无截止日（付费旗舰；小尺寸 `Qwen4` 已开源 —— 型号与许可证见状态列）**")

set_row("GPT-6.2", "OpenAI `GPT-6.2 Astra`",
        "🟡 **名单 `Plus` / `Pro` / `Enterprise` / `Edu`，`Free` 不在其中。 本期未单查（`GPT-6.2` 系列条目仍在 `OpenRouter` 目录）、无 `:free`（第 `22` 天）**；**本期目录净增 `6` 条，`GPT-6.2` 系列既不进也不出**；`chatgpt.com/pricing` 连续读不到正文。",
        r42)

set_row("inkling API", "`thinkingmachines/inkling-2-mini` 进入",
        "🟡 **（`076` 期观测位）本期未重取端点接口，沿用 `088` 读数：端点 `6`、provider `4`、价点 `6`，地板 `Darkbloom` `$0.02625` / `$0.105`，顶档 `PrimeIntellect` `$0.15` / `$0.60`，`5.71×`。 **价点是快照，不作趋势**；**本期 `OpenRouter` 已出现 `inkling-2-mini:tee`，但本报不改这一行的「无 `:free`」口径（第 `21` 天）**。",
        r42)

set_row("Ling", "`inclusionAI` `Ling` 家族",
        "🟠 **目录仍 `5` 条**（`ling-3.2-air` `$0.50/$1.00`、`ling-3.1-flash` `$0.30/$0.90`、`ling-3.0-flash` `$0.021/$0.063`、`lingsante-3.1-air-vl` `$0.12/$0.36`）；**同 `091`**；`ling-3.2-flash` 与 `ling-3.0-tiny` 未回归。 **本期 `OpenRouter` 全量净增 `6` 条，`Ling` 一条不占。**",
        r42)

for r in r42:
    assert len(cells_of(r)) == 3, ("4.2 字段数", len(cells_of(r)), r[:60])

# ------------------------------------------------------------ ⑥ 回写 sec4（逐行替换）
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

# ------------------------------------------------------------ ⑦ 组装
out = body.rstrip("\n") + "\n\n" + sec4.lstrip("\n")
assert "<!--FOOT092-->" in out
assert "第 091 期" not in out
assert out.count("## 四、限时活动与截止时间表") == 1
io.open(NEW, "w", encoding="utf-8", newline="\n").write(out)

back = io.open(NEW, encoding="utf-8").read()
assert "第 092 期" in back
assert "12/08 09:06 复核" in back
assert "<!--FOOT092-->" in back
assert "附录 091" not in back
assert back.count("| --- | --- | --- |") >= 2
for s in ("已过 `6` 天 `20` 小时", "已过 `5` 天 `17` 小时", "迄今为止"[:0] or "距截止 `23` 天"):
    assert s in back, s
print("OK md =", len(back.encode("utf-8")), "bytes；改写", len(EDITED), "行：",
      sum(1 for _, b in EDITED if b == "4.1"), "in 4.1 /",
      sum(1 for _, b in EDITED if b == "4.2"), "in 4.2")
