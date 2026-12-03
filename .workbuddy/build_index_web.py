# -*- coding: utf-8 -*-
"""生成「往期总目录」页 archive.html（站点根路径的 index.html 已让给极速视图）。

为什么需要它：
    GitHub Pages 访问根路径时只认 index.html / index.md。日报文件名带中文
    （AI免费内容与权益速递-第006期-2026-09-17.html），根路径下没有 index.html
    就会返回 404 —— 页面提示原话是「For root URLs you must provide an
    index.html file」。

**2026-11-02 起（用户要求「以后每天运行都把极速视图作为首页」）：**
    · `index.html` = 极速视图本体，由 `build_quick.py` 与 `quick.html` 同字节写出；
    · 本脚本产出的「总目录」改名为 `archive.html`，从极速视图页脚
      「历史各期索引」进入。**根路径不再经过中转页** —— 打开站点第一眼
      就是「现在有什么免费、能拿多少、到什么时候、什么门槛」。
    · 这页仍保留三视图切换器（三格都不高亮：它不是三个视图之一，是它们的目录），
      方便从目录直接跳极速 / 完整 / 总账。

用法：
    python .workbuddy/build_index_web.py
"""
import html as H
import io
import json
import os
import re
import urllib.parse

WS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import sys as _sys
_sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import viewswitch
import themeswitch
OUT = os.path.join(WS, "archive.html")
DEF = "AI免费内容与权益速递-"

ACCENT = "#bf3327"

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
    m = re.search(r"(?ms)^##+[^\n]*避坑[^\n]*\n(.*?)(?=^## |\Z)", text)
    if not m:
        return "—"
    nums = [int(x) for x in re.findall(r"(?m)^\s*(?:\*\*)?(\d{1,3})(?:\*\*)?\s*[\.、)）·]", m.group(1))]
    return "%d–%d" % (min(nums), max(nums)) if nums else "—"


def _date_tagline(text):
    """取刊头日期行里的「本期定位」，不依赖行尾格式。

    ⚠️ 058 期踩过的坑：旧规则是 ``\\*\\*日期（周X）· (.+?)\\*\\*\\s*$``，
    要求整行**以 `**` 结尾且后面只能是空白**。058 起刊头在结尾 `**` 后
    多写了一个句号（`……没更新）**。`），整条规则静默失配 → 回退到
    `**主题：…**` 行 → 058/059/060 三期在目录里全显示成同一句固定主题
    「AI 免费内容发布 · 免费内容（生成/分发）· 免费额度」，看不出头条。
    现在改为：只扫刊头前 8 行，按「行首 `**日期（周X）·`」认行，
    再单独剥掉行尾 `**` 与可选句末标点，换行尾写法也不影响。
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

    · 040–058 写「本期头条是「…」—— 说明」／「本期头条是 …」：
      只剥「本期头条是」，**保留引号** —— 引号是各期正文里引述标题的一部分，
      且 054–056 的引号有嵌套，盲目删「」会把句子切坏。
    · 059/060 写「本期是「X」的一期 —— 说明」：「的一期」不是头条内容，
      整段壳换成「X —— 说明」。
    · 001–039 本来就是「刷新版」「分发入口专题版」这类副题，没有壳，原样返回。
    """
    if not s:
        return s
    m = _EPISODE_RE.match(s)
    if m:
        return m.group(1) + " —— " + s[m.end():]
    return _LEAD_RE.sub("", s, count=1)


def theme_of(text, no=None):
    # 台账优先：目录头条是显式登记的新闻事件，不再从刊头定位语推导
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


