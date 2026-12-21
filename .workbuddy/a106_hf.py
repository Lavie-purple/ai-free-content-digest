# -*- coding: utf-8 -*-
import json, os, io, sys, glob
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
def models(tag):
    d = {}
    for f in glob.glob(f"tmp_{tag}_s/hf_*.json"):
        try: j = json.load(open(f, encoding="utf-8"))
        except Exception: continue
        if isinstance(j, dict) and "id" in j and "downloads" in j:
            d[os.path.basename(f)[3:-5]] = j
    return d
A = models("105"); B = models("106")
# 106 keys from hf_units.json instead of hf_*.json
U = json.load(open("tmp_106_s/hf_units.json", encoding="utf-8"))
B2 = {}
for k,v in U.items():
    # map back to 105 key names
    km={'deepseek1214':'deepseek1214','ergo':'ergo','ergo_bf16':'ergo_bf16','ergo_mxfp8':'ergo_mxfp8','ergo_nvfp4':'ergo_nvfp4',
     'ernie_base':'ernie_base','ernie_basebf16':'ernie_basebf16','ernie_bf16':'ernie_bf16','ernie_fp8':'ernie_fp8','ernie_prev':'ernie_prev',
     'ggml_org_embeddinggemma_biomed_GGUF':'ggml-org_embeddinggemma-biomed-GGUF','google_embeddinggemma_biomed':'google_embeddinggemma-biomed',
     'hy4':'hy4','hy4_base':'hy4_base','hy4_fbase':'hy4_fbase','hy4_flash':'hy4_flash','hy4_fp8':'hy4_fp8','hydra1flash':'hydra1flash',
     'inkling2mini':'inkling2mini','inkling_mini':'inkling_mini','kimi31':'kimi31','litert_embeddinggemma_biomed':'litert-community_embeddinggemma-biomed-740m-litert-lm',
     'livoice':'livoice','longcat20':'longcat20','longcat25':'longcat25','lumine2':'lumine2','muse_glimmer15':'metamodels_glimmer15',
     'NemoChonk_Flash':'mistralai_NemoChonk-Flash-422B-A24B-Preview','NemoChonk_Nano':'mistralai_NemoChonk-Nano-95B-A7B-Preview',
     'ming':'ming','minicpm5':'minicpm5','minicpm5_gguf':'minicpm5_gguf','nexic':'nexic','nexic_flash':'nexic_flash','nvfp4_qwen4':'nvfp4_qwen4',
     'nvidia_cascade':'nvidia_cascade','phai_m1':'phai_m1','pi_intellect4':'pi_intellect4','pi_intellect4_bf16':'pi_intellect4_bf16',
     'qwen4_35b':'qwen4_35b','qwen4_35bfp8':'qwen4_35bfp8','ternary':'ternary','touchanything':'touchanything','touchwam_wiki':'touchwam_wiki',
     'unlimited_svg':'unlimited_svg','xing41':'xing41','xingvl2':'xingvl2'}
    B2[km.get(k,k)]=v
UNITS27 = ["ergo","ergo_bf16","ergo_mxfp8","ernie_base","ernie_basebf16","ernie_bf16","ernie_fp8","ernie_prev",
           "hy4","hy4_base","hy4_fbase","hy4_flash","hy4_fp8","inkling_mini","kimi31","longcat20","longcat25",
           "lumine2","ming","minicpm5","minicpm5_gguf","phai_m1","qwen4_35b","qwen4_35bfp8","ternary",
           "unlimited_svg","xing41"]
assert len(UNITS27)==27
Bmap = {k: B2.get(k) for k in UNITS27}
missing=[k for k in UNITS27 if not Bmap[k]]
print("missing:",missing)
for k in UNITS27:
    if k in missing: continue
