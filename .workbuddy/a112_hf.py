# -*- coding: utf-8 -*-
import json, os, io, sys
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

def norm(j):
    lic = [t for t in (j.get("tags") or []) if t.startswith("license:")]
    return dict(id=j.get("id"), downloads=j.get("downloads"), likes=j.get("likes"),
                lastModified=j.get("lastModified"), createdAt=j.get("createdAt"),
                license=(j.get("cardData") or {}).get("license") or (lic[0].split(":",1)[1] if lic else None),
                gated=j.get("gated"), files=len(j.get("siblings") or []),
                st_total=(j.get("safetensors") or {}).get("total"),
                pipeline=j.get("pipeline_tag"))

def load(tag, name):
    p = "tmp_%s_s/%s" % (tag, name)
    if not os.path.exists(p): return None
    try:
        j = json.load(open(p, encoding="utf-8"))
    except Exception as e:
        print("BAD", name, e); return None
    if not isinstance(j, dict) or "id" not in j or "downloads" not in j:
        return None
    return norm(j)

UNITS27 = ["ergo","ergo_bf16","ergo_mxfp8","ernie_base","ernie_basebf16","ernie_bf16","ernie_fp8","ernie_prev",
           "hy4","hy4_base","hy4_fbase","hy4_flash","hy4_fp8","inkling_mini","kimi31","longcat20","longcat25",
           "lumine2","ming","minicpm5","minicpm5_gguf","phai_m1","qwen4_35b","qwen4_35bfp8","ternary",
           "unlimited_svg","xing41"]
