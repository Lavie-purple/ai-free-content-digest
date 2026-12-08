# -*- coding: utf-8 -*-
import json, io, os
D="tmp_091_s/"
def J(n):
    return json.load(io.open(D+n,encoding="utf-8"))
for n in ["hf_qwen4_gguf.json","hf_qwen4_gguf100.json","hf_qwen4_search.json","hf_minimax_m4.json","hf_minimax_m4b.json","hf_author_minimax.json","hf_author_qwen.json","hf_author_amazon.json","hf_author_baidu.json","hf_author_openbmb.json"]:
    d=J(n)
    print("==",n,len(d))
    for m in d[:12]:
        print("   ",m["id"], m.get("downloads"), m.get("likes"), str(m.get("createdAt"))[:10])
