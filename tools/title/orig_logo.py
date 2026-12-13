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
KERN=int(os.environ.get('KERN','1'));KR=int(os.environ.get('KR','2'));KT=int(os.environ.get('KT','4000'));SHO=eval(os.environ.get('SHO','((-1,0),(0,1),(-1,1))'));DXR=int(os.environ.get('DXR','3'));DDR=int(os.environ.get('DDR','1'))
V27=len(sys.argv)>5 and sys.argv[5]=='v27'          # texto do v2.7: pixels do banner v2 (cores e sombra originais) sem esticar nem estreitar
SERIF=len(sys.argv)>5 and sys.argv[5].startswith('serif')     # fonte serifada (Liberation Serif Bold) no banner; 'serifN' = limiar de cobertura 0.N
FINO=len(sys.argv)>5 and sys.argv[5]=='fino'      # variante com letras 1 px mais finas (sem o engrossamento a esquerda nem os retoques do Daniel)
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

JBI=np.zeros((40,256),int);BCELLS=[]                    # placa do JP (rows 12-16) antes de apagar; celulas ocupadas das rows 13-16
for k,r_ in enumerate(range(12,17)):
    for c in range(32):
        e=jm[r_*32+c];i=e&0x3ff
        if i:
            if r_>=13:BCELLS.append((r_,c))
            t=np.array(px(js,i)).reshape(8,8)
            if e&0x4000:t=t[:,::-1]
            if e&0x8000:t=t[::-1]
            JBI[k*8:k*8+8,c*8:c*8+8]=t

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
    from scipy.ndimage import binary_dilation
    t=SUBT[lang];rr=np.random.default_rng(3)
    def build(gaps,ox,oy=4):
        m=np.zeros((16,256),bool);x=0
        for k,ch in enumerate(t):
            top,rows=FN[ch];w=max((len(r) for r in rows),default=3)
            for r,row in enumerate(rows):
                for c,v in enumerate(row):
                    if v=='1':m[oy+1+top+r,ox+x+c]=1
            x+=w+gaps[k]
        g=m*1+(binary_dilation(m,np.ones((3,3)))&~m)*4
        n=len({g[r_*8:r_*8+8,c*8:c*8+8].tobytes() for r_ in(0,1) for c in range(32)}-{bytes(64*8)})
        return n,g,x-gaps[-1]
    best=None
    for oy_ in ([int(os.environ['SOY'])] if 'SOY' in os.environ else [4]):
     for trial in range(1500):                              # espacamento 1 ou 2 px entre letras (o 1o teste e o padrao: tudo 1) p/ repetir mais tiles
        gaps=np.ones(len(t),int) if trial==0 else 1+(rr.random(len(t))<0.3)
        W=build(gaps,0,oy_)[2]
        for ox in range((256-W)//2-4,(256-W)//2+5):
            n,g,_=build(gaps,ox,oy_)
            if best is None or n<best[0]:best=(n,g.tolist())
    g=best[1];print('subtitulo tiles',best[0])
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
def movec(rows,dr,pal,cmap,shifts,dry=False):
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
    if dry:return len({tuple(cmap.get(int(v),cmap.get(1,1)) for v in out[k*8:k*8+8,c*8:c*8+8].flatten()) for k in range(len(rows)) for c in range(32)}-{(0,)*64})
    for k,r_ in enumerate(rows):
        for c in range(32):
            p=tuple(cmap.get(int(v),cmap.get(1,1)) for v in out[k*8:k*8+8,c*8:c*8+8].flatten())
            if not any(p):jm[(r_+dr)*32+c]=BLANK;continue
            if p not in GOT:
                if not pool:raise SystemExit('faltam tiles copyright')
                n=pool.pop(0);GOT[p]=n;js[n*32:n*32+32]=enc(p)
            jm[(r_+dr)*32+c]=(pal<<10)|GOT[p]
PSIDS=[jm[r_*32+c] for r_ in(28,29) for c in range(32) if jm[r_*32+c]&0x3ff]

TW=122                                                   # largura alvo do texto da placa (a placa tem ~150 uteis; sobra folga nas laterais)
def banner():
    """placa 'SPECIAL EDITION': usa a placa do JP (marmore cinza + base dourada) sem o kanji (preenchida por amostragem de textura) e desenha o texto
    traduzido (do titulo v2) esticado na vertical (~1.6x) para ter a altura do kanji"""
    from scipy.ndimage import binary_dilation
    def fill(seed):
        P=JBI.copy();rng=np.random.default_rng(seed)
        kan=np.zeros(P.shape,bool);kan[9:31,80:190]=P[9:31,80:190]>=10
        M=binary_dilation(kan,iterations=1);M[:,:80]=False;M[:,190:]=False
        known=~M;known[:9]=False;known[31:]=False
        src=[(y,x) for y in range(12,28) for x in range(58,198) if not M[y-3:y+4,x-3:x+4].any()]
        sy_,sx_=np.array([a for a,_ in src]),np.array([b for _,b in src])
        todo=list(zip(*np.where(M)))
        while todo:
            # pixel com mais vizinhos conhecidos primeiro
            sc=[known[y-3:y+4,x-3:x+4].sum() for y,x in todo];k=int(np.argmax(sc));y,x=todo.pop(k)
            w=P[y-3:y+4,x-3:x+4];kn=known[y-3:y+4,x-3:x+4]
            best=None
            idx=rng.choice(len(src),min(len(src),1500),replace=False)
            cost=np.empty(len(idx))
            for j,t in enumerate(idx):
                yy,xx=src[t];cost[j]=((P[yy-3:yy+4,xx-3:xx+4]!=w)&kn).sum()
            yy,xx=src[idx[int(cost.argmin())]];P[y,x]=P[yy,xx];known[y,x]=True
        return P
    # texto v2 (rows 12-15 -> y 0..31), esticado
    V=np.zeros((32,256),int)
    for k,r_ in enumerate(range(12,16)):
        for c in range(32):
            e=nm[r_*32+c];i=e&0x3ff
            if i:
                t=np.array(px(ns,i)).reshape(8,8)
                if e&0x4000:t=t[:,::-1]
                if e&0x8000:t=t[::-1]
                V[k*8:k*8+8,c*8:c*8+8]=t
    tm=np.isin(V,(1,11,12,13,15));tm[:4]=False;tm[19:]=False;tm[:,:56]=False;tm[:,201:]=False   # corpo das letras (sem a sombra do v2)
    if SERIF:
        from PIL import Image as _I,ImageDraw as _D,ImageFont as _F
        txt='SPECIAL EDITION' if lang=='enUS' else 'EDIÇÃO ESPECIAL';thr=float('0.'+sys.argv[5][5:]) if len(sys.argv[5])>5 else 0.45
        F_=_F.truetype('/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf',200)
        eb=F_.getbbox('E',anchor='ls');Hc=eb[3]-eb[1];bx=F_.getbbox(txt,anchor='ls');Wt=bx[2]-bx[0]
        big=_I.new('L',(Wt+40,Hc*3),0);_D.Draw(big).text((20-bx[0],Hc*2),txt,font=F_,fill=255,anchor='ls')
        k=Hc/14;top=Hc*2-Hc-6*k;sm=big.crop((0,int(round(top)),Wt+40,int(round(top+24*k)))).resize((TW,24),_I.BOX)
        tm=np.zeros((32,256),bool);x0_=(256-TW)//2;tm[0:24,x0_:x0_+TW]=np.array(sm)>=thr*255
    tm0=tm.copy()
    if V27:tm0=np.isin(V,(1,2,11,12,13,15));tm0[:4]=False;tm0[19:]=False;tm0[:,:56]=False;tm0[:,201:]=False
    cols=tm.any(0);runs=[];st0=None                       # estreita as letras na horizontal p/ sobrar folga nas laterais da placa (como o kanji do JP)
    for x in range(257):
        if x<256 and cols[x] and st0 is None:st0=x
        if (x==256 or not cols[x]) and st0 is not None:runs.append((st0,x-1));st0=None
    W0=runs[-1][1]-runs[0][0]+1;SC=min(1.0,TW/W0);pos=[];x_=0;tn=np.zeros_like(tm)
    for i,(a,b2) in enumerate(runs):
        w=b2-a+1;nw=max(3,round(w*SC));g=0 if i==0 else runs[i][0]-runs[i-1][1]-1;x_+=0 if i==0 else (max(2,round(g*SC)) if g>=7 else max(1,g))
        src=[a+min(w-1,int((j+0.5)*w/nw)) for j in range(nw)]
        for j,sx in enumerate(src):tn[:,(x_+j)]=tm[:,sx]
        x_+=nw
    sh=round(127.5-(x_-1)/2);tn=np.roll(tn,sh,1);tm=tn;print('largura do texto',x_,'de',W0)
    ys=np.where(tm.any(1))[0];ya,yb=ys.min(),ys.max();cnt=tm.sum(1);cr=np.where(cnt>=0.45*cnt.max())[0];ca,cb=cr.min(),cr.max()
    CT,CB=13,26                                          # layout unico (enUS igual ao ptBR): til em y10-12, maiusculas y13-26, cedilha y27-28, tudo dentro da placa cinza (y10-29)
    Fc=(CB-CT+1)/(cb-ca+1)
    GRAD=[12,12,12,13,13,13,14,14,14,12,10,10,10,11,12,12,13,14]   # degrade do kanji do JP: dourado claro->branco, depois dourado escuro->branco
    def draw(P0,dx=0):
        P=P0.copy();B=np.zeros(P.shape,bool);tmx=np.roll(tm,dx,1)
        def put(yy,sy,gi):
            for x in np.where(tmx[sy])[0]:P[yy,x]=GRAD[gi];B[yy,x]=1
        for yy in range(CT,CB+1):put(yy,min(cb,ca+int((yy-CT)/Fc)),int((yy-CT)*17/(CB-CT)))
        for k in range(1,min(3,ca-ya+1)):put(CT-k,ca-k,0)                      # acento acima (ate 3 linhas, sem esticar)
        for k in range(1,min(3,yb-cb+1)):put(CB+k,cb+k,17)                      # cedilha abaixo (ate 2 linhas)
        for y,x in ([] if (FINO or SERIF) else zip(*np.where(B.copy()))):             # engrossa 1 px para a esquerda em todas as hastes (letras finas demais perto do kanji)
            if x>0 and not B[y,x-1]:P[y,x-1]=P[y,x]
        B=B|np.roll(B,-1,1)
        for y,x in zip(*np.where(B)):                    # contorno preto em cima e a direita, como no JP
            for dy,dx in((-1,0),(0,1),(-1,1)):
                if y+dy>=10 and not B[y+dy,x+dx]:P[y+dy,x+dx]=15
        st=B[26:29].any(0)                               # brilho branco na base dourada sob os tracos (como o kanji do JP)
        for x in np.where(st)[0]:
            if P[31,x] in(11,12):P[31,x]=14
            if P[32,x] in(11,12):P[32,x]=13
        for x in np.where(st)[0]:
            for d,v in((-1,13),(1,13),(-2,12),(2,12)):
                if 0<=x+d<256 and not st[x+d] and P[31,x+d]==11:P[31,x+d]=v
        return P
    nt=lambda Q:len({tuple(int(v) for v in Q[(r_-12)*8:(r_-12)*8+8,c*8:c*8+8].flatten()) for (r_,c) in BCELLS})
    if V27:
        tmask=tm0|np.isin(V,(15,))&False;ys0=np.where(tm0.any(1))[0];DY=round(19.5-(ys0.min()+ys0.max())/2)
        RM={1:14,2:15,11:12,12:13,13:10,15:11}   # indices do v2 -> cores do JP (medidas no v2.7: branco, sombra preta, creme, ouro...)
        LC=(tm0&(V!=2)).any(0);RUNS=[];st_=None                      # colunas de cada letra (p/ ajuste fino de 1 px por letra)
        for x_ in range(257):
            if x_<256 and LC[x_] and st_ is None:st_=x_
            if (x_==256 or not LC[x_]) and st_ is not None:RUNS.append((st_,x_-1));st_=None
        RUNSH={}
        def draw(P0,dx=0,dd=0,rs=None):
            DYe=DY+dd;P=P0.copy();B=np.zeros(P.shape,bool)
            sx=np.zeros(256,int)
            for (a_,b_),r_ in zip(RUNS,rs if rs is not None else [0]*len(RUNS)):sx[a_:b_+1]=r_
            for y,x in zip(*np.where(tm0&(V!=2))):                 # letras (sem a sombra do v2, que ia para baixo/direita)
                xx=x+dx+sx[x]
                if 0<=xx<256 and 0<=y+DYe<32:P[y+DYe,xx]=RM[V[y,x]];B[y+DYe,xx]=1
            for y,x in zip(*np.where(B.copy())):                 # sombra preta em cima e a direita, como no JP
                for dy_,dx_ in SHO:
                    if y+dy_>=10 and x+dx_<256 and not B[y+dy_,x+dx_]:P[y+dy_,x+dx_]=15
            cnt0=tm0.sum(1);cr0=np.where(cnt0>=0.45*cnt0.max())[0];bt=cr0.max()+DYe      # linha de base das maiusculas
            st=B[bt-2:bt+1].any(0)                           # brilho branco na base dourada sob os tracos (como o kanji do JP)
            for x in np.where(st)[0]:
                if P[31,x] in(11,12):P[31,x]=14
                if P[32,x] in(11,12):P[32,x]=13
            for x in np.where(st)[0]:
                for d,v in((-1,13),(1,13),(-2,12),(2,12)):
                    if 0<=x+d<256 and not st[x+d] and P[31,x+d]==11:P[31,x+d]=v
            return P
        tm=tm0
    F0=fill(0);xs_=np.where((tm&(V!=2) if V27 else tm).any(0))[0];base=round(127.5-(xs_.min()+xs_.max())/2);cand=[draw(F0,d,e) for d in range(base-DXR,base+DXR+1) for e in (tuple(range(-DDR,DDR+1)) if V27 else (0,))] if V27 else [draw(F0,d) for d in range(base-2,base+3)];P=min(cand,key=nt);print('banner tiles',nt(P))
    if V27 and KERN:                                  # ajuste fino de 1 px por letra (busca aleatoria) p/ repetir mais tiles
        rg=np.random.default_rng(11);bd=(d0:=min(((nt(draw(F0,d,e)),d,e) for d in range(base-DXR,base+DXR+1) for e in range(-DDR,DDR+1))))
        best=(bd[0],bd[1],bd[2],[0]*len(RUNS))
        for _ in range(KT):
            rs=[int(v) for v in rg.integers(-KR,KR+1,len(RUNS))]
            ok=all(RUNS[i+1][0]+rs[i+1]-(RUNS[i][1]+rs[i])>=2 for i in range(len(RUNS)-1))
            if not ok:continue
            d=int(rg.integers(base-DXR,base+DXR+1));e=int(rg.integers(-DDR,DDR+1));n=nt(draw(F0,d,e,rs))
            if n<best[0]:best=(n,d,e,rs)
        P=draw(F0,best[1],best[2],best[3]);print('banner tiles apos ajuste por letra',best[0])
    if lang=='ptBR' and not (FINO or SERIF or V27):                      # retoques do Daniel (v2.19): base mais clara e pixels de acento; chave 'x,y' da tela -> indice (None = cinza escuro da placa, idx de F0[11,102])
        import json,os
        for k,v in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'fixt_ptbr.json'))).items():
            x,y=map(int,k.split(','));P[y-96,x]=F0[11,102] if v is None else v
    print('placa: tiles por deslocamento',[nt(q) for q in cand])
    for (r_,c) in BCELLS:
        a=P[(r_-12)*8:(r_-12)*8+8,c*8:c*8+8];k=tuple(int(v) for v in a.flatten())
        if not any(k):jm[r_*32+c]=BLANK;continue
        if k not in GOT:
            if not pool:raise SystemExit('faltam tiles placa')
            n=pool.pop(0);GOT[k]=n;js[n*32:n*32+32]=enc(list(k))
        jm[r_*32+c]=GOT[k]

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
    for g_ in G.values():                                   # pixel solto vindo da letra vizinha no recorte (A pegava 1 px do R): apaga pixels sem vizinhos
        p_=np.pad(g_,1);n_=sum(np.roll(np.roll(p_,dy,0),dx,1) for dy in(-1,0,1) for dx in(-1,0,1) if dy or dx)[1:-1,1:-1]
        g_[g_&(n_==0)]=False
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
    rr=np.random.default_rng(5);IWb=best[6]
    for IW in (9,8,7):                                  # kerning aleatorio (gap 1 ou 2 entre letras) p/ repetir mais tiles
        G['I']=I_();G['O']=O_();G['N']=N_()
        for _ in range(8000):
            gv=rr.integers(1,3,14);spn=int(rr.choice((8,10,12)));cols=[];w=0;j=0
            for ch in 'PRESSIONE START':
                if ch==' ':w+=spn;continue
                cols.append((w,G[ch]));w+=G[ch].shape[1]+int(gv[j]);j+=1
            w-=int(gv[-1]);x0=(256-w)//2+int(rr.integers(-3,5));im2=np.zeros((16,256),int)
            for x,g in cols:
                for yy in range(H):
                    for xx in range(g.shape[1]):
                        if g[yy,xx]:im2[yy,x0+x+xx]=yv
            T=set()
            for r_ in (0,1):
                for c in range(32):
                    a=im2[r_*8:r_*8+8,c*8:c*8+8]
                    if a.any():T.add(tuple(a.flatten()))
            if len(T)<best[0]:best=(len(T),0,0,0,im2,0,IW)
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
S1=lambda d:movec(range(21,25),1,1,COPY,[(0,d),(19,0)],True)
print("copyright L1: tiles por deslocamento",{d:S1(d) for d in (-1,0,1,2,3)})
subtitle();banner();movec(range(21,25),1,1,COPY,[(0,min((-1,0,1,2,3),key=lambda d:movec(range(21,25),1,1,COPY,[(0,d),(19,0)],True))),(19,0)]);print('spare antes da versao',len(pool))
if lang=='ptBR':pressione()
if len(pool)>=6:                                             # credito em fonte 3x5, centralizado; tiles repetidos sao reaproveitados
    import json;F=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'font3x5.json')))
    F['I']=['1']*5;F['-']=['00','00','11','00','00']                     # I de 1 px e hifen de 2 px (fonte proporcional) p/ economizar tiles
    ADV=lambda ch:2 if ch==' ' else len(F[ch][0])+1
    XS=lambda T:[sum(ADV(c) for c in T[:i]) for i in range(len(T))]
    TWF=lambda T:sum(ADV(c) for c in T)-1
    T=('EN-US' if lang=='enUS' else 'PT-BR')+' MAIONI-2026 STONEBOAT-2017-2025';TW_=TWF(T)
    def credit(T,TW_,two=True):
        HH=16 if two else 8;G0=5 if two else 1
        best=None
        for sx in range(-3,4):                           # desloca 0-3 px p/ achar o alinhamento com menos tiles unicos (centro continua em 128+-3)
            NT=(TW_+2+7)//8
            while True:
                c0=(32-NT)//2;ox=round(128-TW_/2)-c0*8+sx
                if ox>=1 and ox+TW_+1<=NT*8:break
                NT+=1
            bm=[[0]*(NT*8) for _ in range(HH)]            # 2 linhas de tiles (y 208-223): caixa de 7 px em y 212-218, centrada entre o NAMCO e o fim da tela
            for i,ch in enumerate(T):
                if ch==' ':continue
                for y,row in enumerate(F[ch]):
                    for x,v in enumerate(row):
                        if v=='1':bm[G0+y][ox+XS(T)[i]+x]=1
            full=[[1 if bm[y][x] else 0 for x in range(NT*8)] for y in range(HH)]
            for y in range(HH):
                for x in range(NT*8):
                    if not bm[y][x] and any(0<=y+dy<HH and 0<=x+dx<NT*8 and bm[y+dy][x+dx] for dx in(-1,0,1) for dy in(-1,0,1)):full[y][x]=4
            tl=[tuple(full[r_*8+y][t*8+x] for y in range(8) for x in range(8)) for r_ in range(HH//8) for t in range(NT)]
            u=len(set(tl)-{(0,)*64})
            if best is None or u<best[0]:best=(u,c0,tl,NT)
        return best
    two=True;full=credit(T,TW_)
    if full[0]>len(pool) and lang=='ptBR':                          # 2 linhas igual ao enUS: tenta sem o prefixo PT-BR antes de cair p/ 1 linha
        T2='MAIONI-2026 STONEBOAT-2017-2025';f2=credit(T2,TWF(T2))
        if f2[0]<=len(pool):T,TW_,full=T2,TWF(T2),f2
    if full[0]>len(pool):two=False;full=credit(T,TW_,False)       # sem tiles p/ 2 linhas: 1 linha (mais baixa)
    print('credito completo precisa',full[0],'pool',len(pool))
    if lang=='ptBR' and full[0]>len(pool):                          # sem tiles p/ o prefixo: tenta so os nomes e anos
        T2='MAIONI-2026 STONEBOAT-2017-2025';f2=credit(T2,TWF(T2),False)
        if f2[0]<=len(pool):T,TW_,full=T2,TWF(T2),f2
        else:
            for T2 in ('MAIONI-2026 STONEBOAT-17-25','MAIONI-2026 STONEBOAT'):
                f2=credit(T2,TWF(T2),False)
                if f2[0]<=len(pool):T,TW_,full=T2,TWF(T2),f2;break
    for sfx in (' MAIONI-2026 STONEBOAT',' MAIONI-2026',' MAIONI'):         # encurta o credito ate caber nos tiles livres
        if full[0]<=len(pool):break
        T=T.split(' ')[0]+sfx;TW_=TWF(T);full=credit(T,TW_,False)
    u,c0,tl,NT=full;ids={}
    for k_,k in enumerate(tl):
        r_,t=divmod(k_,NT)
        if not any(k):continue
        if k not in ids:n=pool.pop(0);ids[k]=n;js[n*32:n*32+32]=enc(list(k))
        jm[((26 if two else 27)+r_)*32+c0+t]=0x400|ids[k]
    print('credito',T,'tiles unicos',u)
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
