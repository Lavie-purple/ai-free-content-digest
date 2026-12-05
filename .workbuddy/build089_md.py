# -*- coding: utf-8 -*-
"""组装 089 期 md：新正文（parts a/b/c）+ 088 期的第四章（天数重算 + 行级改写，行数不变 68/60）。

纪律（050–088 沿用）：
  ① 输入取上一期现行文本；② 写出后复读落盘再断言；③ 断言用逐字短语；
  ④ 全表字段数分布断言；⑤ 状态列整体替换；⑥ 单元格不许出现 `|`；
  ⑦ 天数一律由基准日实算（断言带符号）；⑧ 状态列不写「未开始 / 已结束」；
  ⑨ 本期 4.1 68 / 4.2 60 不变（无补入、无归档、无改期）；
  ⑩ `### ④` 只允许出现 1 次；
  ⑪ **带小时的倒计时不能靠 `fix_days` 推**（它只加减小数天数，小时位不会动）→ 四个表达式单独覆写。
  ⑫ **新增（086 起）**：读数必须标注接口来源（详情 / 列表），不跨端点做差。
"""
import io
import re
from datetime import date

WS = "C:/Users/lavie/WorkBuddy/automation-2026-09-14-00-49-15/"
OLD = WS + "AI免费内容与权益速递-第088期-2026-12-04.md"
NEW = WS + "AI免费内容与权益速递-第089期-2026-12-05.md"
PTR = " [附录 089](details.html) |"
TODAY = date(2026, 12, 5)

old = io.open(OLD, encoding="utf-8").read().replace("\r\n", "\n")
i = old.rindex("## 四、限时活动与截止时间表")
sec4 = old[i:]

assert "12/04 14:00 复核" in sec4
sec4 = sec4.replace("## 四、限时活动与截止时间表（正文之后 · 12/04 14:00 复核）",
                    "## 四、限时活动与截止时间表（正文之后 · 12/05 21:00 复核）")
assert "12/05 21:00 复核" in sec4
assert "附录 088" in sec4
sec4 = sec4.replace("附录 088", "附录 089")
assert "附录 088" not in sec4

foot_i = sec4.index("### ④ 本期第四章脚注")
sec4 = sec4[:foot_i] + "### ④ 本期第四章脚注\n\n<!--FOOT089-->\n"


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
            return "今日（`12/05`）为截止日"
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

# ------------------------------------------------------------ ①-b 带小时的表达式单独覆写
HOUR_FIX = [
    ("已过 `1` 天 `22` 小时", "已过 `3` 天 `5` 小时"),   # Runway Black Friday 12/2 16:00
    ("已过 `3` 天 `1` 小时", "已过 `4` 天 `8` 小时"),     # Runway Kling 12/1 13:00
    ("距今 `2` 天 `10` 小时", "距今 `1` 天 `3` 小时"),    # hy4-preview 12/7 00:00
    ("距今 `6` 天 `11` 小时", "距今 `5` 天 `4` 小时"),    # Runware pruna 12/11 01:00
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
assert not any("已过 `1` 天 `22` 小时" in r for r in r41 + r42)
assert not any("距今 `2` 天 `10` 小时" in r for r in r41 + r42)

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
        "🔴 **必办（已过 `66` 天，Q04 连续第 `62` 期未决 · 高危窗口第 `53` 天）。 厂商仍只给「9 月底」这一模糊口径，未给确切停服日。 `hunyuan.tencent.com` 本期 **`3,523` 字节（`−2,795`，第 `10` 期同字节的记录就此结束）**，仍是 `app-skeleton` 骨架屏，六项关键词各 `0` 命中（第 `21` 期）**；`TokenHub` 两处入口仍无迁移截止。",
        deadline="**2026 年 9 月底**")

set_row("Hy4 flash 限免", "腾讯混元 `Hy4 flash` · `WorkBuddy` 限时免费",
        "🟢 **生效中（第 `27` 天）。 官方原文首次核到（公众号 `11/30 16:00`）：逐字「决定将限免延期至 `12月31日`」，另附两条边界 —— ① 图片/视频任务会切到别的多模态模型、照常扣积分；② 每日免费额度分级（订阅更高），触顶后可耗积分继续**。 三仓 `27,031`（`+2,687`）、`likes 639`（`+2`）。",
        r41,
        deadline="**`12/31`（官方公众号逐字「延期至 `12月31日`」· 距今 `26` 天）**")