tA=sum(A[k]["downloads"] for k in UNITS27 if k in A); tB=sum(B2[k]["downloads"] for k in UNITS27 if k in B2)
lA=sum(A[k]["likes"] for k in UNITS27 if k in A); lB=sum(B2[k]["likes"] for k in UNITS27 if k in B2)
print(f"27 units dl {tA} -> {tB} ({tB-tA:+}) | likes {lA} -> {lB} ({lB-lA:+})")
rows=[]
for k in UNITS27:
    a=A[k]; b=B2[k]
    rows.append((b["downloads"]-a["downloads"], b["likes"]-a["likes"], k, a["downloads"], b["downloads"], a["likes"], b["likes"]))
up=[r for r in rows if r[0]>0]; dn=[r for r in rows if r[0]<0]; fl=[r for r in rows if r[0]==0]
print("dl up/down/flat", len(up), len(dn), len(fl))
print("likes up/flat/down", sum(1 for r in rows if r[1]>0), sum(1 for r in rows if r[1]==0), sum(1 for r in rows if r[1]<0))
print("\nALL 27 sorted:")
for r in sorted(rows, key=lambda x:-x[0]):
    print(f"  {r[2]:16s} dl {r[3]:>9} -> {r[4]:>9} ({r[0]:+7})  likes {r[5]:>5} -> {r[6]:>5} ({r[1]:+5})")
print("\nOTHERS:")
for k in sorted(set(A)|set(B2)):
    if k in UNITS27: continue
    a=A.get(k); b=B2.get(k)
    if a and b:
        print(f"  {k:42s} {b['id']:52s} dl {a['downloads']:>9} -> {b['downloads']:>9} ({b['downloads']-a['downloads']:+7}) likes {a['likes']:>5} -> {b['likes']:>5} ({b['likes']-a['likes']:+5}) {str(b.get('lastModified'))[:10]} files {b.get('files')} st {b.get('st_total')}")
    elif b:
        print("  NEW", k, b.get("id"), b.get("downloads"), b.get("likes"), b.get("lastModified"), b.get("createdAt"))
    else: print("  GONE", k)
# GGUF list
G105 = {m['id']:m for m in json.load(open('tmp_105_s/hf_qwen4_gguf200.json',encoding='utf-8'))}
L = json.load(open('tmp_106_s/hf_lists.json',encoding='utf-8'))
G106 = {m['id']:m for m in L['qwen4_gguf200']}
print("\nGGUF 105 list n",len(G105),"dl",sum(m['downloads'] for m in G105.values()),"likes",sum(m['likes'] for m in G105.values()))
print("GGUF 106 list n",len(G106),"dl",sum(m['downloads'] for m in G106.values()),"likes",sum(m['likes'] for m in G106.values()))
ins=sorted(set(G106)-set(G105)); outs=sorted(set(G105)-set(G106)); com=sorted(set(G106)&set(G105))
print(" in/out/keep", len(ins), len(outs), len(com))
cd=sum(G106[k]['downloads']-G105[k]['downloads'] for k in com); ind=sum(G106[k]['downloads'] for k in ins); outd=sum(G105[k]['downloads'] for k in outs)
print(" common_delta",cd,"in_dl",ind,"out_dl",outd)
print(" in top:", sorted([(G106[k]['downloads'],k) for k in ins], reverse=True)[:10])
print(" out top:", sorted([(G105[k]['downloads'],k) for k in outs], reverse=True)[:10])
print(" unsloth106:", [(m['id'],m['downloads'],m['likes']) for m in L['qwen4_gguf200'] if m['id'].startswith('unsloth/')])
# Muse family
print("\nMETA author list:")
for m in L['meta_models']: print("  ", m['id'], m['downloads'], m['likes'], str(m.get('createdAt'))[:10])
print("PRIME list top:")
for m in L['primeintellect'][:8]: print("  ", m['id'], m['downloads'], m['likes'], str(m.get('createdAt'))[:10])
print("NEX list top:")
for m in L['nex_agi'][:6]: print("  ", m['id'], m['downloads'], m['likes'], str(m.get('createdAt'))[:10])
print("NEW models (created >= 12-20):")
for m in L['new_models'][:20]: print("  ", m['id'], m['downloads'], m['likes'], m.get('createdAt'))
