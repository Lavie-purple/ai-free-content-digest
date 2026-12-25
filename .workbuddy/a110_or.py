# -*- coding: utf-8 -*-
import json, datetime, io, sys, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
def load(tag, name="or_all.json"):
    return {m["id"]: m for m in json.load(open(f"tmp_{tag}_s/{name}", encoding="utf-8"))["data"]}
A = load("109"); B = load("110")
ins = sorted(set(B) - set(A)); outs = sorted(set(A) - set(B)); common = sorted(set(A) & set(B))
print("110", len(A), "110", len(B), "in", len(ins), "out", len(outs), "keep", len(common))
print("IN:", ins)
print("OUT:", outs)
for tag, D in (("110", A), ("110", B)):
    z = [k for k, m in D.items() if (m.get("pricing") or {}).get("prompt") in ("0", 0) and (m.get("pricing") or {}).get("completion") in ("0", 0)]
    free_sfx = [k for k in D if ":free" in k]
    prompt0 = [k for k, m in D.items() if str((m.get("pricing") or {}).get("prompt", "1")).strip() in ("0", "0.0")]
    batch = [k for k in D if ":batch" in k]
    tee = [k for k in D if ":tee" in k]
    print(tag, "zero:", len(z), "| :free:", len(free_sfx), "| prompt0:", len(prompt0), "| :batch:", len(batch), "| :tee:", len(tee))
    print(tag, "zero list:", sorted(z))
print("zero diff in/out:", sorted(set(k for k,m in B.items() if m.get("pricing",{}).get("prompt") in ("0",0) and m.get("pricing",{}).get("completion") in ("0",0)) - set(k for k,m in A.items() if m.get("pricing",{}).get("prompt") in ("0",0) and m.get("pricing",{}).get("completion") in ("0",0))), sorted(set(k for k,m in A.items() if m.get("pricing",{}).get("prompt") in ("0",0) and m.get("pricing",{}).get("completion") in ("0",0)) - set(k for k,m in B.items() if m.get("pricing",{}).get("prompt") in ("0",0) and m.get("pricing",{}).get("completion") in ("0",0))))
print("free diff in/out:", sorted(set(k for k in B if ":free" in k) - set(k for k in A if ":free" in k)), sorted(set(k for k in A if ":free" in k) - set(k for k in B if ":free" in k)))
def num(x):
    try: return float(x)
    except: return None
changes = []
for k in common:
    a, b = A[k], B[k]
    pa, pb = a.get("pricing") or {}, b.get("pricing") or {}
    diff = {}
    for kk in set(pa) | set(pb):
        if pa.get(kk) != pb.get(kk): diff[kk] = (pa.get(kk), pb.get(kk))
    if diff: changes.append((k, diff))
print("\nPRICING CHANGED:", len(changes))
num_changes = 0; field_only = 0
for k, diff in changes:
    numeric = any(num(a) is not None and num(b) is not None for a, b in diff.values())
    if numeric: num_changes += 1
    else: field_only += 1
    print(" ", k)
    for kk, (va, vb) in sorted(diff.items()):
        na, nb = num(va), num(vb)
        pct = f" ({(nb-na)/na*100:+.1f}%)" if na is not None and nb is not None and na != 0 else ""
        print(f"     {kk}: {va!r} -> {vb!r}{pct}")
print("numeric rows:", num_changes, "field-only rows:", field_only)
other = []
for k in common:
    a, b = A[k], B[k]
    for f in ("created", "context_length", "is_open_weight", "canonical_slug", "name", "hugging_face_id", "expiration_date", "is_moderated"):
        if a.get(f) != b.get(f): other.append((k, f, a.get(f), b.get(f)))
    ta, tb = a.get("top_provider") or {}, b.get("top_provider") or {}
    for kk in set(ta) | set(tb):
        if ta.get(kk) != tb.get(kk): other.append((k, "top_provider." + kk, ta.get(kk), tb.get(kk)))
print("\nOTHER FIELD CHANGES:", len(other))
for x in other: print("  ", x)
for k in ins:
    m = B[k]; p = m.get("pricing") or {}
    cr = m.get("created"); d = datetime.datetime.utcfromtimestamp(cr).strftime("%Y-%m-%d %H:%M UTC") if cr else None
    print("NEW", k, "| name:", m.get("name"), "| created:", d, "| $", p.get("prompt"), p.get("completion"), "| ctx", m.get("context_length"), "| ow", m.get("is_open_weight"))
