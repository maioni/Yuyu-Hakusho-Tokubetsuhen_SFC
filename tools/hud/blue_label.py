"""Rewrites only the blue (middle) group of the fight-HUD label strip:
EN '気 Stance', PT '気 Prumo'. Red/yellow groups are kept pixel-exact.
Usage: python3 blue_label.py [--write]  (run from repo root)"""
import numpy as np, sys
from PIL import Image
def dec(d):
    t=open(f'{d}/HUD/hud_tiles.bin','rb').read(); row=np.frombuffer(open(f'{d}/HUD/hud_row.bin','rb').read(),'<u2')
    return dec_from(t,row)
def dec_from(t,row):
    img=np.full((8,256),-1); 
    for c in range(32):
        k=(row[c]&0x3ff)-143
        if 0<=k<16:
            b=t[k*32:k*32+32]
            for r in range(8):
                for x in range(8):
                    img[r,c*8+x]=sum(((b[(pl//2)*16+r*2+(pl%2)]>>(7-x))&1)<<pl for pl in range(4))
    return img,row,t
def tile_bytes(px):
    out=bytearray(32)
    for r in range(8):
        for p in range(4):
            b=0
            for c in range(8): b|=((int(px[r,c])>>p)&1)<<(7-c)
            out[(p//2)*16+r*2+(p%2)]=b
    return bytes(out)
def kanji(ch):
    from PIL import ImageFont,ImageDraw
    F=ImageFont.truetype('/usr/share/fonts/truetype/fonts-japanese-gothic.ttf',8); m=Image.new('L',(16,16),0); dr=ImageDraw.Draw(m); dr.fontmode='1'; dr.text((2,2),ch,font=F,fill=255)
    bb=m.getbbox(); return np.array(m.crop((bb[0],bb[1],bb[2],bb[1]+8)))>0
def G(rows,top):  # glyph rows (list of str) placed starting at tile row `top`
    return (top,[[c=='#' for c in r] for r in rows])
GL={
'S':G([".###.","#...#","#....",".###.","....#","#...#",".###."],0),
't':G([".#.","###",".#.",".#.",".#.",".##"],1),
'a':G([".##.","...#",".###","#..#",".###"],2),
'n':G(["###.","#..#","#..#","#..#","#..#"],2),
'c':G([".###","#...","#...","#...",".###"],2),
'e':G([".##.","#..#","####","#...",".###"],2),
'P':G(["####.","#...#","#...#","####.","#....","#....","#...."],0),
'r':G(["#.##","##..","#...","#...","#..."],2),
'u':G(["#..#","#..#","#..#","#..#",".###"],2),
'm':G(["####.","#.#.#","#.#.#","#.#.#","#.#.#"],2),
'o':G([".##.","#..#","#..#","#..#",".##."],2),
}
def render(img0,cols,word,kan,x0,gap=2):
    img=img0.copy()
    for c in cols: img[:,c*8:c*8+8]=4
    x=x0
    for r in range(8):
        for cc in range(kan.shape[1]):
            if kan[r,cc]: img[r,x+cc]=2
    x+=kan.shape[1]+gap
    for ch in word:
        top,g=GL[ch]
        for r,rw in enumerate(g):
            for cc,v in enumerate(rw):
                if v: img[top+r,x+cc]=2
        x+=len(g[0])+1
    return img,x-1
def main(write):
    cfg={'enUS':('Stance',range(14,19)),'ptBR':('Prumo',range(14,19))}
    out={}
    for d,(word,cols) in cfg.items():
        img,row,t=dec(d)
        row=row.copy(); blank=int(row[0])
        old=[c for c in range(8,23) if int(row[c])!=blank]
        if old!=list(cols):   # relocate blue tiles to the target columns
            words=[row[c] for c in old]
            for c in old: row[c]=blank
            for c,wd in zip(cols,words): row[c]=wd
            img,_,_=dec_from(t,row)
        # existing kanji (first blue run)
        kan=kanji('気')
        wpx=sum(len(GL[c][1][0]) for c in word)+len(word)-1
        total=kan.shape[1]+2+wpx; x0=8*cols[0]
        new,end=render(img,cols,word,kan,x0)
        assert x0>=8*cols[0] and end<8*cols[-1]+8,(d,x0,end)
        t2=bytearray(t)
        for c in cols:
            k=(row[c]&0x3ff)-143; t2[k*32:k*32+32]=tile_bytes(new[:,c*8:c*8+8])
        out[d]=(new,bytes(t2),x0,end)
        if write:
            open(f'{d}/HUD/hud_tiles.bin','wb').write(bytes(t2))
            open(f'{d}/HUD/hud_row.bin','wb').write(row.astype('<u2').tobytes())
        print(d,word,'x',x0,end,'centre',(x0+end)/2)
    # preview
    pal={1:(230,60,60),2:(80,200,230),3:(240,220,60),4:(10,10,30),-1:(10,10,30),0:(0,0,0)}
    ims=[]
    for d,(new,_,_,_) in out.items():
        a=np.zeros((8,256,3),np.uint8)
        for r in range(8):
            for x in range(256): a[r,x]=pal[int(new[r,x])]
        ims.append(np.kron(a,np.ones((6,6,1),np.uint8)))
    Image.fromarray(np.vstack([ims[0],np.zeros((12,1536,3),np.uint8),ims[1]])).save('/tmp/hud_preview.png')
main('--write' in sys.argv)