set_row("ERNIE 5.5", "百度 `ERNIE 5.5 Flash Preview` 发布",
        "⚪ **已兑现（`11/23 17:00` 上线三仓，已过 `10` 天）。 三仓 `17,514`（`+3,010`）、`likes 488`（`+7`）。 `?author=baidu` 仍 `43` 仓**；**下载回到增长、点赞只涨 `7` —— 两个字段再次不同步**（见第三章第 `1` 条）。",
        r41, deadline="**`11/25` 前（官方逐字 `权重将于11月25日前开源` —— 是「前」不是「当天」；媒体统一写成 `11月25日` · 已过 `10` 天）**")

set_row("Runway Kling", "Runway 平台 `Kling 4.0`",
        "🔴 **已到期（`expiresAt 12/1 05:00Z` ＝ 北京 `12/1 13:00`，已过 `4` 天 `8` 小时）。 本期抓 `5` 次全部截断（`837,652` / `652,358` / `860,531` / `784,944` / `1,018,455`），`Kling` 命中 `2/0/1/0/5` 全是噪声 —— 在架与否本期无法判定**（避坑 `384` 加强版）。 **折扣不是免费。**",
        r41, deadline="**`expiresAt 2026-12-01T05:00:00Z`（＝北京 `12/1 13:00`；文案逐字 `Kling 4.0 generations until November 30` · 已过 `4` 天 `8` 小时）**")

set_row("Runway 企业版", "Runway 企业版",
        "🟠 **生效中（距截止 `26` 天）。 （068 期补入）三个要件缺两个：`up to`（上限不是保底）、条件（`terms` 页此前 `404`）**。 最大一份抓取体 `1,018,455` 里 `up to 2 months` **`2` 处**、`Sign by 12/31` **`2` 处** —— 该份仍是截断体，只作参照、不与上期比。",
        r41, deadline="**`12/31`（官方逐字 `Sign by 12/31`；`expiresAt 2027-01-01T05:00:00Z` ＝ 北京 `1/1 13:00` · 距今 `26` 天）**")

set_row("Runway Black Friday", "`Runway` `Black Friday 44%`",
        "🔴 **已到期并被摘除（`expiresAt 12/2 08:00Z` ＝ 北京 `12/2 16:00`，已过 `3` 天 `5` 小时）。 本期 `5` 次抓取全部截断，`promoBanners` 与 `bfcm` 两个词在最大那份里均 `0` 命中 —— 但这个 `0` 来自截断体，不能当「已摘」的新证据；沿用 `088` 的判定**：`promoBanners` 三条里没有它。**",
        r41, deadline="**`expiresAt 2026-12-02T08:00:00Z`（＝北京 `12/2 16:00`；文案日 `Ends Dec 1.` · 已过 `3` 天 `5` 小时）**")

set_row("Antigravity 三模型", "`Google Antigravity` 免费档三个第三方模型",
        "🔴 **已执行（第 `5` 期读数）。 免费档 `Models included` 仍是 `1` 个（`Gemini 4 Hydrogen`）、`Will be removed` `0` 处、页 `182,081` 字节（`+93`）**。 **`Gemini 3.8 Flash` 本期只出现在企业档，未回免费档（第 `2` 期）**；`Baseline agent quota` 仍无数字（第 `20` 期）。",
        r41, deadline="**`11/30`（官方脚注逐字 `Will be removed on November 30, 2026.` · 已过 `5` 天，本期为执行后第 `5` 期读数）**")

set_row("M11W4", "智谱 `AutoClaw` 国内站 `M11W4`",
        "⚪ **已收口（`11/29 23:59`，已过 `6` 天）。 `M11W5` 第 `14` 期仍 `404`（截至 `12/5 21:00`），博客列表 `M11W5` 命中 `0`、最新仍是 `M11W4`** —— **本周（`11/30`–`12/6`）已过 `6` 天仍无周更，断档第 `6` 天**；**本周 `12/6 23:59` 结束，过了这个点才可写「连续缺席」并给起止日。**",
        r41, deadline="**`11/29 23:59`（北京时间 · 官方逐字「活动时间 11 月 23 日（周一）00:00— 11 月 29 日（周日）23:59」· 已过 `6` 天）**")

