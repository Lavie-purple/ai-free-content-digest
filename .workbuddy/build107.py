# -*- coding: utf-8 -*-
"""107 期 md 组装：克隆 106 第四章表体并定点改写，正文取 b107_text_a / b107_text_b。

用法：
  python build107.py                 # 第 1 遍：写 md（CSV 统计留占位符 @@...@@）
  python extract_deadlines.py <md>   # 重建 deadlines.csv
  python build107.py --final         # 第 2 遍：读 CSV 填统计占位符，写最终 md
"""
import csv
import datetime
import io
import re
import sys

sys.path.insert(0, "C:/Users/lavie/WorkBuddy/automation-2026-09-14-00-49-15/.workbuddy")
import b107_text_a as TA
import b107_text_b as TB

WS = "C:/Users/lavie/WorkBuddy/automation-2026-09-14-00-49-15/"
OLD = WS + "AI免费内容与权益速递-第106期-2026-12-21.md"
NEW = WS + "AI免费内容与权益速递-第107期-2026-12-22.md"
CSV_PATH = WS + ".workbuddy/data/deadlines.csv"

KEEP = re.compile(r"[^0-9A-Za-z\u4e00-\u9fff]+")


def norm(s):
    return KEEP.sub("", s)


def norm_digits(s):
    return re.sub(r"\d+", "#", s)


def table_rows(text):
    return [l for l in text.split("\n")
            if l.startswith("|") and not l.startswith("| 活动 |") and not l.startswith("| --- |")]


def section(md, start, end):
    i = md.index(start)
    j = md.index(end, i)
    return md[i:j]


def replace_row(text, needle, new):
    lines = text.split("\n")
    hits = [i for i, l in enumerate(lines)
            if l.startswith("|") and needle in l.split("|")[1]]
    assert len(hits) == 1, (needle, len(hits))
    lines[hits[0]] = new
    return "\n".join(lines)


