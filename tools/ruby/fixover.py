#!/usr/bin/env python3
"""Corrige so os romaji que passam da borda direita (extensao > LIM tiles): desloca para a esquerda o minimo.
uso: fixover.py <enUS|ptBR> <rom_v2.smc> [--write]"""
import re,sys,os
LIM=24
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'startalign.py')).read().split("lines=open(txt")[0]
exec(src)
lines=open(txt,encoding='utf-8').read().split('\n');fixed=0;fail=0
for n,l in enumerate(lines):
    if l.startswith('//') or not MK.search(l):continue
    try:toks=tokens(l)
    except ValueError:continue
    pieces=[];plain=[];x=0;k=0
    while k<len(toks):
        t=toks[k]
        if re.fullmatch(r'<\$[0-9A-F]{2}>',t) and k+1<len(toks) and toks[k+1]=='<$20>':
            pieces.append((int(t[2:4],16),(x>>3)+1,len(plain)));k+=2;continue
        plain.append(t)
        if not t.startswith('<'):x+=W[tbl[t]]
        k+=1
    if not pieces or max(c+span(p) for p,c,_ in pieces)<=LIM:continue
    cols=[];x=0                       # coluna de cada fronteira de token (0..len(plain))
    for t in plain:
        cols.append((x>>3)+1)
        if not t.startswith('<'):x+=W[tbl[t]]
    cols.append((x>>3)+1)
    pos=[None]*len(pieces);lim=LIM
    for i in range(len(pieces)-1,-1,-1):
        p,c,_=pieces[i];tg=min(c,lim-span(p))
        b=max((j for j in range(len(cols)) if cols[j]<=tg),default=None)
        if b is None:pos=None;break
        pos[i]=b;lim=cols[b]
    if pos is None or any(pos[i]>=pos[i+1] and cols[pos[i]]+span(pieces[i][0])>cols[pos[i+1]] for i in range(len(pieces)-1)):
        fail+=1;print('FALHA',n+1,l[:70]);continue
    out=[]
    for j,t in enumerate(plain):
        for i,b in enumerate(pos):
            if b==j:out.append('<$%02X><$20>'%pieces[i][0])
        out.append(t)
    new=''.join(out)
    if new!=l:fixed+=1;lines[n]=new;print(n+1,'\n ',l,'\n ',new)
print(lang,'corrigidas',fixed,'falhas',fail)
if write:open(txt,'w',encoding='utf-8').write('\n'.join(lines))
