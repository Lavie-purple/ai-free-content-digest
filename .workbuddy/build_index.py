# -*- coding: utf-8 -*-
"""生成根目录 INDEX.md 期号索引。

用法：
    python build_index.py

为什么做这个：
    日报是平铺在根目录的，到 20 期以后没法靠肉眼找。索引把「期号 / 日期 / 主题 /
    体量 / 网页版有无 / 避坑编号区间」拉成一张表，一眼能定位到要哪期。
    这里**不做物理归档**（不把旧期挪进子目录）——因为自动化需要跨期回读历史
    日报来避免重复，挪走会打断它。索引解决"找得到"，不牺牲"读得到"。
"""
import io, json, os, re

WS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(WS, "INDEX.md")
DEF = "AI免费内容与权益速递-"

# ---------------------------------------------------------------- 头条台账
# 2026-11-06 用户要求：往期总目录只显示「当天发生了什么」这条新闻本身，
# 不要把「本报告改进了什么 / 纠错 / 挂账 / 补登 / 口径 / 轮次 / 方法论」当头条。
# 那些内容留在正文里给读者看即可，不占头条位。
# 头条改由 data/headlines.json 显式登记；新增一期必须登记，
# check_headlines.py 会守（缺行或写回元叙述即 exit 1）。
HEADLINES_PATH = os.path.join(WS, ".workbuddy", "data", "headlines.json")


def load_headlines():
    if not os.path.exists(HEADLINES_PATH):
        return {}
    with io.open(HEADLINES_PATH, encoding="utf-8") as f:
        d = json.load(f)
    return {k: v for k, v in d.items() if not k.startswith("_")}


HEADLINES = load_headlines()


def tables_in(text):
    n, prev = 0, False
    for ln in text.split("\n"):
        cur = ln.strip().startswith("|")
        if cur and not prev:
            n += 1
        prev = cur
    return n


def pit_range(text):
    """取本期避坑编号区间。

    ⚠️ 051 期修的坑：原正则 `^##+[^\n]*避坑[^\n]*` 会**抢先命中正文里的小节标题**
    （051 期的 `### 3. Anthropic news：…避坑 208 连续第 3 期命中`），
    导致抓到错误段落、编号全空、INDEX 显示「—」。
    **修法：只认二级标题 `## `（`^## ` 恰好两个井号，后面不能是井号）** ——
    即避坑章是「章级」标题（`## 六、避坑提示…`），正文里的 `###` 小节不算。
    **判据口径写在函数注释里（与 lint_table 同规矩）。**
    """
    m = re.search(r"(?ms)^## [^#\n]*避坑[^\n]*\n(.*?)(?=^## |\Z)", text)
    if not m:
        # 兜底：二级标题没命中时，退回「任意层级但必须是最后一个匹配」——
        # 取所有候选中**位置最靠后**的那个（避坑章在正文之后）。
        cands = list(re.finditer(r"(?ms)^#{2,}[^\n]*避坑[^\n]*\n(.*?)(?=^## |\Z)", text))
        if not cands:
            return "—"
        m = cands[-1]
    nums = [int(x) for x in re.findall(r"(?m)^\s*(?:\*\*)?(\d{1,3})(?:\*\*)?\s*[\.、)）·]", m.group(1))]
    return "%d–%d" % (min(nums), max(nums)) if nums else "—"


def _date_tagline(text):
    """取刊头日期行里的「本期定位」，不依赖行尾格式。

    与 build_index_web.py 的同名函数保持一致（两个索引脚本独立运行、各自一份）。
    ⚠️ 058 期起刊头日期行在结尾 `**` 后多了一个句号，旧正则要求
    ``\\*\\*\\s*$`` 因而整条失配，静默回退到「主题」行 → 058/059/060
    三期都显示成同一句固定主题。改为按行首日期认行、单独剥行尾标记。
    """
    for ln in text.split("\n")[:8]:
        if re.match(r"^\*\*\d{4}-\d{2}-\d{2}（[^）]*）·\s*", ln):
            s = re.sub(r"^\*\*\d{4}-\d{2}-\d{2}（[^）]*）·\s*", "", ln)
            return re.sub(r"\*\*\s*[。.!！]?\s*$", "", s.rstrip()).strip()
    return None


_LEAD_RE = re.compile(r"^本期(?:头条)?是\s*")
_EPISODE_RE = re.compile(r"^本期是「(.+?)」的一期\**\s*——\s*")