def abstract_of(text, n=4, maxlen=110):
    """从「摘要（3 秒版）」里取前 n 条要点，去掉 markdown 标记，并截断到 maxlen 字。

    首页是索引页、不是正文页：单条摘要动辄三四百字，四条铺开就把首页拉得很长，
    反而看不见下面的往期列表和两个入口按钮。想看全文点进去即可。
    """
    m = re.search(r"(?ms)^##+[^\n]*摘要[^\n]*\n(.*?)(?=^## |\Z)", text)
    if not m:
        return []
    out = []
    for ln in m.group(1).split("\n"):
        t = ln.strip()
        if not re.match(r"^[-*]\s+", t):
            continue
        t = re.sub(r"^[-*]\s+", "", t)
        t = re.sub(r"\*\*", "", t)
        t = re.sub(r"`([^`]*)`", r"\1", t)
        t = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", t)
        t = re.sub(r"^\s*[0-9]+[\.、)]\s*", "", t)
        if len(t) > maxlen:
            t = t[:maxlen].rstrip("，、；：,;: ") + "…"
        if t:
            out.append(t)
        if len(out) >= n:
            break
    return out


def url_of(fn):
    """中文文件名 → 可点击 URL（RFC 3986 百分号编码）。"""
    return urllib.parse.quote(fn)


def main():
    files = sorted(fn for fn in os.listdir(WS)
                   if re.match(r"^" + re.escape(DEF) + r".*\.md$", fn))
    if not files:
        raise SystemExit("工作区里没找到日报 md")

    issues = []
    tot_md = 0
    for idx, fn in enumerate(files, 1):
        txt = io.open(os.path.join(WS, fn), encoding="utf-8").read()
        m = re.search(r"第\s*(\d{3})\s*期", fn)
        no = m.group(1) if m else "%03d" % idx
        d = re.search(r"(\d{4}-\d{2}-\d{2})", fn)
        size = os.path.getsize(os.path.join(WS, fn))
        tot_md += size
        hp = os.path.splitext(fn)[0] + ".html"
        has_html = os.path.exists(os.path.join(WS, hp))
        issues.append({
            "no": no, "date": d.group(1) if d else "—", "theme": theme_of(txt, no),
            "size": size, "tables": tables_in(txt), "pit": pit_range(txt),
            "md": fn, "html": hp if has_html else None,
            "abstract": abstract_of(txt),
        })

    issues.reverse()          # 新的在前
    latest = issues[0]
    rest = issues[1:]
    total_words = sum(len(re.sub(r"\s", "", io.open(os.path.join(WS, i["md"]), encoding="utf-8").read()))
                      for i in issues)

    # 台账/信源统计
    led = os.path.join(WS, "AI信息源分级清单-T0-T4.md")
    tiers, src_total = [], 0
    if os.path.exists(led):
        lt = io.open(led, encoding="utf-8").read()
        tiers = [int(x) for x in re.findall(r"(?m)^## T\d[^\n]*?（(\d+)）", lt)]
        src_total = sum(tiers)

    def esc(t):
        return H.escape(t, quote=True)

    def mdstrip(t):
        """剥掉 Markdown 标记，只留文字。

        首页是把 md 的**标题行**直接搬过来用的，而标题里带 `**粗体**` 与 `反引号`，
        不做处理就会在门面上原样露出星号（实测 048 期头条有 10 个 `**`、18 个反引号）。
        只去标记、不改字，所以不会影响信息。
        """
        t = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", t)   # [文字](链接) -> 文字
        t = re.sub(r"\*\*|__|~~|`", "", t)
        return t

    # ---------------------------------------------------------------- 大卡片
    def title_of(t, maxlen=60):
        """卡片标题取「本期定位」的**第一句**。

        056 期起，日报日期行后面的定位语有时是一整段（056 期那条 190 多字：
        「本期头条是『OpenAI 官方第一次把…』」），直接当 h2 会把整屏占满、
        目录页的往期列表要滚很久才看得到。只截第一句，余下的读者点进正文看。
        """
        t = mdstrip(t)
        if len(t) <= maxlen:
            return t
        cut = t[:maxlen]
        for p in ("。", "；", "——", "，"):
            i = cut.rfind(p)
            if i >= 20:
                return cut[:i] + "…"
        return cut.rstrip("，、；：,;: ") + "…"

    def big_card(it):
        btns = []
        if it["html"]:
            btns.append('<a class="btn primary" href="%s">读网页版 →</a>' % esc(url_of(it["html"])))
        btns.append('<a class="btn" href="%s">看 Markdown</a>' % esc(url_of(it["md"])))
        ab = ""
        if it["abstract"]:
            li = "".join("<li>%s</li>" % esc(x) for x in it["abstract"])
            ab = '<ul class="abs">%s</ul>' % li
        return """<article class="card big">
  <div class="tagline"><span class="dot"></span>最新一期</div>
  <div class="metaline"><b>第 %s 期</b><span class="sep">·</span>%s<span class="sep">·</span>%s 字<span class="sep">·</span>%d 张表</div>
  <h2><a href="%s">%s</a></h2>
  %s
  <div class="acts">%s</div>
</article>""" % (
            esc(it["no"]), esc(it["date"]), format(it["size"], ","), it["tables"],
            esc(url_of(it["html"] or it["md"])), esc(title_of(it["theme"], 80)), ab, "".join(btns))

    # ---------------------------------------------------------------- 小行
    def row(it):
        link = it["html"] or it["md"]
        kind = "网页版" if it["html"] else "Markdown"
        return """<li class="row">
  <a href="%s">
    <span class="no">%s</span>
    <span class="d">%s</span>
    <span class="th">%s</span>
    <span class="pit">避坑 %s</span>
    <span class="kind">%s</span>
  </a>
</li>""" % (esc(url_of(link)), esc(it["no"]), esc(it["date"][5:]), esc(title_of(it["theme"], 72)),
            esc(it["pit"]), kind)

    from datetime import date
    issue_range = "%s ~ %s" % (issues[-1]["date"], issues[0]["date"])
    today = date.today().isoformat()

    DOC = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>AI 免费内容与权益速递 · 往期总目录</title>