if "--mk" in sys.argv:
    d = {}
    for k in UNITS27:
        j = load("112", "hf_%s.json" % k)
        if j: d[k]=j
    json.dump(d, open("tmp_112_s/hf_units.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
    print("mk", len(d))

A = json.load(open("tmp_111_s/hf_units.json", encoding="utf-8"))
B = json.load(open("tmp_112_s/hf_units.json", encoding="utf-8"))
print("missing:", [k for k in UNITS27 if k not in B])
tA=sum(A[k]["downloads"] for k in UNITS27 if k in A); tB=sum(B[k]["downloads"] for k in UNITS27 if k in B)
lA=sum(A[k]["likes"] for k in UNITS27 if k in A); lB=sum(B[k]["likes"] for k in UNITS27 if k in B)
print("27 units dl %d -> %d (%+d) | likes %d -> %d (%+d)" % (tA, tB, tB-tA, lA, lB, lB-lA))
rows=[]
for k in UNITS27:
    if k not in B: continue
    a=A[k]; b=B[k]
    rows.append((b["downloads"]-a["downloads"], b["likes"]-a["likes"], k, a["downloads"], b["downloads"], a["likes"], b["likes"]))
up=[r for r in rows if r[0]>0]; dn=[r for r in rows if r[0]<0]; fl=[r for r in rows if r[0]==0]
print("dl up/down/flat", len(up), len(dn), len(fl))
print("likes up/flat/down", sum(1 for r in rows if r[1]>0), sum(1 for r in rows if r[1]==0), sum(1 for r in rows if r[1]<0))
print("\nALL 27 sorted:")
for r in sorted(rows, key=lambda x:-x[0]):
    k=r[2]; print("  %-16s %-46s dl %9d -> %9d (%+7d)  likes %5d -> %5d (%+5d)  %s" % (k, B[k]['id'], r[3], r[4], r[0], r[5], r[6], r[1], str(B[k]['lastModified'])[:16]))
print("\nOTHERS:")
others=["deepseek1214","muse_glimmer","intellect4","intellect4_bf16","nexic","nexic_flash","cascade3",
 "mistralai_NemoChonk-Nano-95B-A7B-Preview","mistralai_NemoChonk-Flash-422B-A24B-Preview",
 "google_embeddinggemma-biomed","litert-community_embeddinggemma-biomed-740m-litert-lm","ggml-org_embeddinggemma-biomed-GGUF",
 "hydra1flash","nvfp4_qwen4","ergo_nvfp4","xingvl2","livoice","inkling2mini","touchanything","touchwam_wiki","muse_ember"]
for name in others:
    a=load("111","hf_%s.json"%name); b=load("112","hf_%s.json"%name)
    if b:
        dl = "" if not a else " (%+d)" % (b["downloads"]-a["downloads"])
        lk = "" if not a else " (%+d)" % (b["likes"]-a["likes"])
        print("  [%-22s] %-58s dl %9s%s likes %6s%s lm %s cr %s files %s st %s lic %s gated %s" % (name, b["id"], b["downloads"], dl, b["likes"], lk, str(b["lastModified"])[:16], str(b["createdAt"])[:16], b["files"], b["st_total"], b["license"], b["gated"]))
    else:
        print("  [%s] MISSING" % name)
# GGUF 110 vs 111
GA={m['id']:m for m in json.load(open('tmp_111_s/hf_qwen4_gguf200.json',encoding='utf-8'))}
GB={m['id']:m for m in json.load(open('tmp_112_s/hf_qwen4_gguf200.json',encoding='utf-8'))}
print("\nGGUF 110 n",len(GA),"dl",sum(m['downloads'] for m in GA.values()),"likes",sum(m['likes'] for m in GA.values()))
print("GGUF 111 n",len(GB),"dl",sum(m['downloads'] for m in GB.values()),"likes",sum(m['likes'] for m in GB.values()))
ins=sorted(set(GB)-set(GA)); outs=sorted(set(GA)-set(GB)); com=sorted(set(GB)&set(GA))
print(" in/out/keep", len(ins), len(outs), len(com))
cd=sum(GB[k]['downloads']-GA[k]['downloads'] for k in com)
ind=sum(GB[k]['downloads'] for k in ins); outd=sum(GA[k]['downloads'] for k in outs)
print(" common_delta",cd,"in_dl",ind,"out_dl",outd, "check", cd+ind-outd, sum(m['downloads'] for m in GB.values())-sum(m['downloads'] for m in GA.values()))
print(" in top:", sorted([(GB[k]['downloads'],k) for k in ins], reverse=True)[:8])
print(" out top:", sorted([(GA[k]['downloads'],k) for k in outs], reverse=True)[:8])
print(" unsloth:", [(m['id'],m['downloads'],m['likes']) for m in GB.values() if m['id'].startswith('unsloth/')])
print(" top6:", sorted([(m['downloads'],m['id']) for m in GB.values()], reverse=True)[:6])
print("\nAUTHORS:")
for name in ["author_zai","glm54_search","author_minimax2","author_deepseek2","author_minimax","author_deepseek","author_qwen","author_tencent","author_nvidia","author_baidu","author_meta_models","author_primeintellect","author_nex_agi","author_mistralai","author_tmlab","author_google","author_perplexity","author_moonshot"]:
    p="tmp_112_s/hf_%s.json" % name
    if os.path.exists(p):
        try: L2=json.load(open(p,encoding="utf-8"))
        except Exception: continue
        if isinstance(L2,list):
            print(" LIST %s n=%d" % (name, len(L2)))
            for m in L2[:10]:
                print("   ", m['id'], m.get('downloads'), m.get('likes'), str(m.get('createdAt'))[:16], str(m.get('lastModified'))[:16])
print("\nNEW (created desc):")
for m in json.load(open("tmp_112_s/hf_new.json",encoding="utf-8"))[:30]:
    print("   ", m['id'], m.get('downloads'), m.get('likes'), str(m.get('createdAt'))[:16], m.get('pipeline_tag'))
print("\nTRENDING:")
for m in json.load(open("tmp_112_s/hf_trending.json",encoding="utf-8"))[:25]:
    print("   ", m['id'], m.get('downloads'), m.get('likes'), str(m.get('createdAt'))[:10])