set_row("微信小程序", "🟢 **微信小程序（云开发）送",
        "🟢 **生效中（`AIHOT` 羊毛页，核实日 `11/30`）。 子期限：`hy4-preview` 在 `12/7 00:00` 下线（距今 `1` 天 `3` 小时），换模型只剩一天多** —— **活动到年底、模型只到 `12/7`，两个日期不是一回事**。",
        r41, deadline="**`12/31`（聚合层逐字「到 `12月31日`」· 距今 `26` 天）**")

set_row("电信星辰", "🟢 **电信星辰 `MaaS` 领 `10` 亿 Token",
        "🟢 **生效中（`AIHOT` 卡核实日 `12/2`）。 两条免费渠道（电信星辰 + 硅基流动 `12/1` 公告）同一天结束** —— **两条渠道同一个截止，说明是模型侧的免费窗口**；「每账号限一次」+「电脑端核销」仍会卡人。 硅基流动 `12/16`–`12/20` 转 `2` 折。",
        r41, deadline="**`12/15`（聚合层逐字「到 `12月15日`」· 距今 `10` 天）**")

# ============================== 4.2 ==============================
set_row("OpenRouter 免费档", "OpenRouter 免费档（**官方 API 目录口径",
        "🟢 **`468 → 472`（`+4`）：`max_price=0` `15`、`:free` `12`、`prompt=0` `16`、`:batch` `90`、`:tee` `4`**。 **新增 `qwen4-35b-a3b` 与 `tinsel-alpha`（皆 `1M`，后者 `$0`）；另 `2` 条 `createdAt` 不在窗口内**。 **`glm-5.3-flash:batch` 仍 `0.153×`。**",
        r42,
        name="🟢 **OpenRouter 免费档（**官方 API 目录口径 · `472/16/12`**）**")

set_row("OpenCode 免费清单", "`OpenCode` 免费模型清单",
        "🟡 **`110,887` 字节（`+1,303`，四周来首次变化）、免费段 `12` 个唯一 `id`（`+2`：`subq-savant-1.4-free`、`tinsel-alpha-free`）**。 **`beam-free` 第 `4` 期未回归。** `tinsel-alpha` 与 `OpenRouter` 的 `stealth/tinsel-alpha` 同日同现，是本期唯一成立的跨目录验证。",
        r42)

set_row("Token 羊毛", "`AIHOT` 的「Token 羊毛」",
        "🟡 **第 `27` 期：`¥774`（`+1`）、项目 `66` 项 / 卡册 `66` 张（`−1`）** —— **卡少一张、钱多一元（第 `4` 次反向）**。 页面自报「`12月5日更新：共 66 项（可折算 ¥774）`」；**静态只渲染 `47` 张卡，故本期不做逐张归因**（避坑 `389`）。 **金额只对可折价卡求和，两个数不互校。**",
        r42)

set_row("Antigravity 个人免费档", "`Google Antigravity` 个人免费档",
        "🟢 **逐字 `$0/month`（`182,081` 字节，`+93`）。 免费档仍是 `1` 个模型（`Gemini 4 Hydrogen`）、`Will be removed` `0` 处（第 `5` 期）**；三档名保持。 首页同期 `+7,801` 字节 —— **两个页面不同步**。 `Baseline agent quota` 仍无数字（第 `20` 期）。",
        r42)

set_row("ERNIE Base", "百度开源 `ERNIE-5.5-Flash-Base`",
        "🟢 **`060` 期首次登记 · `FP8` 与 `BF16` 双仓。 本期 `7,897` / `3,299`（合计 `11,196`，`+166`）、`likes` `319` / `51`（`+1`/`0`，只读绝对值）**。 **基座权重面向训练者，不是「拿来就跑」的档**（避坑 `363`）。",
        r42)

