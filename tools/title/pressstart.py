#!/usr/bin/env python3
"""Redesenha PRESS START / PRESSIONE START (titulo v2.x) no estilo do JP: serifado tipo maquina de escrever, traco de 2 px, sem sombra.
Letras P R E S T A vem dos glifos do proprio titulo JP (lidos da ROM JP); I O N sao desenhados aqui no mesmo estilo.
uso: pressstart.py <jp.sfc> <rom_v2_in> <rom_out> <enUS|ptBR>"""
import sys,os,struct
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import lzp,numpy as np
jp,rin,rout,lang=sys.argv[1:5]
JP=open(jp,'rb').read();r=bytearray(open(rin,'rb').read())
def tile4(d):
    a=np.zeros((8,8),np.uint8)
    for y in range(8):
        for x in range(8):
            s=7-x;a[y,x]=((d[2*y]>>s)&1)|(((d[2*y+1]>>s)&1)<<1)|(((d[16+2*y]>>s)&1)<<2)|(((d[17+2*y]>>s)&1)<<3)
    return a
def enc4(a):
    o=bytearray(32)
    for y in range(8):
        for x in range(8):
            v=int(a[y,x]);s=7-x
            o[2*y]|=(v&1)<<s;o[2*y+1]|=((v>>1)&1)<<s;o[16+2*y]|=((v>>2)&1)<<s;o[17+2*y]|=((v>>3)&1)<<s
    return bytes(o)
def decode(st,ENT):
    img=np.zeros((256,256),np.uint8)
    for i,e in enumerate(ENT):
        t=tile4(st[(e&0x3ff)*32:(e&0x3ff)*32+32])
        if e&0x4000:t=t[:,::-1]
        if e&0x8000:t=t[::-1]
        y,x=divmod(i,32);img[y*8:y*8+8,x*8:x*8+8]=t
    return img
# glifos do JP
jm=struct.unpack('<1024H',lzp.dec(JP[0x0E*0x8000+0x1E37:][:0x2000]));js=lzp.dec(JP[0x0A*0x8000:][:0x6000])
ji=decode(js,jm)
# acha a faixa amarela do PRESS START no JP (cor mais frequente nas linhas 224-247)
band=ji[224:248];ys=np.where((band!=0).any(1))[0]
print('JP band rows',ys.min()+224,ys.max()+224)
y0=ys.min()+224;y1=ys.max()+224
sub=ji[y0:y1+1];ink=(sub!=0)
cols=np.where(ink.any(0))[0];segs=[];s=None
for x in range(256):
    if ink[:,x].any() and s is None:s=x
    if not ink[:,x].any() and s is not None:segs.append((s,x-1));s=None
def split(seg):
    a,b=seg;n=max(1,round((b-a+1)/12.3))
    if n==1:return [seg]
    cuts=[a]
    for k in range(1,n):
        e=a+round(k*(b-a+1)/n);rng=range(e-3,e+4);c=min(rng,key=lambda x:ink[:,x].sum());cuts.append(c)
    cuts.append(b+1);return [(cuts[i],cuts[i+1]-1) for i in range(n)]
segs=[q for sg in segs for q in split(sg)];print('segs',segs)
assert len(segs)==10,len(segs)
G={}
word='PRESSSTART'                               # 10 glifos P R E S S S T A R T (o espaco nao conta)

for ch,(a,b) in zip(word,segs):G.setdefault(ch,(sub[:,a:b+1]!=0))
H=sub.shape[0];print('altura',H)
def I_():
    w=9;g=np.zeros((H,w),bool);g[0:2,0:9]=1;g[H-2:H,0:9]=1;g[2:H-2,3:6]=1;return g
def O_():
    w=12;g=np.zeros((H,w),bool)
    for y in range(H):
        if y in(0,H-1):g[y,3:9]=1
        elif y in(1,H-2):g[y,1:11]=1
        elif y in(2,H-3):g[y,0:12]=0;g[y,0:3]=1;g[y,9:12]=1;g[y,1:11]=1 if False else g[y,1:11]
        else:g[y,0:3]=1;g[y,9:12]=1
    for y in(2,H-3):g[y,0:3]=1;g[y,9:12]=1
    return g
def N_():
    w=12;g=np.zeros((H,w),bool);g[0:2,0:5]=1;g[0:2,8:12]=1;g[H-2:H,0:4]=1;g[H-2:H,7:12]=1
    g[2:H-2,1:3]=1;g[2:H-2,9:11]=1
    for y in range(2,H-2):
        x0=1+round((y-2)*7/(H-5));g[y,x0:x0+3]=1
    return g
G['I']=I_();G['O']=O_();G['N']=N_()
TXT='PRESS START' if lang=='enUS' else 'PRESSIONE START'
gap=2;sp=12
cols=[];w=0
for ch in TXT:
    if ch==' ':w+=sp;continue
    g=G[ch];cols.append((w,g));w+=g.shape[1]+gap
w-=gap;print('largura',w)
# imagem v2
nm=list(struct.unpack('<1024H',r[0x290800:0x291000]));nsz={'enUS':15584,'ptBR':15808}[lang];st=bytes(r[0x291000:0x291000+nsz])
img=decode(st,nm)
oldband=img[224:248];vals=np.bincount(oldband[oldband!=0]);print('cores na faixa',vals)
# amarelo = indice do JP (valor mais comum na faixa do JP)
yel=int(np.bincount(sub[sub!=0]).argmax());print('amarelo JP',yel)
yv=int(np.bincount(oldband[oldband!=0]).argmax()) if oldband.any() else yel
cells=[rr*32+c for rr in (28,29,30) for c in range(32)]
attrs=[e>>10 for i,e in enumerate(nm) if i in set(cells) and e&0x3ff]
print('attrs',set(attrs))
img[224:248]=0
x0=(256-w)//2;ytop=229
for x,g in cols:
    for yy in range(H):
        for xx in range(g.shape[1]):
            if g[yy,xx]:img[ytop+yy,x0+x+xx]=yv
cs=set(cells);outside={e&0x3ff for i,e in enumerate(nm) if i not in cs and e&0x3ff}
new=list(nm);tiles=bytearray(st);nt=len(st)//32
pool=[t for t in range(1,nt) if t not in outside];pi=0;asg={}
attr=max(set(attrs),key=attrs.count)<<10
for i in cells:
    yy,xx=divmod(i,32);a=img[yy*8:yy*8+8,xx*8:xx*8+8]
    if not a.any():new[i]=0;continue
    e=enc4(a)
    if e in asg:new[i]=asg[e];continue
    if pi>=len(pool):raise SystemExit('faltam tiles')
    t=pool[pi];pi+=1;tiles[t*32:t*32+32]=e;asg[e]=t|attr;new[i]=t|attr
assert len(tiles)==nsz
r[0x290800:0x291000]=struct.pack('<1024H',*new);r[0x291000:0x291000+nsz]=tiles
open(rout,'wb').write(r);print('ok',lang,'tiles usados',pi,'de',len(pool))
