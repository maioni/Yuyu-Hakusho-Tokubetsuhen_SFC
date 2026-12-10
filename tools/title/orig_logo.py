#!/usr/bin/env python3
"""Variante 'logo original' do titulo: o JP carrega seu proprio logo/paletas (codigo 0x50A3-0x562A volta aos bytes JP) e
um unico gancho em $80D125 copia para a WRAM um mapa+tiles montados aqui: logo JP intacto; furigana -> subtitulo,
faixa 特別篇 -> EDICAO ESPECIAL, copyright e linha de versao vem do titulo v2.0 (cores convertidas p/ as paletas JP).
uso: orig_logo.py <jp.sfc> <rom_v2> <rom_out> <enUS|ptBR>
shortcut: usa a area livre 0x318140 (um banco, zeros) sem checar alem do assert; PRESS START fica o do JP (falta espaco de tiles p/ PRESSIONE START)."""
import sys,os,struct
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import lzp
jp,rin,rout,lang=sys.argv[1:5]
JP=open(jp,'rb').read();r=bytearray(open(rin,'rb').read())
jm=list(struct.unpack('<1024H',lzp.dec(JP[0x0E*0x8000+0x1E37:][:0x2000])));js=bytearray(lzp.dec(JP[0x0A*0x8000:][:0x6000]))
nm=struct.unpack('<1024H',r[0x290800:0x291000]);nsz={'enUS':15584,'ptBR':15808}[lang];ns=bytes(r[0x291000:0x291000+nsz])
def px(b,i):
    t=b[i*32:i*32+32]
    return [((t[2*y]>>(7-x))&1)|(((t[2*y+1]>>(7-x))&1)<<1)|(((t[16+2*y]>>(7-x))&1)<<2)|(((t[17+2*y]>>(7-x))&1)<<3) for y in range(8) for x in range(8)]
def enc(p):
    o=bytearray(32)
    for y in range(8):
        for x in range(8):
            v=p[y*8+x];s=7-x
            for pl,off in enumerate((2*y,2*y+1,16+2*y,17+2*y)):o[off]|=((v>>pl)&1)<<s
    return bytes(o)
ids=lambda rows:{jm[r*32+c]&0x3ff for r in rows for c in range(32) if jm[r*32+c]&0x3ff}
pool=sorted(ids((1,2))|ids((13,14,15,16))|ids((22,23,24,25)))+list(range(468,512))
BLANK=0x0400
import numpy as np
JPI=np.zeros((32,256),int)                           # copyright do JP (rows 22-25) antes de apagar; a linha 2 e identica -> copiada pixel a pixel
for k,r_ in enumerate(range(22,26)):
    for c in range(32):
        e=jm[r_*32+c];i=e&0x3ff
        if i:
            t=np.array(px(js,i)).reshape(8,8)
            if e&0x4000:t=t[:,::-1]
            if e&0x8000:t=t[::-1]
            JPI[k*8:k*8+8,c*8:c*8+8]=t

PSI=np.zeros((16,256),int);PSA=0                       # PRESS START do JP (rows 28-29): glifos P R E S T A, para montar PRESSIONE START (ptBR)
for k,r_ in enumerate((28,29)):
    for c in range(32):
        e=jm[r_*32+c];i=e&0x3ff
        if i:
            PSA=PSA or (e&0xFC00);t=np.array(px(js,i)).reshape(8,8)
            if e&0x4000:t=t[:,::-1]
            if e&0x8000:t=t[::-1]
            PSI[k*8:k*8+8,c*8:c*8+8]=t
for rr in ((1,2),(13,14,15,16),(22,23,24,25)):
    for r_ in rr:
        for c in range(32):jm[r_*32+c]=BLANK
