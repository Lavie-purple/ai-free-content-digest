# -*- coding: utf-8 -*-
import json, io
D="tmp_091_s/"
def J(n):
    return json.load(io.open(D+n, encoding="utf-8"))
print("FREE_SUFFIX:", [m["id"] for m in J("or_free_suffix.json")["data"]])
print("ERnie check:", [m["id"] for m in J("or_all.json")["data"] if "ernie" in m["id"]])
