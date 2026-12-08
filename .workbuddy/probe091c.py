# -*- coding: utf-8 -*-
import json, io, os, glob
D="tmp_091_s/"
def J(n):
    p=D+n
    if not os.path.exists(p): return None
    s=io.open(p,encoding="utf-8").read().strip()
    if not s: return None
    try: return json.loads(s)
    except Exception as e: return None
names=["qwen4_35b","qwen4_35bfp8","minicpm5","minicpm5_gguf","ternary","unlimited_svg","inkling_mini","inkling_small","hy4","hy4_base","hy4_flash","hy4_fp8","hy4_fbase","ernie_base","ernie_basebf16","ernie_prev","ernie_fp8","ernie_bf16","longcat25","longcat20","ergo","ergodspark","phai_m1","phai_a1","ming","lumine2","kimi31","xing41"]
for n in names:
    d=J("hf_%s.json"%n)
    if not d: print(n,"NONE"); continue
    print("%-14s %-46s dl=%-10s likes=%-7s files=%s mod=%s gated=%s lic=%s"%(n,d.get("id","")[:46],d.get("downloads"),d.get("likes"),d.get("siblings") and len(d["siblings"]),str(d.get("lastModified"))[:19],d.get("gated"),(d.get("cardData") or {}).get("license")))
