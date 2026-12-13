#!/usr/bin/env python3
"""ptBR: etiquetas 1P/2P (Narrator/preset2.bin, tiles 0-3 e 4-7, linhas 0-1) viram 1J/2J: troca o 'P' por um 'J' no mesmo estilo
(contorno 1, corpo 5). uso: jogador.py <arquivo preset2.bin> [preview.png]"""
import sys
# J no estilo do P original de "1P/2P": tracos de 2 px (5), contorno de 1 px (1), cantos claros (4) nas pontas das barras
J=["..######.",".....##.."]+[".....##.."]*7+["##...##..","##...##..",".#####..."]   # mesmo J da placa do tipo de combate (tipo_combate.py)
d=bytearray(open(sys.argv[1],'rb').read())
def tp(x,y):return (y//8)*16+x//8,(y%8)*2,7-x%8
def get(x,y):
    t,r,s=tp(x,y);b=d[t*32:t*32+32]
    return ((b[r]>>s)&1)|(((b[r+1]>>s)&1)<<1)|(((b[16+r]>>s)&1)<<2)|(((b[17+r]>>s)&1)<<3)
def put(x,y,v):
    t,r,s=tp(x,y)
    for pl,o in enumerate((r,r+1,16+r,17+r)):
        i=t*32+o;d[i]=(d[i]&~(1<<s))|(((v>>pl)&1)<<s)
for x0,bg in ((0,8),(32,7)):
    for y in range(1,15):
        for x in range(x0+15,x0+31):put(x,y,bg)
    body={(x0+19+c,2+r) for r,row in enumerate(J) for c,ch in enumerate(row) if ch=='#'}
    for q in body:put(*q,5)
    for (x,y) in body:
        for dx in(-1,0,1):
            for dy in(-1,0,1):
                if (x+dx,y+dy) not in body:put(x+dx,y+dy,1)
    for x,y in((x0+20,2),(x0+19,13),(x0+25,13)):put(x,y,4)   # cantos claros
    for y in(1,2,3):put(x0+19,y,1)
    put(x0+26,13,1);put(x0+26,14,1);put(x0+18,14,1)   # contorno do canto claro da base   # contorno a esquerda do canto claro da barra
# COM -> CPU (tag 32x16 = tiles 8-11 / linha 1). Mesmo estilo do COM original: tracos de 1 px (5), cantos cinza (3/4),
# contorno de 1 px (1) em volta e verde (6) no fundo. O C e igual ao do COM; P e U seguem a grade do O e do M.
# mascaras (col,linha) na grade da tag: C cols 4..10, P cols 12..18, U cols 20..26, linhas 2..13
S={}
def st(c,r,v=5):S[(c,r)]=v
for c in range(5,10):st(c,2);st(c,13)
for r in range(3,13):st(4,r);st(10,r) if r<=3 or r>=12 else None
st(5,3,3);st(9,3,3);st(5,12,4);st(9,12,4)
for c in range(13,18):st(c,2);st(c,9)
for r in range(3,10):st(18,r)
for r in range(3,14):st(12,r)
st(13,3,3);st(17,3,3);st(13,8,4);st(17,8,4)
for r in range(2,13):st(20,r);st(26,r)
for c in range(21,26):st(c,13)
st(21,12,4);st(25,12,4)
for y in range(1,15):
    for x in range(65,95):put(x,y,6)
for (c,r),v in S.items():put(64+c,r,v)
for (c,r) in S:
    for dx in(-1,0,1):
        for dy in(-1,0,1):
            if (c+dx,r+dy) not in S and 0<=r+dy<=15:put(64+c+dx,r+dy,1)
open(sys.argv[1],'wb').write(d)
if len(sys.argv)>2:
    from PIL import Image
    im=Image.new('RGB',(96,16))
    for y in range(16):
        for x in range(96):v=get(x,y);im.putpixel((x,y),(v*28%256,)*3)
    im.resize((768,128),Image.NEAREST).save(sys.argv[2])
