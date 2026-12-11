"""Fight-HUD label strip, all three groups glued (no spaces), kanji + abbreviation:
EN  体力HP  Stance気BP  Energy霊MP      PT  体力HP  Prumo気BP  Energia霊MP
Writes enUS/HUD and ptBR/HUD hud_tiles.bin + hud_row.bin (run from repo root; --write to save).
Strip = 8 px tall, tile columns: red 3-6, blue 13-18, yellow 24-29 (16 tiles + 1 blank)."""
import numpy as np, sys, struct
from PIL import Image, ImageFont, ImageDraw
def kanji(ch):
    F=ImageFont.truetype('/usr/share/fonts/truetype/fonts-japanese-gothic.ttf',8); m=Image.new('L',(16,16),0); dr=ImageDraw.Draw(m); dr.fontmode='1'; dr.text((2,2),ch,font=F,fill=255)
    bb=m.getbbox(); return (0,np.array(m.crop((bb[0],bb[1],bb[2],bb[1]+8)))>0)
REI=["########","#.#..#.#",".######.",".#.##.#.",".######.",".######.","########"]
def G(rows,top): return (top,np.array([[c=='#' for c in r] for r in rows]))
GL={
'H':G(["#...#","#...#","#...#","#####","#...#","#...#","#...#"],0),
'P':G(["####.","#...#","#...#","####.","#....","#....","#...."],0),
'B':G(["####.","#...#","#...#","####.","#...#","#...#","####."],0),
'M':G(["#...#","##.##","#.#.#","#...#","#...#","#...#","#...#"],0),
'E':G(["#####","#....","#....","####.","#....","#....","#####"],0),
'e4':G(["####","#...","#...","###.","#...","#...","####"],0),
'e3':G(["###","#..","#..","##.","#..","#..","###"],0),
'S':G([".###.","#...#","#....",".###.","....#","#...#",".###."],0),
't':G([".#.","###",".#.",".#.",".#.",".##"],1),
'a':G([".##.","...#",".###","#..#",".###"],2),
'n':G(["###.","#..#","#..#","#..#","#..#"],2),
'c':G([".###","#...","#...","#...",".###"],2),
'e':G([".##.","#..#","####","#...",".###"],2),
'r':G(["#.#","##.","#..","#..","#.."],2),
'u':G(["#..#","#..#","#..#","#..#",".###"],2),
'm':G(["####.","#.#.#","#.#.#","#.#.#","#.#.#"],2),
'o':G([".##.","#..#","#..#","#..#",".##."],2),
'g':G([".###","#..#","#..#","#..#",".###","###."],2),
'y':G(["#..#","#..#","#..#","#..#",".###","###."],2),
'i':G(["#",".","#","#","#","#"],1),
}
KAN={'体':kanji('体'),'力':kanji('力'),'気':kanji('気'),'霊':(0,np.array([[c=='#' for c in r] for r in REI]))}
# item: ('g',key) letter | ('k',char) kanji ; spec: list of (item, gap_after)
def word(s,nogap=(),subs={}):
    out=[]
    for i,ch in enumerate(s):
        out.append((('g',subs.get(i,ch)),0 if (i in nogap or i==len(s)-1) else 1))
    return out
def kan(chs,end=0): return [(('k',c),1 if i<len(chs)-1 else end) for i,c in enumerate(chs)]
def sp1(items):  # 1 px gap after the word that precedes the kanji
    return [(it,1 if j==len(items)-1 else g) for j,(it,g) in enumerate(items)]
SPEC={
 'enUS':[(1,28,28,kan('体力',1)+word('HP')),(2,104,47,sp1(word('Stance'))+kan('気',1)+word('BP')),(3,192,48,word('Energy')+kan('霊')+word('MP'))],
 'ptBR':[(1,28,28,kan('体力',1)+word('HP')),(2,106,43,sp1(word('Prumo'))+kan('気',1)+word('BP')),(3,192,48,word('Energia',nogap=(5,),subs={0:'e4'})+kan('霊')+word('MP'))],
}
if '--kanji-mid' not in sys.argv:  # default: kanji first
    SPEC={
     'enUS':[(1,28,28,kan('体力',1)+word('HP')),(2,104,47,kan('気',1)+word('Stance')+word('BP')),(3,192,48,kan('霊',1)+sp1(word('Energy',subs={0:'e3'}))+word('MP'))],
     'ptBR':[(1,28,28,kan('体力',1)+word('HP')),(2,106,43,kan('気',1)+word('Prumo')+word('BP')),(3,192,48,kan('霊',1)+sp1(word('Energia',nogap=(3,5),subs={0:'e3'}))+word('MP'))],
    }
    # sigla glued to the word with a 1 px separator
    for l in SPEC:
        SPEC[l]=[(c,x,w,[(it,(1 if (c==2 and j+1<len(its) and its[j+1][0]==('g','B')) else g)) for j,(it,g) in enumerate(its)]) for c,x,w,its in SPEC[l]]
def tile_bytes(px):
    out=bytearray(32)
    for r in range(8):
        for p in range(4):
            b=0
            for c in range(8): b|=((int(px[r,c])>>p)&1)<<(7-c)
            out[(p//2)*16+r*2+(p%2)]=b
    return bytes(out)
def render(lang):
    img=np.full((8,256),4)
    for colr,x0,wexp,items in SPEC[lang]:
        x=x0
        for (kind,key),gap in items:
            top,bm=(GL[key] if kind=='g' else KAN[key])
            for r in range(bm.shape[0]):
                for c in range(bm.shape[1]):
                    if bm[r,c] and 0<=top+r<8: img[top+r,x+c]=colr
            x+=bm.shape[1]+gap
        print(lang,colr,'x',x0,'..',x-1,'width',x-x0,'planned',wexp)
    return img
def main(write):
    prev=[]
    for lang in SPEC:
        img=render(lang)
        cols=[c for c in range(32) if (img[:,c*8:c*8+8]!=4).any()]
        assert len(cols)<=16,(lang,cols)
        tiles=b''; row=[None]*32
        for k,c in enumerate(cols):
            t=img[:,c*8:c*8+8].copy(); attr=0x400
            if (t==3).any():          # yellow: palette 0, colour $0A (255,255,123); bg = palette-0 black ($07)
                t[t==3]=10; t[t==4]=7; attr=0
            tiles+=tile_bytes(t); row[c]=attr|(143+k)
        blank=143+len(cols); tiles+=tile_bytes(np.full((8,8),4)); row=[r if r is not None else 0x400|blank for r in row]
        tiles=tiles.ljust(17*32,b'\0')
        print(lang,len(cols),'cols',cols)
        if write:
            open(f'{lang}/HUD/hud_tiles.bin','wb').write(tiles); open(f'{lang}/HUD/hud_row.bin','wb').write(struct.pack('<32H',*row))
        pal={1:(255,40,41),2:(115,222,255),3:(255,255,123),4:(0,0,0)}
        a=np.array([[pal[int(v)] for v in r] for r in img],np.uint8); prev.append(np.kron(a,np.ones((6,6,1),np.uint8)))
    Image.fromarray(np.vstack([prev[0],np.zeros((12,1536,3),np.uint8),prev[1]])).save('/tmp/hud_preview2.png')
main('--write' in sys.argv)
