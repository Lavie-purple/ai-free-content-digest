# -*- coding: utf-8 -*-
import io, re, sys, os, hashlib, difflib, json
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
D5, D6 = "tmp_107_s", "tmp_108_s"

def rd(d, n):
    p = os.path.join(d, n)
    if not os.path.exists(p): return ""
    return io.open(p, encoding="utf-8", errors="ignore").read()

def size(d, n):
    p = os.path.join(d, n)
    return os.path.getsize(p) if os.path.exists(p) else None

def visible(h):
    h = re.sub(r"<script[\s\S]*?</script>", " ", h)
    h = re.sub(r"<style[\s\S]*?</style>", " ", h)
    h = re.sub(r"<[^>]+>", "\n", h)
    for a, b in [("&amp;", "&"), ("&#x27;", "'"), ("&#x2019;", "'"), ("&quot;", '"'), ("&nbsp;", " "), ("&lt;", "<"), ("&gt;", ">")]:
        h = h.replace(a, b)
    lines = [x.strip() for x in h.split("\n") if x.strip()]
    return lines

def diff(n, ctx=2, maxn=80):
    a, b = visible(rd(D5, n)), visible(rd(D6, n))
    print("\n########", n, size(D5, n), "->", size(D6, n))
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    cnt = 0
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal": continue
        print(" ", tag, "OLD:", " | ".join(a[i1:i2])[:600])
        print("      ", "NEW:", " | ".join(b[j1:j2])[:600])
        cnt += 1
        if cnt >= maxn: break

def counts(n, kws):
    h = rd(D6, n)
    print("\n####", n, "size", size(D6, n), "md5", hashlib.md5(h.encode("utf-8", "ignore")).hexdigest()[:10], "(106 md5", hashlib.md5(rd(D5, n).encode("utf-8", "ignore")).hexdigest()[:10] + ")")
    for kw in kws:
        print("    %-45s %d" % (kw, h.count(kw)))

if __name__ == "__main__":
    which = sys.argv[1:] or ["fal_happywan.html", "opencode_zen.html", "devin_models.html", "minimax_news.html", "minimax_m4blog.html", "aihot_home.html"]
    for n in which:
        diff(n)
