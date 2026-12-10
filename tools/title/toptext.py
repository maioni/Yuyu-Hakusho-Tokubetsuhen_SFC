#!/usr/bin/env python3
"""Titulo v2.x (logo personalizado): subtitulo de cima em fonte de pixel fina (como o LogoOriginal) e linha de versao de baixo
no mesmo formato curto do LogoOriginal ('EN-US MAIONI-STONEBOAT' / 'PT-BR MAIONI-STONEBOAT', fonte 3x5).
uso: toptext.py <rom_v2_in> <rom_out> <enUS|ptBR>   (cores de cada paleta ficam: subtitulo e versao 1/10 = branco com contorno roxo)"""
import sys,os,struct,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pixfont import FN
import numpy as np
rin,rout,lang=sys.argv[1:4]
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'pressstart.py')).read().split("# glifos do JP")[0]
exec(src.replace("jp,rin,rout,lang=sys.argv[1:5]","").replace("JP=open(jp,'rb').read();r=bytearray(open(rin,'rb').read())","r=bytearray(open(rin,'rb').read())").replace("import lzp,numpy as np","import numpy as np"))
nsz={'enUS':15584,'ptBR':15808}[lang]
nm=list(struct.unpack('<1024H',r[0x290800:0x291000]));st=bytes(r[0x291000:0x291000+nsz]);img=decode(st,nm)
SUB={'enUS':'Ghost Files','ptBR':'Relatório do Mundo Espiritual'}[lang]
# limpa o subtitulo antigo (so indices 1/10 nas linhas 8-23) e a linha de versao (linhas 208-215)
for y in range(0,24):
    for x in range(256):
        if img[y,x] in(1,10):img[y,x]=0
img[208:216]=0
cols=[];x=0
for ch in SUB:
    top,rows=FN[ch];w=max((len(q) for q in rows),default=3);cols.append((x,top,rows));x+=w+1
W=x-1;ox=(256-W)//2;oy=11;m=set()
for x0,top,rows in cols:
    for rr,row in enumerate(rows):
        for c,v in enumerate(row):
            if v=='1':m.add((ox+x0+c,oy+top+rr))
for (x,y) in m:img[y,x]=1
for y in range(0,24):
    for x in range(256):
        if (x,y) not in m and any((x+dx,y+dy) in m for dx in(-1,0,1) for dy in(-1,0,1)):img[y,x]=10
F=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'font3x5.json')))
T=('EN-US' if lang=='enUS' else 'PT-BR')+' MAIONI-STONEBOAT';wv=len(T)*4-1;vx=(256-wv)//2;mv=set()
for i,ch in enumerate(T):
    if ch==' ':continue
    for yy,row in enumerate(F[ch]):
        for xx,v in enumerate(row):
            if v=='1':mv.add((vx+i*4+xx,210+yy))
for (x,y) in mv:img[y,x]=1
for y in range(208,216):
    for x in range(256):
        if (x,y) not in mv and any((x+dx,y+dy) in mv for dx in(-1,0,1) for dy in(-1,0,1)):img[y,x]=10
cells=[rr*32+c for rr in (0,1,2,26) for c in range(32)];cs=set(cells)
outside={e&0x3ff for i,e in enumerate(nm) if i not in cs and e&0x3ff}
attrs={}
for i in cells:
    if nm[i]&0x3ff:attrs.setdefault(i//32,[]).append(nm[i]>>10)
new=list(nm);tiles=bytearray(st);nt=len(st)//32
pool=[t for t in range(1,nt) if t not in outside];pi=0;asg={}
for i in cells:
    yy,xx=divmod(i,32);a=img[yy*8:yy*8+8,xx*8:xx*8+8]
    if not a.any():new[i]=0;continue
    at=(max(attrs[yy],key=attrs[yy].count) if yy in attrs else 0)<<10
    e=enc4(a)
    if (e,at) in asg:new[i]=asg[(e,at)];continue
    if pi>=len(pool):raise SystemExit('faltam tiles')
    t=pool[pi];pi+=1;tiles[t*32:t*32+32]=e;asg[(e,at)]=t|at;new[i]=t|at
assert len(tiles)==nsz
r[0x290800:0x291000]=struct.pack('<1024H',*new);r[0x291000:0x291000+nsz]=tiles
open(rout,'wb').write(r);print('ok',lang,'tiles',pi,'de',len(pool),'attrs',{k:set(v) for k,v in attrs.items()})