def build_ch4(md):
    import b107_rows as RR
    ch4 = section(md, "## 四、限时活动与截止时间表", "### ④ 本期第四章脚注")
    ch4 = ch4.replace("正文之后 · 12/21 18:10 复核", "正文之后 · 12/22 16:05 复核")
    ch4 = ch4.replace("[附录 106](details.html)", "[附录 107](details.html)")

    # 4.1 表头：73 → 74 条（补入 1 行）
    old_h41 = "### 4.1 限时动作（有确切截止日 · 73 条）"
    new_h41 = "### 4.1 限时动作（有确切截止日 · 74 条）"
    assert old_h41 in ch4
    ch4 = ch4.replace(old_h41, new_h41)

    # 4.2 表头 / 表尾先换成占位符（统计数字第 2 遍填）
    old_h = "### 4.2 常驻权益本期变更（无截止日 · 本期变化 `28` 条；`75` 行中 `47` 行沿用 `105` 作对照）"
    new_h = "### 4.2 常驻权益本期变更（无截止日 · 本期变化 `@@S42_CHG@@` 条；`77` 行中 `@@S42_REST@@` 行沿用 `106` 作对照）"
    assert old_h in ch4
    ch4 = ch4.replace(old_h, new_h)

    old_foot = ("> **其余 `142` 条常驻权益本期无变化，未逐条重印** —— 全量见《[常驻权益总账](常驻权益总账.md)》（`217` 条）。"
                "**`4.2` 收录 `75` 条在跟踪的常驻权益，其中本期实质改写 `28` 条、补入 `0` 条，其余 `47` 条沿用 `105` 读数（`26` 条只推进了数字与期数、`21` 条一字未动）**；"
                "这 `75` 条与总账是同源副本，**不重复计数**。⚠️ 这 `142` 条沿用上期读数、**本期未逐个重取** —— 不写成「已复核」。")
    new_foot = ("> **其余 `142` 条常驻权益本期无变化，未逐条重印** —— 全量见《[常驻权益总账](常驻权益总账.md)》（`219` 条）。"
                "**`4.2` 收录 `77` 条在跟踪的常驻权益，其中本期实质改写 `@@S42_SUB@@` 条、补入 `2` 条，其余 `@@S42_REST@@` 条沿用 `106` 读数（`@@S42_NUM@@` 条只推进了数字与期数、`@@S42_SAME@@` 条一字未动）**；"
                "这 `77` 条与总账是同源副本，**不重复计数**。⚠️ 这 `142` 条沿用上期读数、**本期未逐个重取** —— 不写成「已复核」。")
    assert old_foot in ch4
    ch4 = ch4.replace(old_foot, new_foot)

    # 4.1 导语（窗口 12/21 18:10 → 12/22 16:05 = 21 小时 55 分）
    old_note = re.search(r"> ⚠️ \*\*本期是 `[^`]+` 小时 `[^`]+` 分\*\*[^\n]*\n", ch4)
    assert old_note
    new_note = ("> ⚠️ **本期是 `21` 小时 `55` 分**（窗口）：下表 **`74` 行按基准日 `12/22` 推进**，**带小时的短语保留上期小时位**（本轮不做小时级重算，见第九章已知限制）；"
                "**结构改写 `@@S41_SUB@@` 行**（`Qoder` 页字节与天数、`fal` 领取日已过第 `15` 天 / `531,871`、`Devin` 页字节与 pricing 期数、`Hy4 flash` 工作台三仓、`ERNIE Preview` 三仓、"
                "`H3-Image` 旧版页字节、`Runway` `Kling 4.0` / 企业版页字节、`Antigravity` 免费档 / 科研档读数、`电信星辰` 已过天数、`Skydive` 第 `3` 天）；"
                "**另有 `@@S41_NUM@@` 行只推进天数 / 期数**，其余 `@@S41_SAME@@` 行的行名与事件不变；**`4.1` 行数 `73 → 74`（补入 `1` 行：`Anthropic` 假期用量翻倍，表末）**。\n")
    ch4 = ch4[:old_note.start()] + new_note + ch4[old_note.end():]

    # ---------- 先做全局天数推进（带小时先占位） ----------
    store = {}

    def hold_over(m):
        k = "@@OVER%d@@" % len(store)
        store[k] = "已过 `%d` 天%s" % (int(m.group(1)) + 1, m.group(2))
        return k

    ch4 = re.sub(r"已过 `(\d+)` 天((?: `\d+` 小时(?: `\d+` 分)?)?)", hold_over, ch4)

    def hold_left(m):
        k = "@@LEFT%d@@" % len(store)
        n = max(int(m.group(1)) - 1, 0)
        store[k] = "距今 `%d` 天%s" % (n, m.group(2))
        return k

    ch4 = re.sub(r"距今 `(\d+)` 天((?: `\d+` 小时(?: `\d+` 分)?)?)", hold_left, ch4)

    def bump(m):
        return "已过 `%d` 天" % (int(m.group(1)) + 1)

    ch4 = re.sub(r"已过 `(\d+)` 天", bump, ch4)

    def drop(m):
        return "距今 `%d` 天" % max(int(m.group(1)) - 1, 0)

    ch4 = re.sub(r"距今 `(\d+)` 天", drop, ch4)
    for k, v in store.items():
        ch4 = ch4.replace(k, v)

    # ---------- 整行改写：4.1 ----------
    for needle, row in RR.R41:
        ch4 = replace_row(ch4, needle, row)

    # 4.1 内联小改
    for a, b in [
        ("Q04 连续第 `76` 期未决 · 高危窗口第 `67` 天", "Q04 连续第 `77` 期未决 · 高危窗口第 `68` 天"),
        ("六项关键词各 `0` 命中（第 `34` 期）", "六项关键词各 `0` 命中（第 `35` 期）"),
    ]:
        if a not in ch4:
            raise SystemExit("4.1 替换未命中: " + a[:80])
        ch4 = ch4.replace(a, b)

    # ---------- 整行改写：4.2 ----------
    for needle, row in RR.R42:
        ch4 = replace_row(ch4, needle, row)

    # ---------- 补入行：放在全局天数推进之后（避免「距今 13 天」被再减） ----------
    assert len(RR.NEW41) == 1 and len(RR.NEW42) == 2
    anchor41 = "\n\n### 4.2 常驻权益本期变更"
    assert ch4.count(anchor41) == 1
    ch4 = ch4.replace(anchor41, "\n" + "\n".join(r for _, r in RR.NEW41) + anchor41)

    anchor42 = "\n\n> **其余 `142` 条常驻权益"
    assert ch4.count(anchor42) == 1
    ch4 = ch4.replace(anchor42, "\n" + "\n".join(r for _, r in RR.NEW42) + anchor42)

    return ch4


