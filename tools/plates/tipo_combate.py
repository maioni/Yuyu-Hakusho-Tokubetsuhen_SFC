#!/usr/bin/env python3
"""ptBR: placas da tela "Escolha o tipo de combate" (1P vs COM / 1P vs 2P) -> 1J vs CPU / 1J vs 2J.
Os graficos ficam comprimidos (LZ do jogo) na ROM japonesa, sem mudar de lugar: 0x188000 (1P vs COM) e 0x185FF9 (1P vs 2P).
Cada folha tem a placa numa grade de 12x4 tiles (ids em G); trabalha-se numa imagem de indices 96x32.
  - P -> J: apaga o P (corpo + contorno), restaura o fundo e desenha um J no mesmo box (traco de 2 px, contorno 1 px).
  - COM -> CPU: o C fica; O -> P e M -> U, mesmas colunas, mesmo traco/contorno/sombra interna.
Patch no proprio arquivo.  uso: tipo_combate.py <rom>"""
import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','title'))
import lzp
G=[[44,45,46,47,96,97,98,99,100,101,102,103],[60,61,62,63,112,113,114,115,116,117,118,119],
   [72,73,74,75,76,77,78,79,104,105,106,107],[88,89,90,91,92,93,94,95,120,121,122,123]]
J=["xxxxxxxx.",".....xx..",".....xx..",".....xx..",".....xx..",".....xx..",".....xx..",".....xx..",".....xx..",
   "xx...xx..","xx...xx..",".xxxxxx.."]                      # 12 linhas, y 13..24
# P (largura 7) e U (largura 8), y 13..25 como o C no estilo de C/O/M da placa (barra 1 px, hastes 2 px)
P=[".#####.","##...##","##...##","##...##","##...##","##...##","######.","##.....","##.....","##.....","##.....","##.....","##....."]
U=["##....##"]*12+[".######."]
def cut(d):
    n=len(d)//32;T=[]
    for t in range(n):
        a=[[0]*8 for _ in range(8)]
        for y in range(8):
            b0,b1,b2,b3=d[t*32+y*2],d[t*32+y*2+1],d[t*32+16+y*2],d[t*32+17+y*2]
            for x in range(8):
                s=7-x;a[y][x]=((b0>>s)&1)|(((b1>>s)&1)<<1)|(((b2>>s)&1)<<2)|(((b3>>s)&1)<<3)
        T.append(a)
    return T
def pack(a):
    o=bytearray(32)
    for y in range(8):
        for x in range(8):
            v=a[y][x];s=7-x
            for pl,off in enumerate((y*2,y*2+1,16+y*2,17+y*2)):o[off]|=((v>>pl)&1)<<s
    return bytes(o)
def getI(T):
    return [[T[G[y//8][x//8]][y%8][x%8] for x in range(96)] for y in range(32)]
def putI(d,I):
    T=cut(d);d=bytearray(d)
    for r in range(4):
        for c in range(12):
            a=[[I[r*8+y][c*8+x] for x in range(8)] for y in range(8)]
            d[G[r][c]*32:G[r][c]*32+32]=pack(a)
    return bytes(d)
def ring(I,body,x0,x1,y0,y1):
    for (x,y) in body:
        for dx in(-1,0,1):
            for dy in(-1,0,1):
                if (x+dx,y+dy) not in body and x0<=x+dx<=x1 and y0<=y+dy<=y1:I[y+dy][x+dx]=1
def p2j(I,x0,bg):
    """apaga o P (colunas x0-1..x0+9, linhas 13..25) e desenha o J. bg(y,x)= fundo da arte nessa posicao"""
    for y in range(13,26):
        for x in range(x0-1,x0+10):
            I[y][x]={13:0xF,14:1}.get(y) or bg(y,x)
    body={(x0+c,13+r) for r,row in enumerate(J) for c,ch in enumerate(row) if ch=='x'}
    for q in body:I[q[1]][q[0]]=2
    ring(I,body,x0-1,x0+9,13,25)
def com2cpu(I):
    """C fica (62..68); O (70..76) vira P; M (78..85) vira U"""
    X0,X1=69,86
    for y in range(13,26):
        for x in range(X0,X1+1):I[y][x]=1
    body=set()
    for ox,g in ((70,P),(78,U)):
        for r,row in enumerate(g):
            for c,ch in enumerate(row):
                if ch=='#':body.add((ox+c,13+r))
    for (x,y) in body:I[y][x]=2
    ring(I,body,X0,X1,13,25)
    allb=body|{(x,y) for y in range(13,26) for x in range(62,69) if I[y][x]==2}
    for y in range(17,25):                          # sombra interna: so longe do traco (como nos contra-furos do O original)
        for x in range(X0,X1+1):
            if I[y][x]==1 and all(abs(x-bx)>=2 or abs(y-by)>=2 for (bx,by) in allb):I[y][x]=3
# retoques do Daniel sobre a 1a versao (v2.14), (coluna,linha)->indice, no espaco 96x32 da placa
FIX={'com':{**{(24,13):3,(24,23):3,(24,15):10,(25,15):10,(26,15):1,(27,15):1,(32,15):1,(33,15):1,(24,16):1,(25,16):1,(32,16):1,
               (33,16):7,(33,17):1,(32,19):1,(33,20):1},
            **{(25,25):3,(26,25):2,(27,25):2,(28,25):2,(29,25):2,(30,25):3,(73,25):3,(74,25):3,(75,25):3,(76,25):3},
            **{(73,15):3,(73,16):3,(81,15):3,(82,15):3,(81,16):3,(82,16):3,(81,23):1,(82,23):1,(80,24):3,(83,24):3}},
     '2p':{**{(25,25):3,(26,25):2,(27,25):2,(28,25):2,(29,25):2,(30,25):3,(63,25):4,(64,25):2,(65,25):2,(66,25):2,(67,25):2,(68,25):2,(69,25):2,
            (76,25):3,(77,25):2,(78,25):2,(79,25):2,(80,25):2,(81,25):3},(84,15):1,(84,16):1,(24,13):3,(24,23):3,(75,13):3,(75,23):3}}
def apply(rom):
    r=bytearray(open(rom,'rb').read())
    for off,fn in ((0x188000,'com'),(0x185FF9,'2p')):
        d=lzp.dec(bytes(r[off:off+0x2000]))
        n=0;i=off                                    # tamanho comprimido original
        while True:
            f=r[i];i+=1
            if f==0:break
            b=f
            while True:
                c=b&1;b>>=1
                if b==0:break
                i+=1 if c else 2
        slot=i-off
        I=getI(cut(d))
        if fn=='com':
            p2j(I,24,lambda y,x:0xD if x not in(23,) else I[y][22]);com2cpu(I)
        else:
            p2j(I,24,lambda y,x:8);p2j(I,75,lambda y,x:8)
        for (x,y),v in FIX[fn].items():I[y][x]=v
        e=lzp.enc(putI(d,I))
        assert len(e)<=slot,(hex(off),len(e),slot)
        r[off:off+slot]=e+bytes(slot-len(e))
    open(rom,'wb').write(r)
if __name__=='__main__':apply(sys.argv[1])