set_row("ERNIE Preview", "百度 `ERNIE-5.5-Flash-Preview` 开放权重",
        "🟢 **已开放权重。 三仓 `12,838` / `1,988` / `2,688`（合计 `17,514`，`+3,010`）、`likes` `430` / `31` / `27`（`+7`）**；`?author=baidu` 仍 `43` 仓。 `Apache-2.0`、`142` 分片。 **下载涨、点赞几乎不动（见第三章第 `1` 条）。**",
        r42)

set_row("Inkling Mini", "`thinkingmachines/Inkling-2-Mini` 开放权重",
        "🟢 **`335,645` 下载（`+35,117`）、`likes` `3,966`（**`−92`**）** —— **本期唯一「下载涨、点赞跌」的仓**。 **社区 `unsloth` 的 `GGUF` 版 `5,151,924` 级（上期读数），仍是官方仓的十余倍**。 **同门 `Small` 的 `1.88` 倍不变。**",
        r42)

set_row("Inkling Small", "`thinkingmachines/Inkling-2-Small` 开放权重",
        "🟢 **`178,843` 下载（`+18,965`）、`likes` `675`（`+15`）**。 **同门 `Mini` 的累计仍是它的 `1.88` 倍**；`lastModified` 仍停 `11/20 14:09Z`。",
        r42)

set_row("Hy4 flash 权重", "腾讯混元 `Hy4 flash` 开放权重",
        "🟢 **（`072` 期补入）三仓 `gated: false`。 本期 `21,105` / `4,077` / `1,849`（合计 `27,031`，`+2,687`）、`likes` `586` / `28` / `25`（合计 `639`，`+2`）** —— **下载涨 `2,687`、点赞只涨 `2`**。 许可 `Apache 2.0` 派生 + `§10`：对外 `MaaS` 过 `$50M` 或 `1` 亿 `MAU` 须另签。",
        r42)

set_row("Hy4 770B", "腾讯混元 `Hy4`（旗舰",
        "🟢 **（`075` 期补登）两仓 `Hy4` / `Hy4-base` 为 `7,876` / `1,713`（合计 `9,589`，`+1,120`）、`likes` `173` / `11`（`+6`）**。 **`BF16` 约 `1.5TB`、`FP8` 约 `770GB` —— 开放≠可本地跑**；量化走 `AngelSlim/Hy4-GGUF`。",
        r42)

set_row("LongCat-2.5", "美团 `LongCat-2.5`",
        "🟢 **已公开。 `downloads` `5,349`（`+402`）、`likes` `142`（`0`）**。 **同门 `LongCat-2.0` 本期 `2,411`（`0`）、`likes` `285`（`0`）—— 两个仓的点赞都停在原值**；`083` 起定的规矩是「不解释、只记方向」。",
        r42)

set_row("Phai-A1", "范式（`Phai`）`Phai-A1-35B-1M`",
        "🟢 **（`073` 期补入）`35.1B`、`apache-2.0`、`29` 文件、`926` 下载（`+29`）/ `47` 赞（`+1`）**。 同门 `Phai-M1` **`8,676`（`+6,495`）/ `13` 赞（`+1`）** —— **下载涨 `3` 倍、点赞几乎不动**；`M1` 是 `LTX-2.x Community License`，**同门两个许可不能互套**。",
        r42)

set_row("Ergo", "亚马逊 `Ergo` 开放权重",
        "🟢 **四仓 `20,274` / `3,065` / `1,506` / `3,116`（合计 `27,961`，`+12,523`）、`likes` `2,303` / `136` / `35` / `84`（`2,558`，`+272`）**。 **`dspark` 超过 `mxfp8` 两倍** —— 同模型不同精度不能合并；许可可商用，**MaaS 年营收超 `$20M` 须另签**。",
        r42)

set_row("Unlimited-SVG", "百度文心 `Unlimited-SVG` 开放权重",
        "🟢 **生效中（第 `5` 期）。 `downloads 24,016`（`+3,956`）/ `likes 1,866`（`+230`，只读绝对值）、`19` 文件、`MIT`、单分片** —— **下载与点赞本期同向**；`lastModified` 仍是 `12/1 10:09Z`。 总参未读出，不写。",
        r42)

set_row("AutoClaw 小红书", "智谱 `AutoClaw` 小红书分享活动",
        "🟢 **生效中（第 `6` 天）。 每人限一次、笔记须保持公开；`10M` 是周福利的 `1/10`**。 **同站周更 `M11W5` 第 `14` 期 `404`（本周已过 `6` 天）、`M11W4` 已收口 —— 这条分享活动是当前唯一在架的领额度入口。**",
        r42)

