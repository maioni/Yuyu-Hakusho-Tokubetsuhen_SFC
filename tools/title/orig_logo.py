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
# fonte de pixel fina (tracos de 1 px) no estilo do furigana JP: (linha_topo, [linhas]); capitais/ascendentes 6 linhas, altura-x 4
FN={'Y':(0,["101","101","010","010","010","010"]),'H':(0,["101","101","111","101","101","101"]),'G':(0,["011","100","100","101","101","011"]),
 'F':(0,["111","100","110","100","100","100"]),'R':(0,["110","101","101","110","101","101"]),'E':(0,["111","100","110","100","100","111"]),
 'M':(0,["10001","11011","10101","10001","10001","10001"]),
 'a':(2,["011","001","101","011"]),'e':(2,["011","111","100","011"]),'o':(2,["010","101","101","010"]),'u':(2,["101","101","101","011"]),
 's':(2,["011","100","001","110"]),'h':(0,["100","100","110","101","101","101"]),'k':(0,["100","100","101","110","101","101"]),
 't':(1,["010","111","010","010","011"]),'i':(0,["1","","1","1","1","1"]),'l':(0,["1"]*6),'r':(2,["011","100","100","100"]),
 'd':(0,["001","001","011","101","101","011"]),'n':(2,["110","101","101","101"]),'p':(2,["110","101","101","110","100","100"]),
 'ó':(0,["001","010","010","101","101","010"]),'-':(3,["111"]),' ':(0,[""]*0)}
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
subtitle();move(range(12,16),1,0,BAN);move(range(21,25),1,1,COPY);print('spare antes da versao',len(pool))
if len(pool)>=11:                                            # ptBR: sobram so ~11 tiles -> credito curto em fonte 3x5
    import json;F=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'font3x5.json')))
    T=('EN-US' if lang=='enUS' else 'PT-BR')+' MAIONI-STONEBOAT';bm=[[0]*88 for _ in range(8)]
    for i,ch in enumerate(T):
        if ch==' ':continue
        for y,row in enumerate(F[ch]):
            for x,v in enumerate(row):
                if v=='1':bm[1+y][i*4+x]=1
    full=[[1 if bm[y][x] else 0 for x in range(88)] for y in range(8)]
    for y in range(8):
        for x in range(88):
            if not bm[y][x] and any(0<=y+dy<8 and 0<=x+dx<88 and bm[y+dy][x+dx] for dx in(-1,0,1) for dy in(-1,0,1)):full[y][x]=4
    for t in range(11):
        p=[full[y][t*8+x] for y in range(8) for x in range(8)];n=pool.pop(0);js[n*32:n*32+32]=enc(p);jm[26*32+10+t]=0x400|n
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
