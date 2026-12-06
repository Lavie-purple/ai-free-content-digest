# -*- coding: utf-8 -*-
"""组装 090 期 md：新正文（parts a/b）+ 089 期的第四章（天数重算 + 行级改写，行数不变 68/60）。

纪律：
  ① 输入取上一期现行文本；② 写出后复读落盘再断言；③ 断言用逐字短语；
  ④ 全表字段数分布断言；⑤ 状态列整体替换；⑥ 单元格不许出现 `|`；
  ⑦ 天数一律由基准日实算；⑧ 带小时的表达式先占位、再单独覆写（fix_days 会把「距今 1 天 3 小时」拆坏）。
"""
import io
import re
from datetime import date

WS = "C:/Users/lavie/WorkBuddy/automation-2026-09-14-00-49-15/"
OLD = WS + "AI免费内容与权益速递-第089期-2026-12-05.md"
NEW = WS + "AI免费内容与权益速递-第090期-2026-12-06.md"
PTR = " [附录 090](details.html) |"
TODAY = date(2026, 12, 6)

old = io.open(OLD, encoding="utf-8").read().replace("\r\n", "\n")
i = old.rindex("## 四、限时活动与截止时间表")
sec4 = old[i:]

assert "12/05 21:00 复核" in sec4
sec4 = sec4.replace("## 四、限时活动与截止时间表（正文之后 · 12/05 21:00 复核）",
                    "## 四、限时活动与截止时间表（正文之后 · 12/06 12:40 复核）")
assert "12/06 12:40 复核" in sec4
assert "附录 089" in sec4
sec4 = sec4.replace("附录 089", "附录 090")
assert "附录 089" not in sec4

foot_i = sec4.index("### ④ 本期第四章脚注")
sec4 = sec4[:foot_i] + "### ④ 本期第四章脚注\n\n<!--FOOT090-->\n"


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
    "已过 `3` 天 `5` 小时": "@@BF@@",
    "已过 `4` 天 `8` 小时": "@@KL@@",
    "距今 `1` 天 `3` 小时": "@@HY@@",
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
assert cnt["已过 `3` 天 `5` 小时"] == 2
assert cnt["已过 `4` 天 `8` 小时"] == 2
assert cnt["距今 `1` 天 `3` 小时"] == 1

# ------------------------------------------------------------ ② 天数带符号重算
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
            return "今日（`12/06`）为截止日"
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

# ------------------------------------------------------------ ③ 还原占位（12/6 12:40 实算）
RESTORE = {
    "@@BF@@": "已过 `3` 天 `20` 小时",   # 12/2 16:00
    "@@KL@@": "已过 `4` 天 `23` 小时",   # 12/1 13:00
    "@@HY@@": "距今 `11` 小时",          # 12/7 00:00
}
for bucket in (r41, r42):
    for k, row in enumerate(bucket):
        new = row
        for tag, val in RESTORE.items():
            new = new.replace(tag, val)
        bucket[k] = new
assert not any("@@" in r for r in r41 + r42)
assert not any("已过 `3` 天 `5` 小时" in r for r in r41 + r42)
assert not any("距今 `1` 天" in r for r in r41 + r42)

# ------------------------------------------------------------ ④ 行级改写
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
        "🔴 **必办（已过 `67` 天，Q04 连续第 `63` 期未决 · 高危窗口第 `54` 天）。 厂商仍只给「9 月底」这一模糊口径，未给确切停服日。 `hunyuan.tencent.com` 本期 **`6,318` 字节（`+2,795`，正好回到 `089` 之前的读数）**，仍是 `app-skeleton` 骨架屏，六项关键词各 `0` 命中（第 `22` 期）**；`TokenHub` 两处入口仍无迁移截止。",
        r41)

