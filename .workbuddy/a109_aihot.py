# -*- coding: utf-8 -*-
import io, re, json, sys
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

def parse(tag):
    h = io.open("tmp_%s_s/aihot_free.html" % tag, encoding="utf-8", errors="ignore").read()
    out = {"bytes": len(io.open("tmp_%s_s/aihot_free.html" % tag, "rb").read())}
    m = re.search(r'"description":"([^"]+)"', h)
    out["desc"] = m.group(1) if m else ""
    m = re.search(r'"dateModified":"([^"]+)"', h)
    out["dateModified"] = m.group(1) if m else ""
    m = re.search(r'"numberOfItems":(\d+)', h)
    out["numberOfItems"] = int(m.group(1)) if m else None
    j = None
    for mm in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', h, re.S):
        try:
            d = json.loads(mm.group(1))
        except Exception:
            continue
        if d.get("@type") == "CollectionPage" and d.get("url", "").endswith("/free-tokens"):
            j = d
            break
    items = []
    if j:
        lst = j["mainEntity"]["itemListElement"]
        for it in lst:
            o = it.get("item", {})
            items.append((it.get("position"), o.get("name"), o.get("price"), o.get("seller", {}).get("name") if isinstance(o.get("seller"), dict) else None, o.get("url")))
    out["items"] = items
    # verify dates from HTML: look for li.ft-row blocks
    rows = re.findall(r'<li[^>]*class="[^"]*ft-row[^"]*"[^>]*>(.*?)</li>', h, re.S)
    out["rows"] = len(rows)
    vd = []
    for r in rows:
        t = re.sub(r"<[^>]+>", " ", r)
        t = re.sub(r"\s+", " ", t).strip()
        mm = re.search(r"(\d{1,2})月(\d{1,2})日", t)
        vd.append(mm.group(0) if mm else None)
    out["verify"] = vd
    out["n_rows"] = len(rows)
    return out

A = parse("108"); B = parse("109")
print("106:", A["bytes"], A["numberOfItems"], A["desc"][:80], A["dateModified"], "rows", A["n_rows"])
print("107:", B["bytes"], B["numberOfItems"], B["desc"][:80], B["dateModified"], "rows", B["n_rows"])
na = {x[1]: x for x in A["items"]}; nb = {x[1]: x for x in B["items"]}
print("in:", [k for k in nb if k not in na])
print("out:", [k for k in na if k not in nb])
from collections import Counter
print("106 verify:", Counter(A["verify"]))
print("107 verify:", Counter(B["verify"]))
# try to capture per-card title + verify day from html using a different parse
for tag in ("107", "108"):
    h = io.open("tmp_%s_s/aihot_free.html" % tag, encoding="utf-8", errors="ignore").read()
    i = h.find("ft-row")
    print(tag, "sample row:", re.sub(r"\s+", " ", h[i-100:i+900])[:900])
