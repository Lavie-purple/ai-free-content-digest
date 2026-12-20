# -*- coding: utf-8 -*-
import json, datetime, io, sys, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

def load(tag, name="or_all.json"):
    return {m["id"]: m for m in json.load(open(f"tmp_{tag}_s/{name}", encoding="utf-8"))["data"]}

A = load("104"); B = load("105")
ins = sorted(set(B) - set(A)); outs = sorted(set(A) - set(B)); common = sorted(set(A) & set(B))
print("104", len(A), "105", len(B), "in", len(ins), "out", len(outs), "keep", len(common))
print("IN:", ins)
print("OUT:", outs)

def is_free(m):
    p = m.get("pricing") or {}
    try:
        return float(p.get("prompt", "1") or 1) == 0 and float(p.get("completion", "1") or 1) == 0
    except Exception:
        return False

for tag, D in (("104", A), ("105", B)):
    z = [k for k, m in D.items() if (m.get("pricing") or {}).get("prompt") in ("0", 0) and (m.get("pricing") or {}).get("completion") in ("0", 0)]
    free_sfx = [k for k in D if ":free" in k]
    prompt0 = [k for k, m in D.items() if str((m.get("pricing") or {}).get("prompt", "1")).strip() in ("0", "0.0")]
    batch = [k for k in D if ":batch" in k]
    tee = [k for k in D if ":tee" in k]
    print(tag, "zero price both:", len(z), "| :free:", len(free_sfx), "| prompt=0:", len(prompt0), "| :batch:", len(batch), "| :tee:", len(tee))
    print(tag, "zero list:", sorted(z))
    print(tag, "free_sfx list:", sorted(free_sfx))
    print(tag, "prompt0 list:", sorted(prompt0))

# price changes
def flat(m):
    out = {}
    def walk(prefix, v):
        if isinstance(v, dict):
            for k, vv in v.items():
                walk(prefix + "." + k if prefix else k, vv)
        else:
            out[prefix] = v
    walk("", m)
    return out

def num(x):
    try: return float(x)
    except: return None

changes = []
for k in common:
    a, b = A[k], B[k]
    pa, pb = a.get("pricing") or {}, b.get("pricing") or {}
    keys = set(pa) | set(pb)
    diff = {}
    for kk in keys:
        va, vb = pa.get(kk), pb.get(kk)
        if va != vb:
            diff[kk] = (va, vb)
    if diff:
        changes.append((k, diff))
print("\nPRICING CHANGED:", len(changes))
num_changes = 0; field_only = 0
for k, diff in changes:
    numeric = any(num(a) is not None and num(b) is not None for a, b in diff.values())
    if numeric: num_changes += 1
    else: field_only += 1
    print(" ", k)
    for kk, (va, vb) in sorted(diff.items()):
        na, nb = num(va), num(vb)
        pct = ""
        if na is not None and nb is not None and na != 0:
            pct = f" ({(nb-na)/na*100:+.1f}%)"
        print(f"     {kk}: {va!r} -> {vb!r}{pct}")
print("numeric rows:", num_changes, "field-only rows:", field_only)

# other field changes among common: created/context/top_provider/is_open_weight etc.
other = []
for k in common:
    a, b = A[k], B[k]
    for f in ("created", "context_length", "is_open_weight", "canonical_slug", "name", "hugging_face_id", "expiration_date"):
        if a.get(f) != b.get(f):
            other.append((k, f, a.get(f), b.get(f)))
    ta, tb = a.get("top_provider") or {}, b.get("top_provider") or {}
    for kk in set(ta) | set(tb):
        if ta.get(kk) != tb.get(kk):
            other.append((k, "top_provider." + kk, ta.get(kk), tb.get(kk)))
print("\nOTHER FIELD CHANGES:", len(other))
for x in other: print("  ", x)