set_row("Hy4 flash 限免", "腾讯混元 `Hy4 flash` · `WorkBuddy` 限时免费",
        "🟢 **生效中（第 `28` 天）。 官方原文逐字「延期至 `12月31日`」，另附两条边界：图片/视频任务切模型照扣积分、每日额度分级触顶可耗积分**。 三仓 `27,031`（`0`）、`likes 642`（`+3`）—— **权重下载本期冻结**。",
        r41,
        deadline="**`12/31`（官方公众号逐字「延期至 `12月31日`」· 距今 `25` 天）**")

set_row("ERNIE 5.5", "百度 `ERNIE 5.5 Flash Preview` 发布",
        "⚪ **已兑现（`11/23 17:00` 上线三仓，已过 `11` 天）。 三仓 `17,514`（`0`）、`likes 490`（`+2`）。 `?author=baidu` 仍 `43` 仓**；**下载连续一期不动、点赞只涨 `2`**。",
        r41, deadline="**`11/25` 前（官方逐字 `权重将于11月25日前开源` —— 是「前」不是「当天」· 已过 `11` 天）**")

set_row("Runway Kling", "Runway 平台 `Kling 4.0`",
        "🔴 **已到期（`expiresAt 12/1 05:00Z` ＝ 北京 `12/1 13:00`，已过 `4` 天 `23` 小时）。 本期首次拿到完整体（`1,305,091`、结尾 `</html>`）：`promoBanners` 里那条横幅仍在（`paths: /product/models/kling-4.0`）** —— **页面没清；结算是否仍打折本报无法验证**。 **折扣不是免费。**",
        r41, deadline="**`expiresAt 2026-12-01T05:00:00Z`（＝北京 `12/1 13:00`；文案逐字 `until November 30` · 已过 `4` 天 `23` 小时）**")

set_row("Runway 企业版", "Runway 企业版",
        "🟠 **生效中（距截止 `25` 天）。 完整体里 `up to 2 months` `2` 处、`Sign by 12/31` `2` 处；三个要件仍缺两个（`up to` 是上限、`terms` 页此前 `404`）**。",
        r41, deadline="**`12/31`（官方逐字 `Sign by 12/31`；`expiresAt 2027-01-01T05:00:00Z` ＝ 北京 `1/1 13:00` · 距今 `25` 天）**")

set_row("Runway BF", "`Runway` `Black Friday 44%`",
        "🔴 **已到期并被摘除（`expiresAt 12/2 08:00Z` ＝ 北京 `12/2 16:00`，已过 `3` 天 `20` 小时）。 完整体里 `Black Friday` / `bfcm` / `44%` 三项均 `0` 命中** —— **本期第一次在完整页上确认「已摘」，不再是截断体推断**。",
        r41, deadline="**`expiresAt 2026-12-02T08:00:00Z`（＝北京 `12/2 16:00`；文案日 `Ends Dec 1.` · 已过 `3` 天 `20` 小时）**")

set_row("M11W4", "智谱 `AutoClaw` 国内站 `M11W4`",
        "⚪ **已收口（`11/29 23:59`，已过 `7` 天）。 `M11W5` 第 `15` 期仍 `404`，列表 `M11W5` 命中 `0`；最近的周福利帖仍是 `M11W4`（`11/20` 发布）** —— **本周 `11/30`–`12/6` 已过 `6` 天 `12` 小时仍无入口，整周空窗第 `7` 天**；**`12/6 23:59` 后才可写「连续缺席」。**",
        r41, deadline="**`11/29 23:59`（北京时间 · 官方逐字「活动时间 11 月 23 日（周一）00:00— 11 月 29 日（周日）23:59」· 已过 `7` 天）**")

set_row("Antigravity 三模型", "`Google Antigravity` 免费档三个第三方模型",
        "⚪ **已执行（第 `5` 期读数）。 本期 `/pricing` 两次 `000`（第二次 `Connection reset`），首页 `223,345` 字节但 `Models included` / `$0/month` / `Will be removed` 各 `0` 处** —— **免费档本期未复核**；最后有效读数仍是 `089` 的 `1` 个模型（`Gemini 4 Hydrogen`）。",
        r41)