js+=bytes(0x4000-len(js))
# mapeamento de indices de cor v2.0 -> paleta JP (por regiao)
SUB={0:0,1:1,10:4}                                    # branco / contorno roxo (identicos)
BAN={0:0,1:14,2:15,4:2,5:3,7:8,11:12,12:13,13:10,15:11} # paleta 0 do JP (mais proxima)
COPY={0:0,1:1}
VER={0:0,14:1,2:4,3:1}
SUBT={'enUS':'Yu Yu Hakusho - Ghost Files','ptBR':'Yu Yu Hakusho - Relatório do Mundo Espiritual'}
from pixfont import FN
def subtitle():
    t=SUBT[lang];cols=[];x=0
    for ch in t:
        top,rows=FN[ch];w=max((len(r) for r in rows),default=3);cols.append((x,top,rows));x+=w+1
    W=x-1;ox=(256-W)//2;oy=4
    m=set()
    for x0,top,rows in cols:
        for r,row in enumerate(rows):
            for c,v in enumerate(row):
                if v=='1':m.add((ox+x0+c,oy+1+top+r))
    g=[[0]*256 for _ in range(16)]
    for (x,y) in m:g[y][x]=1
    for y in range(16):
        for x in range(256):
            if (x,y) not in m and any((x+dx,y+dy) in m for dx in(-1,0,1) for dy in(-1,0,1)):g[y][x]=4
    for r_ in (0,1):
        for c in range(32):
            p=tuple(g[r_*8+y][c*8+x] for y in range(8) for x in range(8))
            if not any(p):continue
            if p not in GOT:
                if not pool:raise SystemExit('faltam tiles subtitulo')
                n=pool.pop(0);GOT[p]=n;js[n*32:n*32+32]=enc(p)
            jm[(1+r_)*32+c]=0x400|GOT[p]
    print('subtitulo largura',W)
GOT={}
def move(rows,dr,pal,cmap):
    got=GOT
    for r_ in rows:
        for c in range(32):
            e=nm[r_*32+c];i=e&0x3ff
            if not i:continue
            p=tuple(cmap.get(v,cmap.get(1,1)) for v in px(ns,i))
            if p not in got:
                if not any(p):got[p]=0;jm[(r_+dr)*32+c]=BLANK;continue
                if not pool:raise SystemExit('faltam tiles %d %d'%(r_,len(got)))
                n=pool.pop(0);got[p]=n;js[n*32:n*32+32]=enc(p)
            jm[(r_+dr)*32+c]=(e&0xC000)|(pal<<10)|got[p]
def movec(rows,dr,pal,cmap,shifts):
    """copyright: desloca cada linha de texto em pixels (centros iguais aos do JP: 127.5 e 127.5); shifts=[(y_local_ini,dx),...]"""
    import numpy as np
    r0=rows[0];img=np.zeros((len(rows)*8,256),int)
    for k,r_ in enumerate(rows):
        for c in range(32):
            e=nm[r_*32+c];i=e&0x3ff
            if i:
                t=np.array(px(ns,i)).reshape(8,8)
                if e&0x4000:t=t[:,::-1]
                if e&0x8000:t=t[::-1]
                img[k*8:k*8+8,c*8:c*8+8]=t
    CC=["...#####...",".##.....##.",".#.......#.","#...###...#","#..#......#","#..#......#","#..#......#","#...###...#",".#.......#.",".##.....##.","...#####..."]
    for ya,yb in ((0,19),):          # troca o © pequeno por um de 11x11 (tamanho do JP)
        cols=np.where((img[ya:yb]!=0).any(0))[0];xl=cols.min();xe=xl
        while xe<256 and (img[ya:yb,xe]!=0).any() and xe-xl<12:xe+=1
        ys=np.where((img[ya:yb,xl:xe]!=0).any(1))[0]+ya;yc=(ys.min()+ys.max())//2
        img[ya:yb,xl:xe]=0
        for dy,rw in enumerate(CC):
            for dx,ch in enumerate(rw):
                if ch=='#':img[yc-5+dy,xl+dx]=1
    img[19:]=JPI[19:]
    out=np.zeros_like(img)
    for y in range(img.shape[0]):
        dx=[d for y0,d in shifts if y>=y0][-1]
        out[y]=np.roll(img[y],dx)
    for k,r_ in enumerate(rows):
        for c in range(32):
            p=tuple(cmap.get(int(v),cmap.get(1,1)) for v in out[k*8:k*8+8,c*8:c*8+8].flatten())
            if not any(p):jm[(r_+dr)*32+c]=BLANK;continue
            if p not in GOT:
                if not pool:raise SystemExit('faltam tiles copyright')
                n=pool.pop(0);GOT[p]=n;js[n*32:n*32+32]=enc(p)
            jm[(r_+dr)*32+c]=(pal<<10)|GOT[p]