def _strip_lead(s):
    """剥掉刊头定位语的引导壳，目录里直接露头条（2026-11-06 用户要求）。

    与 build_index_web.py 的同名函数保持一致（两个索引脚本独立运行、各自一份）。
    · 040–058「本期头条是「…」」：只剥引导词，保留引号（054–056 引号有嵌套）。
    · 059/060「本期是「X」的一期 —— 说明」：整段壳换成「X —— 说明」。
    · 001–039 是「刷新版」这类副题，没有壳，原样返回。
    """
    if not s:
        return s
    m = _EPISODE_RE.match(s)
    if m:
        return m.group(1) + " —— " + s[m.end():]
    return _LEAD_RE.sub("", s, count=1)


def theme_of(text, no=None):
    """取本期定位。

    优先取日期行后面的**副题**（如「刷新版」「分发入口专题版」），因为「主题」行
    各期几乎一样（都是"AI 免费内容发布 · 免费内容 · 免费额度"），没有区分度。
    001 期的日期行没有副题（格式是「第 001 期 · 日期」），回落到主题行。
    """
    # 台账优先：与 build_index_web.py 保持同一真源
    if no and no in HEADLINES:
        return HEADLINES[no]
    tagline = _date_tagline(text)
    if tagline:
        return _strip_lead(tagline)
    m = re.search(r"(?m)^\*\*主题[：:]\s*(.+?)\*\*\s*$", text)
    if m:
        return _strip_lead(m.group(1).strip())
    m = re.search(r"(?m)^\*\*(.+?)\*\*\s*$", text.lstrip("\n").split("\n", 1)[-1])
    return _strip_lead(m.group(1).strip()) if m else "—"