set_row("微信小程序", "微信小程序（云开发）送",
        "🟢 **生效中（`AIHOT` 羊毛页，核实日 `11/30`）。 子期限：`hy4-preview` 在 `12/7 00:00` 下线（距今 `11` 小时 `20` 分）** —— **活动到年底、模型只到 `12/7`；今天不换，明天就用不了**。",
        r41)

set_row("电信星辰", "电信星辰 `MaaS` 领 `10` 亿 Token",
        "🟢 **生效中（`AIHOT` 卡核实日 `12/2`）。 两条免费渠道（电信星辰 + 硅基流动 `12/1` 公告）同一天结束，还剩 `9` 天** —— **两条渠道同一个截止，说明是模型侧的免费窗口**；「每账号限一次」+「电脑端核销」仍会卡人。 硅基流动 `12/16`–`12/20` 转 `2` 折。",
        r41)

# ============================== 4.2 ==============================
set_row("OpenRouter 免费档", "OpenRouter 免费档（**官方 API 目录口径",
        "🟢 **`472 → 464`（`−8`）：`max_price=0` `15`、`:free` `12`、`prompt=0` `16`、`:batch` `90`（第 `5` 期）、`:tee` `4` —— 四条全未动**。 **`glm-5.3-flash` 零售 `$0.15`/`$0.50` → `$0.225`/`$0.75`（`+50%`），`:batch` 未动，比值降到 `0.102×`/`0.0907×`。**",
        r42,
        name="🟢 **OpenRouter 免费档（**官方 API 目录口径 · `464/16/12`**）**")

set_row("OpenCode 免费清单", "`OpenCode` 免费模型清单",
        "🟡 **`110,668` 字节（`−219`）、免费段 `12` 个唯一 `id`（数同 `089`）**。 **三个 `alpha` 在列（`seaglass` / `tidepool` / `tinsel`）；`tinsel-alpha` 与 `OpenRouter` 同名同免费，跨目录验证仍成立。** **`beam-free` 第 `5` 期未回归。**",
        r42)

set_row("Token 羊毛", "`AIHOT` 的「Token 羊毛」",
        "🟡 **第 `28` 期：`¥841`（`+67`）、项目 `67` 项 / 卡册 `67` 张（`+1`）** —— **单日 `+67` 是 `086` 起最大一次**。 自报「`12月6日更新：共 67 项（可折算 ¥841）`」；**静态只渲染 `49` 张「去领」，`+67` 与两张 `≈¥67` 卡同级但不归因**（避坑 `389`）。",
        r42)

set_row("Antigravity 个人免费档", "`Google Antigravity` 个人免费档",
        "⚪ **本期未复核：`/pricing` 两次 `000`，首页无 `$0/month` / `Models included`**。 最后有效读数 `089`：`182,081` 字节、`1` 个模型（`Gemini 4 Hydrogen`）。 **「没取到」不写成「没变化」。**",
        r42)

set_row("Hy4 flash 权重", "腾讯混元 `Hy4 flash` 开放权重",
        "🟢 **（`072` 期补入）三仓 `gated: false`。 本期 `21,105` / `4,077` / `1,849`（合计 `27,031`，`0`）、`likes` `589` / `28` / `25`（合计 `642`，`+3`）** —— **下载冻结、点赞微涨**。 许可 `Apache 2.0` 派生 + `§10`：对外 `MaaS` 过 `$50M` 或 `1` 亿 `MAU` 须另签。",
        r42)

set_row("Hy4 770B", "腾讯混元 `Hy4`（旗舰",
        "🟢 **（`075` 期补登）两仓 `Hy4` / `Hy4-base` 为 `7,876` / `1,713`（合计 `9,589`，`0`）、`likes` `174` / `11`（`185`，`+1`）**。 **`BF16` 约 `1.5TB`、`FP8` 约 `770GB` —— 开放≠可本地跑**；量化走 `AngelSlim/Hy4-GGUF`。",
        r42)

