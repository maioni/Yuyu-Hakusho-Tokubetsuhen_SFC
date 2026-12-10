#!/usr/bin/env python3
"""ptBR: etiquetas 1P/2P (Narrator/preset2.bin, tiles 0-3 e 4-7, linhas 0-1) viram 1J/2J: troca o 'P' por um 'J' no mesmo estilo
(contorno 1, corpo 5). uso: jogador.py <arquivo preset2.bin> [preview.png]"""
import sys
J=["..xxxxxx.",".....xx..",".....xx..",".....xx..",".....xx..",".....xx..",".....xx..",".....xx..","xx...xx..","xxx.xxx..",".xxxxxx..","..xxxx..."]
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
        for x in range(x0+16,x0+31):put(x,y,bg)
    body={(x0+18+c,2+r) for r,row in enumerate(J) for c,ch in enumerate(row) if ch=='x'}
    for q in body:put(*q,5)
    for (x,y) in body:
        for dx in(-1,0,1):
            for dy in(-1,0,1):
                if (x+dx,y+dy) not in body and get(x+dx,y+dy)==bg:put(x+dx,y+dy,1)
# COM -> CPU (tag 32x16 = tiles 8-11 / linha 1)
L={'C':[".xxxxxx.","xxxxxxxx","xx....xx"]+["xx......"]*6+["xx....xx","xxxxxxxx",".xxxxxx."],
   'P':["xxxxxxx.","xxxxxxxx"]+["xx....xx"]*3+["xxxxxxxx","xxxxxxx."]+["xx......"]*5,
   'U':["xx....xx"]*10+["xxxxxxxx",".xxxxxx."]}
for y in range(1,15):
    for x in range(65,95):put(x,y,6)
body={(66+i*10+c,2+r) for i,ch in enumerate('CPU') for r,row in enumerate(L[ch]) for c,v in enumerate(row) if v=='x'}
for q in body:put(*q,5)
for (x,y) in body:
    for dx in(-1,0,1):
        for dy in(-1,0,1):
            if (x+dx,y+dy) not in body:put(x+dx,y+dy,1)
open(sys.argv[1],'wb').write(d)
if len(sys.argv)>2:
    from PIL import Image
    im=Image.new('RGB',(96,16))
    for y in range(16):
        for x in range(96):v=get(x,y);im.putpixel((x,y),(v*28%256,)*3)
    im.resize((768,128),Image.NEAREST).save(sys.argv[2])