def compute_diff(old_ch4, new_ch4):
    o41 = table_rows(section(old_ch4, "### 4.1 限时动作", "### 4.2 常驻权益本期变更"))
    n41 = table_rows(section(new_ch4, "### 4.1 限时动作", "### 4.2 常驻权益本期变更"))
    assert len(o41) == 73 and len(n41) == 74, (len(o41), len(n41))
    s41 = n41[:73]
    add41 = n41[73:]
    assert len(add41) == 1 and "假期用量翻倍" in add41[0], add41
    sub = num = same = 0
    changed_names = []
    mism = []
    for a, b in zip(o41, s41):
        if a == b:
            same += 1
        elif norm_digits(a) == norm_digits(b):
            num += 1
        else:
            sub += 1
            changed_names.append(a.split("|")[1][:26])
        if norm_digits(a.split("|")[1])[:14] != norm_digits(b.split("|")[1])[:14]:
            mism.append((a.split("|")[1][:34], b.split("|")[1][:34]))
    o42 = table_rows(old_ch4[old_ch4.index("### 4.2 常驻权益本期变更"):])
    n42 = table_rows(new_ch4[new_ch4.index("### 4.2 常驻权益本期变更"):])
    assert len(o42) == 75 and len(n42) == 77, (len(o42), len(n42))
    s42 = n42[:75]
    add42 = n42[75:]
    assert len(add42) == 2 and "Claude Opus 5.6" in add42[0] and "Kimi K3.2 Flash" in add42[1], add42
    sub2 = num2 = same2 = 0
    names2 = []
    for a, b in zip(o42, s42):
        if a == b:
            same2 += 1
        elif norm_digits(a) == norm_digits(b):
            num2 += 1
        else:
            sub2 += 1
            names2.append(a.split("|")[1][:26])
        if norm_digits(a.split("|")[1])[:14] != norm_digits(b.split("|")[1])[:14]:
            mism.append((a.split("|")[1][:34], b.split("|")[1][:34]))
    return dict(S41_SUB=sub, S41_NUM=num, S41_SAME=same, names41=changed_names,
                S42_SUB=sub2, S42_NUM=num2, S42_SAME=same2, names42=names2,
                S41_ADD=len(add41), S42_ADD=len(add42), mismatch=mism)


