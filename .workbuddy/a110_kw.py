# -*- coding: utf-8 -*-
import io, re, sys, os, hashlib
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

def b(d, n):
    p = os.path.join(d, n)
    return os.path.getsize(p) if os.path.exists(p) else None

def t(d, n):
    p = os.path.join(d, n)
    return io.open(p, encoding="utf-8", errors="ignore").read() if os.path.exists(p) else ""

def report(name, kws):
    h5, h6 = t("tmp_110_s", name), t("tmp_110_s", name)
    print("\n=== %s  %s -> %s" % (name, b("tmp_110_s", name), b("tmp_110_s", name)))
    for k in kws:
        print("   %-38s %s -> %s" % (repr(k), h5.count(k), h6.count(k)))

report("runway_pricing.html", ["Kling", "Kling 4.0", "Kling 4.5", "Seedance 2.6", "November", "25% off", "through November 30", "Sign by 12/31", "up to 2 months", "December 31", "promoBanners"])
report("runware_pricing.html", ["endsAt", "launch week", "klingai", "pruna", "All (", "Showing 1 to 50"])
report("opencode_zen.html", ["-free", "limited time", "claude-opus-5-6", "claude-sonnet-5-6", "Free models"])
report("ag_pricing.html", ["Gemini Helium", "Gemini Hydrogen", "Models included", "$19.99", "Gemini 4 Hydrogen", "Will be removed", "New Gemini Helium", "freeAndPlus", "Baseline agent quota", "Gemini Neon", "Gemini Carbon", "Orchestrator", "Claude Sonnet", "Claude Opus"])
report("qoder_m4.html", ["已结束", "12 月 12 日", "MiniMax M4"])
report("qoder_cn_m4.html", ["已结束", "12 月 12 日", "MiniMax M4"])
report("openai_pricing.html", ["Skydive", "Free", "free"])
report("openai_skydive.html", ["Free", "Skydive", "December 14", "Windows"])
report("openai_skydive_help.html", ["January 2, 2027", "one hour each week", "10 a.m. PT", "automatically", "need to sign up", "60 minutes"])
report("openai_skydive_promo.html", ["January 2, 2027", "one hour each week", "10 a.m. PT", "automatically", "need to sign up", "60 minutes"])
report("openai_index_astra.html", ["Free", "free", "Skydive", "Plus", "Pro"])
report("minimax_www_pricing.html", ["1660", "2026-11-18", "4K", "5 折", "5折"])
report("devin_models.html", ["through December 8", "free with no end date", "no end date"])
report("anthropic_pricing.html", ["Opus 5.6", "Sonnet 5.6", "Opus 5.5", "Sonnet 5.5", "Free", "free"])
report("aihot_free.html", ["12月24日核实", "12月23日核实", "¥811", "57 项", "Hy4.1", "12月22日核实"])
report("freellm.html", ["Models Tracked", "Free &amp; Online", "No Credit Card", "Providers"])