def main():
    files = sorted(fn for fn in os.listdir(WS)
                   if re.match(r"^" + re.escape(DEF) + r".*\.md$", fn))
    rows, tot = [], 0
    for idx, fn in enumerate(files, 1):
        p = os.path.join(WS, fn)
        txt = io.open(p, encoding="utf-8").read()
        m = re.search(r"第\s*(\d{3})\s*期", fn)
        no = m.group(1) if m else "%03d" % idx
        d = re.search(r"(\d{4}-\d{2}-\d{2})", fn)
        size = os.path.getsize(p)
        tot += size
        hp = os.path.splitext(p)[0] + ".html"
        html = "%d B" % os.path.getsize(hp) if os.path.exists(hp) else "—"
        rows.append((no, d.group(1) if d else "—", theme_of(txt, no), size, tables_in(txt), html, pit_range(txt), fn))

    led = os.path.join(WS, "AI信息源分级清单-T0-T4.md")
    ledstat = "—"
    if os.path.exists(led):
        lt = io.open(led, encoding="utf-8").read()
        tiers = [int(x) for x in re.findall(r"(?m)^## T\d[^\n]*?（(\d+)）", lt)]
        ledstat = "%d 条（%s）" % (sum(tiers), " / ".join("T%d %d" % (i, n) for i, n in enumerate(tiers)))

    dl = os.path.join(WS, ".workbuddy", "data", "deadlines.csv")
    dlstat = "—"
    if os.path.exists(dl):
        n = sum(1 for _ in io.open(dl, encoding="utf-8-sig")) - 1
        dlstat = "%d 条" % n

    L = []
    L.append("# AI 免费内容与权益速递 · 期号索引")
    L.append("")
    L.append("> 本文件由 `.workbuddy/build_index.py` **自动生成，请勿手工编辑**。")
    L.append("> 重建：`python .workbuddy/build_index.py`")
    L.append("")
    L.append("共 **%d 期**（%s ~ %s），Markdown 合计 **%d B ≈ %.0f KB**。"
             % (len(rows), rows[0][1] if rows else "—", rows[-1][1] if rows else "—", tot, tot / 1024.0))
    L.append("")
    # 免费速查（047 期结构改造后新增）：条数直接数 CSV，不手写
    _qp = os.path.join(WS, ".workbuddy", "data", "quick_items.csv")
    if os.path.exists(_qp):
        _qn = max(sum(1 for _ in io.open(_qp, encoding="utf-8-sig")) - 1, 0)
        L.append("**站点首页**就是这份速查：**[《免费速查》](index.html)**"
                 "（`index.html` 与 [`quick.html`](quick.html) 同字节）—— **%d 条**，一条一行，"
                 "只写给什么 / 能拿多少 / 到期日 / 门槛。" % _qn)
        L.append("")

    # 常驻权益总账（047 期起）：条数直接数文件，不手写
    _lp = os.path.join(WS, "常驻权益总账.md")
    if os.path.exists(_lp):
        _lt = io.open(_lp, encoding="utf-8").read()
        _n = sum(1 for _l in _lt.split("\n")
                 if _l.strip().startswith("|") and not re.match(r"^\|\s*-", _l.strip()))
        L.append("另有 **《常驻权益总账》**（`常驻权益总账.md` ／ 网页版 `standing.html`）："
                 "**%d 条**没有确切截止日的长期权益，全量原文、不逐期重印。" % max(_n - 1, 0))
        L.append("")
    L.append("| 期号 | 日期 | 本期定位 | md 体积 | 表格 | 网页版 | 避坑编号 |")
    L.append("| --- | --- | --- | --- | --- | --- | --- |")
    for no, d, th, size, tb, html, pit, fn in rows:
        L.append("| **%s** | %s | %s | %s B | %d | %s | %s |" % (no, d, th, format(size, ","), tb, html, pit))
    L.append("")
    L.append("## 台账与结构化数据（内部，不对外展示）")
    L.append("")
    L.append("- **信源分级台账** `AI信息源分级清单-T0-T4.md`：%s" % ledstat)
    L.append("- **截止时间表** `.workbuddy/data/deadlines.csv`：%s（由 `extract_deadlines.py` 从最新一期重建）" % dlstat)
    L.append("- **已固化条目库** `.workbuddy/data/frozen_items.md`（防重复往期）")
    L.append("- **待澄清口径** `.workbuddy/data/open_questions.md`")
    L.append("- **信源命中统计** `.workbuddy/data/source_hits.csv`（品牌提及口径，用于筛零命中源）")
    L.append("")
    L.append("## 工具链（`.workbuddy/`，均可**不传参自动取最新一期**）")
    L.append("")
    L.append("| 脚本 | 作用 |")
    L.append("| --- | --- |")
    for s, d in [("build_web.py", "日报 md → 单文件网页版（自包含，0 外部引用）"),
                 ("verify_web.py", "编译后必跑：表格列数/行数、保真度、标签闭合、状态格"),
                 ("probe_layout.py", "UI 量测：表格列宽满足度 / 搜索框可用宽 / 装饰元素压字（需 Edge）"),
                 ("probe_mobile.py", "手机端量测：320–414px 四档视口 / 触控目标 / 溢出 / 首列粘性（需 Edge）"),
                 ("snap_mobile.py", "手机端截图：iframe 造窄视口，11 个镜头，md5 判重（需 Edge）"),
                 ("audit_color.py", "配色审计：语义色色距 + WCAG 对比度 + opacity 叠加后实测值"),
                 ("extract_deadlines.py", "第四章截止表 → deadlines.csv"),
                 ("check_deadlines.py", "截止巡检：过期未更新 / N 天内到期（`--days` / `--today`）"),
                 ("check_frozen.py", "出刊前防重复：比对已固化条目库，有重复则 exit 1"),
                 ("check_tables.py", "出稿后核对：逐表列数一致性 + 避坑编号跨期连续性"),
                 ("build_source_hits.py", "信源命中统计 → 回写台账 + 导出 CSV"),
                 ("build_index.py", "重建本索引（INDEX.md）"),
                 ("build_quick.py", "极速视图 → `quick.html` **与站点首页 `index.html`（同字节）**；一条一行只答四问"),
                 ("build_index_web.py", "往期总目录 → `archive.html`（2026-11-02 起；根路径已让给极速视图）"),
                 ("run_all.py", "工具链统一入口：一把跑完并保证日志是 UTF-8（PowerShell 捕获会乱码）")]:
        L.append("| `%s` | %s |" % (s, d))
    L.append("")
    L.append("## 版本控制与线上地址")
    L.append("")
    L.append("远端仓库：`Lavie-purple/ai-free-content-digest`（GitHub，**public**）")
    L.append("")
    L.append("站点首页（GitHub Pages）：https://lavie-purple.github.io/ai-free-content-digest/")
    L.append("")
    L.append("> 根路径 `index.html` **就是极速视图本体**（`build_quick.py` 生成，与 `quick.html` **逐字节相同**，"
             "2026-11-02 起用户要求「以后每天运行都把极速视图作为首页」）。"
             "往期总目录在 `archive.html`（`build_index_web.py` 生成），从极速视图页脚「历史各期索引」进入。"
             "GitHub Pages 的根路径只认 `index.html` / `index.md`，"
             "而日报文件名带中文，故必须显式生成此文件，否则根路径会 404。")
    L.append("")

    io.open(OUT, "w", encoding="utf-8", newline="\n").write("\n".join(L))
    print("索引 -> %s" % os.path.relpath(OUT, WS))
    print("收录 %d 期，md 合计 %d B" % (len(rows), tot))
    for no, d, th, size, tb, html, pit, fn in rows:
        print("  第%s期 %s %-38s %7d B 表%-3d html:%-8s 避坑%s" % (no, d, th[:38], size, tb, html, pit))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