def csv_tokens():
    rows = list(csv.DictReader(io.open(CSV_PATH, encoding="utf-8-sig")))
    from collections import Counter
    total = len(rows)
    states = Counter(r["状态"] for r in rows)
    colors = Counter()
    base = datetime.date(2026, 12, 22)
    buckets = Counter()
    for r in rows:
        t = r["状态原文"].strip()
        m = re.match(r"^(🟢|🟡|⚠️|⚠|🟠|⚪|🔴)", t)
        key = m.group(1) if m else ""
        if key == "⚠️":
            key = "⚠"
        colors[key] += 1
        due = r["截止日期"]
        if not due:
            buckets["D"] += 1
            continue
        d = datetime.date.fromisoformat(due)
        if r["状态"] == "over" and t.startswith("⚪"):
            buckets["C"] += 1
        elif d < base:
            buckets["A"] += 1
        elif d <= base + datetime.timedelta(days=14):
            buckets["B"] += 1
        else:
            buckets["E"] += 1
    tok = dict(
        TOTAL=str(total),
        A=str(buckets["A"]), B=str(buckets["B"]), C=str(buckets["C"]),
        D=str(buckets["D"]), E=str(buckets["E"]),
        GREEN=str(colors["🟢"]), YELLOW=str(colors["🟡"]), WARN=str(colors["⚠"]),
        ORANGE=str(colors["🟠"]), WHITE=str(colors["⚪"]), RED=str(colors["🔴"]),
        EMPTY=str(colors[""]),
        LIVE=str(states["live"]), PENDING=str(states["pending"]), UNCLEAR=str(states["unclear"]),
        SWITCH=str(states["switch"]), OVER=str(states["over"]), CRIT=str(states["crit"]),
        GDIFF=str(colors["🟢"] - states["live"]),
        LEDGERONLY=str(total - 74 - 77),
    )

    def signed(n):
        return ("+%d" % n) if n > 0 else ("%d" % n if n < 0 else "0")

    tok["D_A"] = signed(int(tok["A"]) - 44)
    tok["D_B"] = signed(int(tok["B"]) - 9)
    tok["D_C"] = signed(int(tok["C"]) - 9)
    tok["D_D"] = signed(int(tok["D"]) - 228)
    tok["D_E"] = signed(int(tok["E"]) - 0)
    tok["GDIFF_P1"] = signed(int(tok["GREEN"]) - 215)
    tok["LDIF_P1"] = signed(int(tok["LIVE"]) - 214)
    return tok


def main():
    final = "--final" in sys.argv
    md = io.open(OLD, encoding="utf-8").read().replace("\r\n", "\n")
    old_ch4 = section(md, "## 四、限时活动与截止时间表", "### ④ 本期第四章脚注")
    ch4 = build_ch4(md)
    dc = compute_diff(old_ch4, ch4)
    print("diff 4.1:", dc["S41_SUB"], dc["S41_NUM"], dc["S41_SAME"], dc["S41_ADD"])
    print("  names41:", dc["names41"])
    print("diff 4.2:", dc["S42_SUB"], dc["S42_NUM"], dc["S42_SAME"], dc["S42_ADD"])
    print("  names42:", dc["names42"])
    print("name mismatch pairs:", len(dc["mismatch"]), dc["mismatch"][:6])

    ch4 = ch4.replace("@@S41_SUB@@", str(dc["S41_SUB"]))
    ch4 = ch4.replace("@@S41_NUM@@", str(dc["S41_NUM"]))
    ch4 = ch4.replace("@@S41_SAME@@", str(dc["S41_SAME"]))
    ch4 = ch4.replace("@@S42_SUB@@", str(dc["S42_SUB"]))
    ch4 = ch4.replace("@@S42_NUM@@", str(dc["S42_NUM"]))
    ch4 = ch4.replace("@@S42_SAME@@", str(dc["S42_SAME"]))
    ch4 = ch4.replace("@@S42_CHG@@", str(dc["S42_SUB"]))
    ch4 = ch4.replace("@@S42_REST@@", str(77 - dc["S42_SUB"] - 2))
    assert "@@" not in ch4, [x for x in re.findall(r"@@[A-Z0-9_]+@@", ch4)]

    foot = TB.FOOT
    tok = csv_tokens() if final else None
    if final:
        tok.update({k: str(dc[k]) for k in ("S41_SUB", "S41_NUM", "S41_SAME", "S42_SUB", "S42_NUM", "S42_SAME")})
        tok["S42_CHG"] = str(dc["S42_SUB"])
        tok["S42_REST"] = str(77 - dc["S42_SUB"] - 2)
        for k, v in tok.items():
            foot = foot.replace("@@%s@@" % k, v)
        left = re.findall(r"@@[A-Z0-9_]+@@", foot)
        assert not left, left
        print("CSV tokens:", tok)

    out = (TA.HEADER + TA.SUMMARY + TA.CH1 + TA.CH2 + TA.CH3
           + TB.CH5 + TB.CH6 + TB.CH7 + TB.CH8 + TB.CH9 + ch4 + foot)
    io.open(NEW, "w", encoding="utf-8", newline="\n").write(out)
    print("written", len(out.encode("utf-8")), "bytes", "final" if final else "pass1")


if __name__ == "__main__":
    main()
