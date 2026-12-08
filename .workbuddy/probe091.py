# -*- coding: utf-8 -*-
import json, os, re, io
D = "tmp_091_s/"
def J(n):
    p = D+n
    try:
        return json.load(io.open(p, encoding="utf-8"))
    except Exception as e:
        print("ERR", n, e); return None

# OpenRouter
for n in ["or_all","or_free","or_batch","or_tee","or_free_suffix","or_tinsel","or_ling","or_minimax","or_qwen4","or_glm53"]:
    d = J(n+".json")
    if d is None: continue
    print(n, len(d.get("data",[])))

d = J("or_all.json")["data"]
for m in d:
    if any(k in m["id"] for k in ["glm-5.3","qwen4","minimax-m4","tinsel","ling-3"]):
        pr = m.get("pricing",{})
        print("  ", m["id"], pr.get("prompt"), pr.get("completion"), pr.get("input_cache_read"), "created", m.get("created"))
print("FREE:", [m["id"] for m in J("or_free.json")["data"]])
print("TEE:", [m["id"] for m in J("or_tee.json")["data"]])
