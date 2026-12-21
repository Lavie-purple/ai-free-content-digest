# -*- coding: utf-8 -*-
import re, io, sys, html, difflib
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
def txt(p):
    try: s=io.open(p,encoding='utf-8',errors='ignore').read()
    except FileNotFoundError: return ''
    s=re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>',' ',s)
    s=re.sub(r'(?s)<[^>]+>',' ',s)
    s=html.unescape(s)
    s=re.sub(r'\s+',' ',s)
    return s
def diff(name, lim=40, w=160):
    a=txt(f'tmp_105_s/{name}'); b=txt(f'tmp_106_s/{name}')
    print(f'===== {name}: textlen {len(a)} -> {len(b)}')
    aw=a.split(' '); bw=b.split(' ')
    sm=difflib.SequenceMatcher(None, aw, bw)
    n=0
    for tag,i1,i2,j1,j2 in sm.get_opcodes():
        if tag=='equal': continue
        old=' '.join(aw[i1:i2])[:w]; new=' '.join(bw[j1:j2])[:w]
        print(f'  [{tag}] -{old!r} +{new!r}')
        n+=1
        if n>=lim: print('  ...'); break
if __name__=='__main__':
    for n in sys.argv[1:]: diff(n)