set_row("ERNIE Base", "百度开源 `ERNIE-5.5-Flash-Base`",
        "🟢 **`060` 期首次登记 · `FP8` 与 `BF16` 双仓。 本期 `7,897` / `3,299`（合计 `11,196`，`0`）、`likes` `319` / `51`（`370`，`0`，只读绝对值）**。 **基座权重面向训练者，不是「拿来就跑」的档**（避坑 `363`）。",
        r42)

set_row("ERNIE Preview", "百度 `ERNIE-5.5-Flash-Preview` 开放权重",
        "🟢 **已开放权重。 三仓 `12,838` / `1,988` / `2,688`（合计 `17,514`，`0`）、`likes` `432` / `31` / `27`（`490`，`+2`）**；`?author=baidu` 仍 `43` 仓。 `Apache-2.0`、`142` 分片。 **下载冻结、点赞 `+2`。**",
        r42)

set_row("Inkling Mini", "`thinkingmachines/Inkling-2-Mini` 开放权重",
        "🟢 **`335,645` 下载（`0`）、`likes` `4,116`（`+150`）** —— **下载冻结、点赞单期 `+150`，是本期最大点赞增量**。 **社区 `unsloth` 的 `GGUF` 版仍是官方仓的十余倍**；**同门 `Small` 的 `1.88` 倍不变**。",
        r42)

set_row("Inkling Small", "`thinkingmachines/Inkling-2-Small` 开放权重",
        "🟢 **`178,843` 下载（`0`）、`likes` `679`（`+4`）**。 **同门 `Mini` 的累计仍是它的 `1.88` 倍**；`lastModified` 仍停 `11/20 14:09Z`。",
        r42)

set_row("Phai-A1", "范式（`Phai`）`Phai-A1-35B-1M`",
        "🟢 **（`073` 期补入）`Phai-A1` `926` 下载（`0`）/ `47` 赞（`0`）；同门 `Phai-M1` `8,676`（`0`）/ `13` 赞（`0`）** —— **两个仓本期都冻结**；`M1` 是 `LTX-2.x Community License`，**同门两个许可不能互套**。",
        r42)

set_row("Ergo", "亚马逊 `Ergo` 开放权重",
        "🟢 **四仓 `20,274` / `3,414` / `1,853` / `3,469`（合计 `29,010`，`+1,049`）、`likes` `2,394` / `136` / `36` / `85`（`2,651`，`+93`）**。 **主仓下载 `0`、三个量化仓各 `+347~353`** —— 分精度仓在补刷；许可可商用，**`MaaS` 年营收超 `$20M` 须另签**。",
        r42)

set_row("Unlimited-SVG", "百度文心 `Unlimited-SVG` 开放权重",
        "🟢 **生效中（第 `6` 期）。 `downloads 24,016`（`0`）/ `likes 2,050`（`+184`，只读绝对值）、`19` 文件、`MIT`、单分片** —— **下载冻结、点赞 `+184`**；`lastModified` 仍是 `12/1 10:09Z`。 总参未读出，不写。",
        r42)

set_row("LongCat-2.5", "美团 `LongCat-2.5`",
        "🟢 **已公开。 `downloads` `5,349`（`0`）、`likes` `142`（`0`）**。 **同门 `LongCat-2.0` 本期 `2,411`（`0`）、`likes` `285`（`0`）—— 两个仓全部静止**；`083` 起定的规矩是「不解释、只记方向」。",
        r42)

set_row("AutoClaw 小红书", "智谱 `AutoClaw` 小红书分享活动",
        "🟢 **生效中（第 `7` 天）。 每人限一次、笔记须保持公开；`10M` 是周福利的 `1/10`**。 **同站周更 `M11W5` 第 `15` 期 `404`（本周已过 `6` 天 `12` 小时）—— 这条分享活动是本周唯一在架的领额度入口。**",
        r42)