set_row("MiniMax 第二版", "`MiniMax H3-Image` `4K` 五折 · 第二版",
        "🟠 **第二版第 `17` 天仍在架（页 `313,058`，`+4` 字节，六个关键词与六档折后价一字未变）。 `1660` 门槛 `2` 处仍在**，`2026-11-18` / `截止` / `结束` 各 `0` 命中。 **六日六值 `+1,959` / `−403` / `+12` / `+2,137` / `−49` / `+4` 都不是条目变化**（避坑 `343`）；**文案里没有任何日期 —— 不替它排日。**",
        r42)

set_row("Qwen4-Max", "🟡 **阿里 `Qwen4-Max` 发布",
        "🟡 **承诺已兑现且已起量：`Qwen4-35B-A3B` 详情 `63,617` 下载 / `4,781` 赞、`-FP8` `36,015` / `469`、`unsloth` 的 `GGUF` `3,578,373`**。 `OpenRouter` 端点价 `$1.425` / `$4.275` ＝ 官方价 `0.95` 倍且 `discount: 0`；同族小尺寸另以 `$0.06` / `$0.36` 上架。",
        r42,
        deadline="**无截止日（付费旗舰；小尺寸 `Qwen4` 已开源 —— 型号与许可证见状态列）**")

set_row("GPT-6.2", "OpenAI `GPT-6.2 Astra`",
        "🟡 **名单 `Plus` / `Pro` / `Enterprise` / `Edu`，`Free` 不在其中。 `OpenRouter` 本期未单查（`GPT-6.2` 系列条目仍在目录）、无 `:free`（第 `19` 天）**；`chatgpt.com/pricing` 连续读不到正文。",
        r42)

set_row("Ling", "`inclusionAI` `Ling` 家族",
        "🟠 **本期未重取目录**（`088` 为 `5` 条：`ling-3.2-air` `$0.50/$1.00`、`ling-3.1-flash` 已上调、`ling-3.0-flash`、`ling-3.0-flash-vl`、`lingsante-3.1-air-vl`）。 **上调是否延续，下期核**；`ling-3.2-flash` 与 `ling-3.0-tiny` 未回归。",
        r42)

set_row("inkling API", "`thinkingmachines/inkling-2-mini` 进入",
        "🟡 **（`076` 期观测位）本期未重取端点接口，沿用 `088` 读数：端点 `6`、provider `4`、价点 `6`，地板 `Darkbloom` `$0.02625` / `$0.105`，顶档 `PrimeIntellect` `$0.15` / `$0.60`，`5.71×`。 **价点是快照，不作趋势**；无 `:free`（第 `18` 天）。",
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

assert "全量 202 条移入" in sec4

# ------------------------------------------------------------ ④ 组装
parts = []
for name in ("a", "b", "c"):
    p = WS + ".workbuddy/parts089_" + name + ".md"
    parts.append(io.open(p, encoding="utf-8").read().rstrip("\n"))

md = "\n\n".join(parts) + "\n\n" + sec4
io.open(NEW, "w", encoding="utf-8", newline="\n").write(md)

disk = io.open(NEW, encoding="utf-8").read()
assert "第 089 期" in disk
assert "####" not in disk
for h in ("## 摘要（3 秒版）", "## 一、", "## 二、", "## 三、", "## 四、限时活动与截止时间表",
          "## 五、", "## 六、", "## 七、", "## 八、", "## 九、"):
    assert disk.count(h) == 1, (h, disk.count(h))
assert len(re.findall(r"^### ④ 本期第四章脚注", disk, flags=re.M)) == 1
assert "附录 088" not in disk
assert "FOOT089" in disk
assert "|" not in "".join(cells_of(r)[2] for r in r42)
print("written", NEW, len(disk.encode("utf-8")), "bytes")
print("改写 4.1 =", len([e for e in EDITED if e[1] == "4.1"]),
      "｜4.2 =", len([e for e in EDITED if e[1] == "4.2"]))
print("附录指针 =", disk.count("附录 089"))
