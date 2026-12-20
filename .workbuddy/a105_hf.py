# -*- coding: utf-8 -*-
import json, os, io, sys, glob
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

def models(tag):
    d = {}
    for f in glob.glob(f"tmp_{tag}_s/hf_*.json"):
        try:
            j = json.load(open(f, encoding="utf-8"))
        except Exception:
            continue
        if isinstance(j, dict) and "id" in j and "downloads" in j:
            d[os.path.basename(f)[3:-5]] = j
    return d

A = models("104"); B = models("105")
UNITS27 = ["ergo","ergo_bf16","ergo_mxfp8","ernie_base","ernie_basebf16","ernie_bf16","ernie_fp8","ernie_prev",
           "hy4","hy4_base","hy4_fbase","hy4_flash","hy4_fp8","inkling_mini","kimi31","longcat20","longcat25",
           "lumine2","ming","minicpm5","minicpm5_gguf","phai_m1","qwen4_35b","qwen4_35bfp8","ternary",
           "unlimited_svg","xing41"]
assert len(UNITS27) == 27
missing = [k for k in UNITS27 if k not in B]
print("missing in 105:", missing)

def tot(D, keys, field):
    return sum(D[k][field] for k in keys if k in D)

tA_dl, tB_dl = tot(A, UNITS27, "downloads"), tot(B, UNITS27, "downloads")
tA_lk, tB_lk = tot(A, UNITS27, "likes"), tot(B, UNITS27, "likes")
print(f"27 units dl: {tA_dl} -> {tB_dl} ({tB_dl-tA_dl:+}) | likes {tA_lk} -> {tB_lk} ({tB_lk-tA_lk:+})")
rows = []
for k in UNITS27:
    a, b = A[k], B[k]
    rows.append((b["downloads"]-a["downloads"], b["likes"]-a["likes"], k, a["downloads"], b["downloads"], a["likes"], b["likes"]))
up = [r for r in rows if r[0] > 0]; dn = [r for r in rows if r[0] < 0]; fl = [r for r in rows if r[0] == 0]
print("dl up/down/flat:", len(up), len(dn), len(fl))
print("likes up/flat/down:", sum(1 for r in rows if r[1]>0), sum(1 for r in rows if r[1]==0), sum(1 for r in rows if r[1]<0))
print("\nALL 27 sorted by dl delta:")
for r in sorted(rows, key=lambda x: -x[0]):
    print(f"  {r[2]:16s} dl {r[3]:>9} -> {r[4]:>9} ({r[0]:+7})  likes {r[5]:>5} -> {r[6]:>5} ({r[1]:+5})")

print("\nSINGLE / OTHERS:")
for k in sorted(set(A) | set(B)):
    if k in UNITS27: continue
    a = A.get(k); b = B.get(k)
    if a and b:
        print(f"  {k:46s} {b['id']:52s} dl {a['downloads']:>9} -> {b['downloads']:>9} ({b['downloads']-a['downloads']:+7}) likes {a['likes']:>5} -> {b['likes']:>5} ({b['likes']-a['likes']:+5}) created {str(b.get('createdAt'))[:10]}")
    elif b:
        print("  NEW", k, b["id"], b["downloads"], b["likes"])
    else:
        print("  GONE", k)

# GGUF 200 list
for tag in ("104", "105"):
    try:
        j = json.load(open(f"tmp_{tag}_s/hf_qwen4_gguf200.json", encoding="utf-8"))
    except Exception as e:
        print(tag, "gguf load err", e); continue
    data = j["data"] if isinstance(j, dict) else j
    ids = {m["id"]: m for m in data}
    print(f"\nGGUF {tag}: n={len(data)} total_dl={sum(m['downloads'] for m in data)} total_likes={sum(m['likes'] for m in data)}")
    for m in data:
        if m["id"].startswith("unsloth/"):
            print("   unsloth:", m["id"], m["downloads"], m["likes"])
    globals()["G" + tag] = ids
if "G104" in globals() and "G105" in globals():
    ins = sorted(set(G105)-set(G104)); outs = sorted(set(G104)-set(G105)); com = sorted(set(G104)&set(G105))
    print("gguf set in/out/keep:", len(ins), len(outs), len(com))
    print(" gguf in:", ins)
    print(" gguf out:", outs)
    common_delta = sum(G105[k]["downloads"]-G104[k]["downloads"] for k in com)
    in_dl = sum(G105[k]["downloads"] for k in ins)
    out_dl = sum(G104[k]["downloads"] for k in outs)
    print(" common delta:", common_delta, "in dl:", in_dl, "out dl:", out_dl, "check:", common_delta + in_dl - out_dl)
