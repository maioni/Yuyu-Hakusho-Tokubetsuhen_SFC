#!/usr/bin/env python3
"""Move o romaji (furigana) de falas em que ele caiu no meio/fim da frase para o INICIO da fala (como "On sho" em
'Hiei 「Do not mock the Evil Eye!」'). uso: startalign.py <enUS|ptBR> <rom_v2.smc> [--write]
So mexe nas linhas cujo 1o romaji esta a mais de 3 tiles do inicio do texto; mantem o espacamento relativo."""
import re,sys,os
lang,romf=sys.argv[1],sys.argv[2];write='--write' in sys.argv
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..')
ROM=open(romf,'rb').read();W=list(ROM[0x201000:0x201000+240])+[4,4]+[8]*14
FUR=ROM[0x200000+0x10F0:0x200000+0x10F0+256*32]
txt=os.path.join(R,'enUS/battle_text_enUS.txt' if lang=='enUS' else 'ptBR/battle_text_PTBR.txt')
tbl={}
for l in open(os.path.join(R,lang+'/Yuyu_PTBR.tbl'),encoding='utf-8').read().split('\n'):
    if '=' in l and not l.startswith('/'):
        k,v=l.split('=',1)
        if len(k) in(2,4):tbl[v]=int(k[:2],16)
LN=max(len(k) for k in tbl)
def tokens(s):
    out=[];i=0
    while i<len(s):
        if s.startswith('<end>',i):out.append('<end>');i+=5;continue
        if s[i]=='<':j=s.index('>',i);out.append(s[i:j+1]);i=j+1;continue
        for L in range(LN,0,-1):
            if s[i:i+L] in tbl:out.append(s[i:i+L]);i+=L;break
        else:raise ValueError(s[i:])
    return out
def span(c):
    g=FUR[c*32:c*32+32];return max(max((t+1 for t in range(4) if any(g[t*8:t*8+8])),default=1),1)
MK=re.compile(r'<\$([0-9A-F]{2})><\$20>')
lines=open(txt,encoding='utf-8').read().split('\n');moved=0
for n,l in enumerate(lines):
    if l.startswith('//') or not MK.search(l):continue
    try:toks=tokens(l)
    except ValueError:continue
    # separa marcadores e mede x de cada um
    pieces=[];plain=[];x=0;start=None;k=0
    while k<len(toks):
        t=toks[k]
        if re.fullmatch(r'<\$[0-9A-F]{2}>',t) and k+1<len(toks) and toks[k+1]=='<$20>':
            pieces.append((int(t[2:4],16),(x>>3)+1));k+=2;continue
        plain.append(t)
        if not t.startswith('<'):
            if start is None and t in('「','『'):start=x+W[tbl[t]]
            x+=W[tbl[t]]
        k+=1
    if not pieces or start is None:continue
    c0=(start>>3)+1;delta=pieces[0][1]-c0
    if delta<=3:continue
    tg=[max(c-delta,c0) for _,c in pieces]
    out=[];x=0;pi=0;nxt=0
    for t in plain:
        if t=='<end>':break
        while pi<len(pieces) and ((x>>3)+1)>=max(nxt,tg[pi]) and not t.startswith('<') or (pi<len(pieces) and t.startswith('<') and False):
            c=pieces[pi][0];out.append('<$%02X><$20>'%c);nxt=((x>>3)+1)+span(c);pi+=1
        out.append(t)
        if not t.startswith('<'):x+=W[tbl[t]]
    while pi<len(pieces):      # sobras: antes do <end>, com espacos ate liberar
        d=(x>>3)+1
        if d>=nxt:c=pieces[pi][0];out.append('<$%02X><$20>'%c);nxt=d+span(c);pi+=1
        else:out.append(' ');x+=W[tbl[' ']]
    out.append('<end>');new=''.join(out)
    if new!=l:
        moved+=1
        if moved<=8:print(n+1,'\n  ',l,'\n  ',new)
        lines[n]=new
print(lang,'linhas movidas',moved)
if write:open(txt,'w',encoding='utf-8').write('\n'.join(lines))