<meta name="description" content="每天筛出 AI 免费额度、免费内容与分发入口的新变化，只做增量与纠错。已出 __CNT__ 期。">
<meta property="og:title" content="AI 免费内容与权益速递">
<meta property="og:description" content="每天筛出 AI 免费额度、免费内容与分发入口的新变化，只做增量与纠错。">
<meta property="og:type" content="website">
<meta name="color-scheme" content="light dark">
__TS_HEAD__
<style>
:root{
  --bg:#f2eee5; --surface:#fbf9f3; --surface-2:#f6f2e8;
  --ink:#1b1913; --ink-2:#3a362d; --muted:#5f584a; --faint:#736a5a;
  --rule:rgba(27,25,19,.16); --rule-2:rgba(27,25,19,.34); --rule-strong:rgba(27,25,19,.62);
  --accent:__ACCENT__; --accent-ink:#a02a20; --accent-soft:rgba(191,51,39,.10);
  --fd:Georgia,"Times New Roman","Source Han Serif SC","Songti SC","SimSun",serif;
  --fu:-apple-system,"Segoe UI","Microsoft YaHei","PingFang SC","Hiragino Sans GB",sans-serif;
  --fm:"Cascadia Mono",Consolas,"JetBrains Mono",Menlo,monospace;
  --shadow:0 1px 2px rgba(40,32,20,.10),0 8px 28px rgba(40,32,20,.07);
  --ease:cubic-bezier(.16,1,.3,1);
}
__TS_DARK__
*,*::before,*::after{box-sizing:border-box}
body{
  margin:0; background:var(--bg); color:var(--ink);
  font-family:var(--fu); line-height:1.85; -webkit-text-size-adjust:100%;
  overflow-wrap:break-word;
}
body::before{
  content:""; position:fixed; inset:0; pointer-events:none; z-index:0;
  background:radial-gradient(70rem 42rem at 8% -12%, var(--accent-soft), transparent 62%);
}
.wrap{position:relative; z-index:2; max-width:880px; margin:0 auto; padding:56px 24px 88px}
a{color:inherit}
header.top{border-bottom:3px solid var(--ink); padding-bottom:18px; margin-bottom:8px}
.kicker{
  font-family:var(--fm); font-size:12px; letter-spacing:.16em; text-transform:uppercase;
  color:var(--muted); display:flex; justify-content:space-between; gap:16px; flex-wrap:wrap;
  padding-bottom:10px;
}
.kicker em{font-style:normal; color:var(--accent-ink)}
/* 期号与皮肤切换按钮同一格（2026-11-23）：单独再加第四格会把三个 span 挤成四等分 */
.kicker .kick-last{display:inline-flex; align-items:center; gap:10px}
h1{
  font-size:clamp(30px,5.2vw,46px); line-height:1.14; margin:0 0 12px;
  font-weight:800; letter-spacing:-.01em;
  /* 手机上「每天，哪些 AI 能力可以免费用」正好卡在折行临界点，
     第二行只剩一个「用」字。balance 让两行长度均匀。 */
  text-wrap:balance;
}
.lede{
  font-family:var(--fd); font-size:17px; line-height:1.9; color:var(--ink-2);
  margin:0 0 18px; max-width:60ch;
}
.lede strong{color:var(--ink); font-weight:700}
/* 目录页里的「回首页」与「极速视图」链接：不写上划线会跟正文糊成一片 */
.kicker a,.lede a{color:var(--accent-ink); text-decoration:none; border-bottom:1px solid var(--rule-2)}
.kicker a:hover,.lede a:hover{border-bottom-color:var(--accent)}
/* 极速视图精选卡里的一句定位语（2026-11-01 起：首页默认视图 = 极速） */
.qlede{
  font-family:var(--fd); font-size:15.5px; line-height:1.85; color:var(--ink-2);
  margin:0 0 18px; max-width:64ch;
}
.qlede strong{color:var(--ink); font-weight:700}
.stats{
  display:flex; gap:22px; flex-wrap:wrap; font-family:var(--fm); font-size:12.5px;
  color:var(--muted); padding-top:4px;
}
.stats b{color:var(--ink); font-weight:700; font-size:15px; margin-right:4px}
section{margin-top:44px}
.slabel{
  font-family:var(--fm); font-size:11px; letter-spacing:.18em; text-transform:uppercase;
  color:var(--faint); padding-bottom:8px; margin-bottom:16px; border-bottom:1px solid var(--rule);
}
.card{
  background:var(--surface); border:1px solid var(--rule); border-radius:0 10px 10px 0;
  border-left:3px solid var(--accent); box-shadow:var(--shadow); padding:24px 26px;
}
.card .tagline{
  font-family:var(--fm); font-size:11px; letter-spacing:.16em; text-transform:uppercase;
  color:var(--accent-ink); display:flex; align-items:center; gap:7px; margin-bottom:10px;
}
.card .dot{width:7px;height:7px;border-radius:99px;background:var(--accent);display:inline-block}
.metaline{font-family:var(--fm); font-size:12.5px; color:var(--muted); margin-bottom:8px}
.metaline b{color:var(--ink)}
.metaline .sep{margin:0 8px; color:var(--faint)}
.card h2{
  font-size:clamp(22px,3.4vw,30px); line-height:1.3; margin:0 0 14px; font-weight:800;
}
.card h2 a{text-decoration:none; border-bottom:2px solid transparent; transition:border-color .18s}
.card h2 a:hover{border-bottom-color:var(--accent)}
ul.abs{list-style:none; margin:0 0 20px; padding:0; display:grid; gap:9px}
ul.abs li{
  position:relative; padding-left:19px; font-family:var(--fd); font-size:15.5px;
  line-height:1.85; color:var(--ink-2);
}
ul.abs li::before{
  content:""; position:absolute; left:2px; top:.8em; width:7px; height:1.5px; background:var(--accent);
}
.acts{display:flex; gap:10px; flex-wrap:wrap}
.btn{
  display:inline-block; padding:9px 18px; border-radius:99px; font-size:14px; font-weight:600;
  border:1px solid var(--rule-2); text-decoration:none; transition:all .18s var(--ease);
}
.btn:hover{border-color:var(--accent); color:var(--accent-ink); transform:translateY(-1px)}
.btn.primary{background:var(--ink); border-color:var(--ink); color:var(--bg)}
.btn.primary:hover{background:var(--accent); border-color:var(--accent); color:#fff}
ul.list{list-style:none; margin:0; padding:0; border-top:1px solid var(--rule)}
ul.list li.row{border-bottom:1px solid var(--rule)}
ul.list li.row a{
  display:grid;
  grid-template-columns:52px 68px minmax(0,1fr) auto auto;
  gap:14px; align-items:baseline; padding:13px 10px 13px 12px; text-decoration:none;
  border-left:3px solid transparent; transition:background .16s,border-color .16s;
}
ul.list li.row a:hover{background:var(--surface-2); border-left-color:var(--accent)}
.no{font-family:var(--fm); font-weight:700; color:var(--accent-ink); font-size:14px}
.d{font-family:var(--fm); font-size:12.5px; color:var(--faint)}
.th{font-size:14.5px; color:var(--ink-2); overflow-wrap:break-word}
.pit{font-family:var(--fm); font-size:11.5px; color:var(--faint); white-space:nowrap}
.kind{
  font-family:var(--fm); font-size:10.5px; letter-spacing:.06em; color:var(--muted);
  border:1px solid var(--rule); border-radius:3px; padding:1px 6px; white-space:nowrap;
}
footer{
  margin-top:56px; padding-top:20px; border-top:2px solid var(--ink);
  font-size:13.5px; color:var(--muted); line-height:1.9;
}
footer a{color:var(--accent-ink); text-decoration:none; border-bottom:1px solid var(--rule-2)}
footer a:hover{border-bottom-color:var(--accent)}
footer .fr{
  font-family:var(--fm); font-size:11px; letter-spacing:.12em; text-transform:uppercase;
  display:flex; justify-content:space-between; gap:14px; flex-wrap:wrap;
  padding-bottom:10px; margin-bottom:14px; border-bottom:1px solid var(--rule); color:var(--faint);
}
.warn{
  margin:26px 0 0; padding:14px 18px; border-left:3px solid var(--rule-strong);
  background:var(--surface-2); border-radius:0 8px 8px 0;
  font-size:13.5px; color:var(--muted); line-height:1.85;
}
/* ---------- 手机（<=600px）----------
   两个要点：
   ① 按钮做成 44px 高的真触控区（原来 36px 高、手机上不好点），且两个按钮等分整行；
   ② 往期列表改成「左列期号+日期上下排、右列标题跨两行垂直居中」的显式网格，
      不再靠 order 让浏览器自己摆——原写法在不同引擎下 d 的落点并不一致。 */
@media (max-width:600px){
  .wrap{padding:30px 16px 56px}
  .kicker{font-size:11px; letter-spacing:.12em; gap:6px 14px}
  h1{font-size:27px; line-height:1.2}
  .lede{font-size:16px; line-height:1.85; margin-bottom:16px}
  .stats{gap:12px 18px; font-size:12px}
  .stats b{font-size:14px}
  section{margin-top:34px}
  .slabel{font-size:10.5px; margin-bottom:14px}
  .card{padding:20px 18px}
  .metaline{font-size:12px}
  .card h2{font-size:21px; line-height:1.32; margin-bottom:12px}
  ul.abs{gap:10px; margin-bottom:18px}
  ul.abs li{font-size:15.5px; line-height:1.8}
  .acts{gap:10px}
  .btn{
    display:flex; align-items:center; justify-content:center;
    flex:1 1 auto; min-height:44px; padding:12px 16px; font-size:15px;
  }
  ul.list li.row a{
    grid-template-columns:46px minmax(0,1fr);
    grid-template-rows:auto auto;
    gap:2px 12px; align-items:center; padding:14px 10px 14px 12px;
  }
  .no{grid-column:1; grid-row:1; align-self:end; font-size:13.5px}
  .d{grid-column:1; grid-row:2; align-self:start; font-size:12px}
  .th{grid-column:2; grid-row:1 / span 2; font-size:15px}
  .pit,.kind{display:none}
  .warn{padding:14px 16px; font-size:14px}
  footer{margin-top:40px; font-size:13.5px}
  /* 刘海 / 小白条 —— env() 不被支持时整条声明作废，自动退回上面的值 */
  .wrap{
    padding-left:calc(16px + env(safe-area-inset-left));
    padding-right:calc(16px + env(safe-area-inset-right));
    padding-bottom:calc(56px + env(safe-area-inset-bottom));
  }
}
/* 超窄屏（<=360px） */
@media (max-width:360px){
  .wrap{padding:24px 12px 48px}
  h1{font-size:24px}
  .card{padding:18px 15px}
  ul.abs li{font-size:15px; padding-left:17px}
  .btn{padding:11px 14px; font-size:14px}
}
@media print{
  body::before{display:none}
  .wrap{max-width:none; padding:0}
  .card,ul.list li.row a{box-shadow:none}
  .btn{display:none}
}
__VS_CSS__
__TS_CSS__
.vsnote{margin:12px 0 0; font-size:13px; color:var(--faint); line-height:1.8; max-width:70ch}
.vsnote b{color:var(--ink-2); font-weight:600}
</style>
</head>
<body>
<div class="wrap">

<header class="top">
  <div class="kicker">
    <span>AI 免费内容与权益速递</span>
    <span><a href="quick.html">&#8592; 回首页（极速视图）</a></span>
    <span class="kick-last">更新至 <em>第 __LATEST__ 期</em>__TS_BTN__</span>
  </div>
  <!-- 「能&#8288;力」之间插的是 WORD JOINER（U+2060）：手机上标题正好在这里折行，
       会把「能力」拆成上下两截。零宽不换行符只是禁掉这一个断点，换行点自然移到别处。 -->
  <h1>每天，哪些 AI 能&#8288;力可以免费用</h1>
  <p class="lede">
    把散落在官方公告、模型卡、平台招募页和社区帖里的<strong>免费额度、免费内容与分发入口</strong>
    逐条核实，写清口径、标好截止日期。<strong>只做增量与纠错</strong>，不重复往期已固化的内容。
    <br><strong>本页是往期总目录</strong>；站点首页已改为 <a href="quick.html">极速视图</a>。
  </p>
  <div class="stats">
    <span><b>__CNT__</b>期</span>
    <span><b>__WORDS__</b>字</span>
    <span><b>__TABLES__</b>张表</span>
    <span><b>__SRC__</b>条信源</span>
  </div>
</header>

<section>
  <div class="slabel">站点首页 · 极速视图</div>
  <article class="card big">
    <div class="tagline"><span class="dot"></span>首页 · 2026-11-02 起</div>
    <div class="metaline"><b>极速视图</b><span class="sep">·</span>__QUICK_N__ 条<span class="sep">·</span>一条一行</div>
    <h2><a href="quick.html">现在有什么免费、能拿多少、到什么时候、要什么门槛</a></h2>
    <p class="qlede">
      只答这四个问题，<strong>不写沿革、不写期号</strong> —— 想知道「今天能白拿什么」，从这里进。
    </p>
    <div class="acts">
      <a class="btn primary" href="quick.html">打开极速视图 →</a>
      <a class="btn" href="__LATEST_HTML__">看完整日报（第 __LATEST__ 期）→</a>
    </div>
  </article>
</section>

<section>
  <div class="slabel">最新一期 · 完整日报</div>
  __BIG__
</section>

<section>
  <div class="slabel">三个视图 · 同一批数据</div>
  __VIEWSWITCH__
  <p class="vsnote">
    <b>极速视图</b>只答四个问题 —— 给什么 / 能拿多少 / 到什么时候 / 什么门槛，不写沿革、不写期号；
    <b>常驻总账</b>收没有确切截止日的长期权益，逐期复核但不逐期重印原文。
    三个页面顶部的这排切换器位置一致，随时可以换。
  </p>
</section>

<section>
  <div class="slabel">全部 __CNT__ 期 · 新的在前</div>
  <ul class="list">
__ROWS__
  </ul>
</section>

<div class="warn">
  <strong>说明</strong>：这是一份人工核实过的情报整理，<strong>不构成投资、法律或商业决策建议</strong>。
  厂商条款与额度随时会变，请以官方页面为最终依据。<br>
  其中「免费」区分三种不同口径：<strong>零价格</strong> / <strong>限时试用</strong> / <strong>不限量但留存数据</strong>，
  报告里会在需要处写明条款分叉点。
</div>

<footer>
  <div class="fr"><span>AI 免费内容与权益速递</span><span>__RANGE__</span></div>
  <p>本页由 <code>.workbuddy/build_index_web.py</code> 自动生成，请勿手工编辑。</p>
  <p>仓库：<a href="https://github.com/Lavie-purple/ai-free-content-digest">Lavie-purple/ai-free-content-digest</a></p>
</footer>

</div>
__TS_JS__
</body>
</html>
"""

    # 免费速查（047 期结构改造后新增）：条数直接数 CSV，不手写
    quick_n = "—"
    qp = os.path.join(WS, ".workbuddy", "data", "quick_items.csv")
    if os.path.exists(qp):
        quick_n = str(max(sum(1 for _ in io.open(qp, encoding="utf-8-sig")) - 1, 0))

    # 常驻权益总账（047 期起）：条数直接数总账文件的表格行，不手写
    ledger_n = "—"
    lp = os.path.join(WS, "常驻权益总账.md")
    if os.path.exists(lp):
        _lt = io.open(lp, encoding="utf-8").read()
        _n = sum(1 for _l in _lt.split("\n")
                 if _l.strip().startswith("|") and not re.match(r"^\|\s*-", _l.strip()))
        ledger_n = str(max(_n - 1, 0))

    doc = (DOC
           .replace("__VS_CSS__", viewswitch.CSS)
           .replace("__TS_HEAD__", themeswitch.HEAD_JS)
           .replace("__TS_CSS__", themeswitch.CSS)
           .replace("__TS_BTN__", themeswitch.button())
           .replace("__TS_JS__", themeswitch.JS)
           .replace("__TS_DARK__", themeswitch.dark_block(
               "--bg:#131210; --surface:#1c1a16; --surface-2:#232019;"
               " --ink:#ece7dc; --ink-2:#cec8ba; --muted:#9d9486; --faint:#8e8577;"
               " --rule:rgba(236,231,220,.15); --rule-2:rgba(236,231,220,.3);"
               " --rule-strong:rgba(236,231,220,.55);"
               " --accent:#ff6d55; --accent-ink:#ff8b76; --accent-soft:rgba(255,109,85,.14);"
               " --shadow:0 1px 2px rgba(0,0,0,.5),0 10px 30px rgba(0,0,0,.42)"))
           .replace("__VIEWSWITCH__", viewswitch.render(
               None, n_quick=quick_n, n_ledger=ledger_n, ws=WS))
           .replace("__QUICK_N__", quick_n)
           .replace("__LEDGER_N__", ledger_n)
           .replace("__ACCENT__", ACCENT)
           .replace("__CNT__", str(len(issues)))
           .replace("__LATEST__", latest["no"])
           .replace("__WORDS__", format(total_words, ","))
           .replace("__TABLES__", str(sum(i["tables"] for i in issues)))
           .replace("__SRC__", str(src_total) if src_total else "—")
           .replace("__RANGE__", issue_range)
           .replace("__LATEST_HTML__", esc(url_of(latest["html"] or latest["md"])))
           .replace("__BIG__", big_card(latest))
           .replace("__ROWS__", "\n".join(row(i) for i in rest))
           .replace("__TODAY__", today))

    bad = themeswitch.check(doc)
    if bad:
        raise SystemExit("皮肤切换异常：%s" % bad)
    io.open(OUT, "w", encoding="utf-8", newline="\n").write(doc)
    print("往期总目录 -> archive.html  %d bytes" % os.path.getsize(OUT))
    print("  共 %d 期（%s）· 合计 %d 字 · %d 张表 · 信源 %d 条"
          % (len(issues), issue_range, total_words,
             sum(i["tables"] for i in issues), src_total))
    print("  最新一期：第 %s 期 %s  %s" % (latest["no"], latest["date"], latest["theme"]))
    print("  旧期列表：%d 条" % len(rest))
    print("  网页版可用：%d / %d" % (sum(1 for i in issues if i["html"]), len(issues)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
