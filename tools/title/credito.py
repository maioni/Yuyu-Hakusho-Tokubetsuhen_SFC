"""credito.py rom_jp.sfc rom.sfc saida.sfc "TEXTO"

Troca só a linha de crédito do título (linhas de tiles 26-27) numa ROM já montada por orig_logo.py.
Usa as peças do crédito antigo e as livres; para com erro se o texto não couber."""
import sys,os,json,struct
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import lzp
BASE=0x318140
def aplica(jp,r,T):
    n=r.index(b'\x5C\x2B\xD1\x80',BASE,BASE+0x80)+4-BASE;S=BASE+n;M=S+0x4000
    jm=list(struct.unpack('<1024H',r[M:M+0x800]));org=struct.unpack('<1024H',lzp.dec(jp[0x71E37:0x73E37]))
    ids=lambda m,R:{m[y*32+x]&0x3ff for y in R for x in range(32)}-{0}
    usa=set(ids(org,(1,2,13,14,15,16,22,23,24,25)))|set(range(468,512))|ids(jm,(26,27))
    livre=sorted(usa-ids(jm,[y for y in range(32) if y not in(26,27)]))
    F=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'font3x5.json')));F['I']=['1']*5;F['-']=['00','00','11','00','00']
    adv=lambda c:2 if c==' ' else len(F[c][0])+1;W=sum(map(adv,T))-1;best=None
    for sx in range(-3,4):
        x=round(128-W/2)+sx;P=set()
        for c in T:
            if c!=' ': P|={(x+i,213+y) for y,l in enumerate(F[c]) for i,v in enumerate(l) if v=='1'}
            x+=adv(c)
        borda={(a+i,b+j) for a,b in P for i in(-1,0,1) for j in(-1,0,1)}-P
        t={(y,c):tuple(1 if (c*8+i,y*8+j) in P else 4 if (c*8+i,y*8+j) in borda else 0 for j in range(8) for i in range(8)) for y in(26,27) for c in range(32)}
        t={k:v for k,v in t.items() if any(v)};u=len(set(t.values()))
        if best is None or u<best[0]: best=(u,t)
    u,t=best;print(repr(T),'peças',u,'disponíveis',len(livre))
    if u>len(livre): raise SystemExit('não cabe')
    for y in(26,27):
        for c in range(32): jm[y*32+c]=0x400
    dic={}
    for k,v in t.items():
        if v not in dic:
            i=dic[v]=livre.pop(0);b=bytearray(32)
            for j in range(8):
                for q in range(8):
                    for pl,o in enumerate((2*j,2*j+1,16+2*j,17+2*j)): b[o]|=(v[j*8+q]>>pl&1)<<(7-q)
            r[S+i*32:S+i*32+32]=b
        jm[k[0]*32+k[1]]=0x400|dic[v]
    r[M:M+0x800]=struct.pack('<1024H',*jm);return r
if __name__=='__main__':
    open(sys.argv[3],'wb').write(aplica(open(sys.argv[1],'rb').read(),bytearray(open(sys.argv[2],'rb').read()),sys.argv[4]))