PSIDS=[jm[r_*32+c] for r_ in(28,29) for c in range(32) if jm[r_*32+c]&0x3ff]

def pressione():
    """ptBR: redesenha a faixa 'PRESS START' como 'PRESSIONE START' no estilo JP; reaproveita os tiles do PRESS START do JP (exclusivos das rows 28-29)"""
    ys=np.where((PSI!=0).any(1))[0];y0,y1=ys.min(),ys.max();sub=PSI[y0:y1+1];ink=sub!=0;H=sub.shape[0]
    segs=[];st=None
    for x in range(256):
        if ink[:,x].any() and st is None:st=x
        if not ink[:,x].any() and st is not None:segs.append((st,x-1));st=None
    def split(sg):
        a,b=sg;n=max(1,round((b-a+1)/12.3))
        if n==1:return [sg]
        cuts=[a]
        for k in range(1,n):
            e=a+round(k*(b-a+1)/n);cuts.append(min(range(e-3,e+4),key=lambda x:ink[:,x].sum()))
        cuts.append(b+1);return [(cuts[i],cuts[i+1]-1) for i in range(n)]
    segs=[q for sg in segs for q in split(sg)];assert len(segs)==10,len(segs)
    G={}
    for ch,(a,b) in zip('PRESSSTART',segs):G.setdefault(ch,sub[:,a:b+1]!=0)
    def I_():
        g=np.zeros((H,IW),bool);g[0:2,0:IW]=1;g[H-2:H,0:IW]=1;g[2:H-2,IW//2-1:IW//2+2]=1;return g
    def O_():
        g=np.zeros((H,12),bool)
        for y in range(H):
            if y in(0,H-1):g[y,3:9]=1
            elif y in(1,H-2):g[y,1:11]=1
            else:g[y,0:3]=1;g[y,9:12]=1
        return g
    def N_():
        g=np.zeros((H,12),bool);g[0:2,0:5]=1;g[0:2,8:12]=1;g[H-2:H,0:4]=1;g[H-2:H,7:12]=1
        g[2:H-2,1:3]=1;g[2:H-2,9:11]=1
        for y in range(2,H-2):
            x0=1+round((y-2)*7/(H-5));g[y,x0:x0+3]=1
        return g
    yv=int(np.bincount(sub[sub!=0]).argmax())
    others={jm[r_*32+c]&0x3ff for r_ in range(32) if r_ not in(28,29) for c in range(32)}-{0}
    free=sorted({e&0x3ff for e in PSIDS}-others);avail=len(pool)+len(free)
    best=None
    for IW in (9,8,7):
     G['I']=I_();G['O']=O_();G['N']=N_()
     for gap in (2,1):
       for sp in (12,10,8,6):
        for dy in range(0,17-H):
            cols=[];w=0
            for ch in 'PRESSIONE START':
                if ch==' ':w+=sp;continue
                cols.append((w,G[ch]));w+=G[ch].shape[1]+gap
            w-=gap
            for dx in range(8):
                x0=(256-w)//2+dx-3;img=np.zeros((16,256),int)
                for x,g in cols:
                    for yy in range(H):
                        for xx in range(g.shape[1]):
                            if g[yy,xx]:img[dy+yy,x0+x+xx]=yv
                T={tuple(img[r_*8+y,c*8:c*8+8][x] for y in range(8) for x in range(8)) for r_ in(0,1) for c in range(32) if False}
                T=set()
                for r_ in (0,1):
                    for c in range(32):
                        a=img[r_*8:r_*8+8,c*8:c*8+8]
                        if a.any():T.add(tuple(a.flatten()))
                if best is None or len(T)<best[0]:best=(len(T),gap,sp,dx,img,dy,IW)
    n,gap,sp,dx,img,dy,IW=best;print('PRESSIONE: IW',IW,'H',H,'tiles',n,'gap',gap,'sp',sp,'dy',dy,'disp',avail)
    if n>avail-0:raise SystemExit('faltam tiles PRESSIONE')
    pool.extend(free);asg={}
    for r_,rr in enumerate((28,29)):
        for c in range(32):
            a=img[r_*8:r_*8+8,c*8:c*8+8]
            if not a.any():jm[rr*32+c]=0;continue
            k=tuple(a.flatten())
            if k not in asg:
                t=pool.pop(0);asg[k]=t;js[t*32:t*32+32]=enc(list(k))
            jm[rr*32+c]=PSA|asg[k]
subtitle();move(range(12,16),1,0,BAN);movec(range(21,25),1,1,COPY,[(0,1),(19,0)]);print('spare antes da versao',len(pool))
if lang=='ptBR':pressione()
if len(pool)>=6:                                             # credito em fonte 3x5; com poucos tiles livres (ptBR, apos PRESSIONE) so 'PT-BR MAIONI'
    import json;F=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'font3x5.json')))
    T=('EN-US' if lang=='enUS' else 'PT-BR')+(' MAIONI-STONEBOAT' if len(pool)>=11 else ' MAIONI');NT=(len(T)*4+7)//8;bm=[[0]*(NT*8) for _ in range(8)]
    for i,ch in enumerate(T):
        if ch==' ':continue
        for y,row in enumerate(F[ch]):
            for x,v in enumerate(row):
                if v=='1':bm[1+y][i*4+x]=1
    full=[[1 if bm[y][x] else 0 for x in range(NT*8)] for y in range(8)]
    for y in range(8):
        for x in range(NT*8):
            if not bm[y][x] and any(0<=y+dy<8 and 0<=x+dx<NT*8 and bm[y+dy][x+dx] for dx in(-1,0,1) for dy in(-1,0,1)):full[y][x]=4
    for t in range(NT):
        p=[full[y][t*8+x] for y in range(8) for x in range(8)];n=pool.pop(0);js[n*32:n*32+32]=enc(p);jm[26*32+(32-NT)//2+t]=0x400|n
print('tiles livres no pool',len(pool))
r[0x50A3:0x562B]=JP[0x50A3:0x562B]
base=0x318140;assert not any(r[base:base+0x7ec0]),'area ocupada'
mapb=b''.join(v.to_bytes(2,'little') for v in jm);setb=bytes(js)
def build(sa,ma):
    c=bytearray([0x08,0xC2,0x30,0x48,0xDA,0x5A])
    for src,dst,n in ((sa,0x2000,0x4000),(ma,0x0000,0x0800)):
        c+=bytes([0xA2,0,0]);L=len(c)
        c+=bytes([0xBF,src&255,src>>8&255,0xE3,0x9F,dst&255,dst>>8,0x7F,0xE8,0xE8,0xE0,n&255,n>>8])
        c+=bytes([0xD0,(L-(len(c)+2))&255])
    c+=bytes([0x7A,0xFA,0x68,0x28,0xA0,0,0,0xA9,0x30,0,0x5C,0x2B,0xD1,0x80]);return c
n0=len(build(0,0));sa=0x8000+(base-0x318000)+n0+0x140-0x140
sa=0x8140+n0;ma=sa+0x4000;c=build(sa,ma)
r[base:base+len(c)]=c;r[base+len(c):base+len(c)+0x4000]=setb;r[base+len(c)+0x4000:base+len(c)+0x4800]=mapb
r[0x5125:0x5129]=bytes([0x5C,0x40,0x81,0xE3])
assert base+len(c)+0x4800<=base+0x7ec0
open(rout,'wb').write(r);print('ok',lang)