set_row("MiniMax 第二版", "`MiniMax H3-Image` `4K` 五折 · 第二版",
        "🟠 **第二版第 `18` 天仍在架（页 `293,684`，`−19,370`，促销文案一字未改）。 `1660` 门槛 `2` 处仍在**，`2026-11-18` / `截止` / `结束` 各 `0` 命中。 **字节大减是页面结构变化，不是活动变化**（避坑 `343` 的反面）；**文案里没有任何日期 —— 不替它排日。**",
        r42)

set_row("Qwen4-Max", "🟡 **阿里 `Qwen4-Max` 发布",
        "🟡 **承诺已兑现且已起量：官方仓 `63,617` 下载 / `5,289` 赞、`-FP8` `36,015` / `516`、`unsloth` 的 `GGUF` `7,423,061`（一天翻倍）**。 `OpenRouter` 端点价 `$1.425` / `$4.275` ＝ 官方价 `0.95` 倍且 `discount: 0`；同族小尺寸另以 `$0.06` / `$0.36` 上架。",
        r42,
        deadline="**无截止日（付费旗舰；小尺寸 `Qwen4` 已开源 —— 型号与许可证见状态列）**")

set_row("GPT-6.2", "OpenAI `GPT-6.2 Astra`",
        "🟡 **名单 `Plus` / `Pro` / `Enterprise` / `Edu`，`Free` 不在其中。 本期未单查（`GPT-6.2` 系列条目仍在 `OpenRouter` 目录）、无 `:free`（第 `20` 天）**；`chatgpt.com/pricing` 连续读不到正文。",
        r42)

set_row("Ling", "`inclusionAI` `Ling` 家族",
        "🟠 **本期重取：目录仍 `5` 条**（`ling-3.2-air` `$0.50/$1.00`、`ling-3.1-flash` `$0.30/$0.90`、`ling-3.0-flash` `$0.021/$0.063`、`ling-3.0-flash-vl`、`lingsante-3.1-air-vl`）。 **价目与 `088` 相同、本期无进出**；`ling-3.2-flash` 与 `ling-3.0-tiny` 未回归。",
        r42)

set_row("inkling API", "`thinkingmachines/inkling-2-mini` 进入",
        "🟡 **（`076` 期观测位）本期未重取端点接口，沿用 `088` 读数：端点 `6`、provider `4`、价点 `6`，地板 `Darkbloom` `$0.02625` / `$0.105`，顶档 `PrimeIntellect` `$0.15` / `$0.60`，`5.71×`。 **价点是快照，不作趋势**；无 `:free`（第 `19` 天）。",
        r42)

for r in r42:
    assert len(cells_of(r)) == 3, ("4.2 字段数", len(cells_of(r)), r[:60])

# ------------------------------------------------------------ ⑤ 回写 sec4（逐行替换）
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

# ------------------------------------------------------------ ⑥ 组装
parts = []
for name in ("a", "b"):
    p = WS + ".workbuddy/parts090_" + name + ".md"
    parts.append(io.open(p, encoding="utf-8").read().rstrip("\n"))

md = "\n\n".join(parts) + "\n\n" + sec4
io.open(NEW, "w", encoding="utf-8", newline="\n").write(md)

disk = io.open(NEW, encoding="utf-8").read()
assert "第 090 期" in disk
assert "####" not in disk
for h in ("## 摘要（3 秒版）", "## 一、", "## 二、", "## 三、", "## 四、限时活动与截止时间表",
          "## 五、", "## 六、", "## 七、", "## 八、", "## 九、"):
    assert disk.count(h) == 1, (h, disk.count(h))
assert len(re.findall(r"^### ④ 本期第四章脚注", disk, flags=re.M)) == 1
assert "附录 089" not in disk
assert "FOOT090" in disk
print("written", NEW, len(disk.encode("utf-8")), "bytes")
print("改写 4.1 =", len([e for e in EDITED if e[1] == "4.1"]),
      "｜4.2 =", len([e for e in EDITED if e[1] == "4.2"]))
print("附录指针 =", disk.count("附录 090"))
