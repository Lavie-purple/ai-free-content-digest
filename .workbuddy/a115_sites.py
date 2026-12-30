# -*- coding: utf-8 -*-
import os, io, re, sys, json, hashlib, glob
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
D5, D6 = "tmp_114_s", "tmp_115_s"
def rd(d, n):
    p = os.path.join(d, n)
    if not os.path.exists(p): return None
    return io.open(p, encoding="utf-8", errors="ignore").read()
def sz(d, n):
    p = os.path.join(d, n)
    return os.path.getsize(p) if os.path.exists(p) else None
print("=== SITE SIZE/MD5 DIFF (106 -> 107) ===")
names = sorted(set(os.listdir(D5)) | set(os.listdir(D6)))
for n in names:
    if not n.endswith(".html"): continue
    s5, s6 = sz(D5, n), sz(D6, n)
    if s5 is None or s6 is None: continue
    a, b = rd(D5,n), rd(D6,n)
    m5 = hashlib.md5(a.encode("utf-8","ignore")).hexdigest()
    m6 = hashlib.md5(b.encode("utf-8","ignore")).hexdigest()
    if s5 != s6 or m5 != m6:
        print(f"{n:28s} {s5:>9} -> {s6:>9} ({s6-s5:+8})  md5 {'SAME' if m5==m6 else 'DIFF'}")
