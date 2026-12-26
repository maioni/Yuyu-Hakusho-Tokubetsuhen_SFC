"""Nomes das barras de batalha na camada BG3 (a das barras coloridas), por cima do painel original.
Tira a faixa de texto da linha de baixo (glued_labels.py) e devolve o ornamento japonês.
uso: letras94.py rom_jp.sfc rom.sfc saida.sfc ptBR|enUS   (antes de msu94.py / msu94_hq.py)
"""
import sys
S35={'H':["#.#","#.#","###","#.#","#.#"],'P':["##.","#.#","##.","#..","#.."],'T':["###",".#.",".#.",".#.",".#."],
 'E':["###","#..","##.","#..","###"],'C':[".##","#..","#..","#..",".##"],'I':["###",".#.",".#.",".#.","###"],
 'A':[".#.","#.#","###","#.#","#.#"],'N':["##.","#.#","#.#","#.#","#.#"],'S':[".##","#..",".#.","..#","##."],
 'O':["###","#.#","#.#","#.#","###"],'R':["##.","#.#","##.","#.#","#.#"],'K':["#.#","#.#","##.","#.#","#.#"],
 'L':["#..","#..","#..","#..","###"],'G':[".##","#..","#.#","#.#",".##"],'U':["#.#","#.#","#.#","#.#","###"],
 'B':["##.","#.#","##.","#.#","##."],'M':["#...#","##.##","#.#.#","#...#","#...#"],'Y':["#.#","#.#",".#.",".#.",".#."]}
# letras com 1 pixel a mais (minúsculas na tabela): a palavra enche a largura até ao quadro do kanji
S35.update({'c':[".###","#...","#...","#...",".###"],'a':[".##.","#..#","####","#..#","#..#"],'é':["####","#...","###.","#...","####"],
 'n':["#..#","##.#","#.##","#..#","#..#"],'r':["###.","#..#","###.","#.#.","#..#"],'g':[".###","#...","#.##","#..#",".###"],'i':["#"]*5,
 'e':["####","#...","###.","#...","####"],'q':[".##.","#..#","#..#","#.#.",".#.#"],
 'V':["#.#","#.#","#.#","#.#",".#."],'D':["##.","#.#","#.#","#.#","##."],'F':["###","#..","##.","#..","#.."]})
def desenha(txt,nc,x0):
    """nc tiles de 8x8 em 2 bits: 2 = letra, 1 ou 3 (escolhido depois) = contorno"""
    P=[]
    for c in txt:
        P+=[(x0+i,y+2) for y,r in enumerate(S35[c]) for i,v in enumerate(r) if v=='#']
        if c=='é':P.append((x0+2,1))
        x0+=len(S35[c][0])+1
    px=[[0]*(nc*8) for _ in range(8)]
    for v,D in((3,(-1,0,1)),(2,(0,))):
        for a,b in P:
            for dx in D:
                for dy in D:
                    if 0<=a+dx<nc*8 and 0<=b+dy<8:px[b+dy][a+dx]=v
    assert max(a for a,_ in P)<nc*8,txt
    return px
def tabela(pecas,mapa,livres):
    """pecas: nome -> (texto, n.º de tiles, x inicial, paleta BG3, cor do contorno[, cor da letra]); mapa: (linha, coluna, nomes)"""
    ids={};tab=[];livres=list(livres)
    for n,(txt,nc,x0,pal,cont,*cor) in pecas.items():
        px=desenha(txt,nc,x0);L=[]
        for k in range(nc):
            t=[]
            for y in range(8):
                r=[cont if v==3 else (cor or [2])[0] if v else 0 for v in px[y][k*8:k*8+8]]
                t.append(sum((v&1)<<(7-i) for i,v in enumerate(r))|sum((v>>1)<<(7-i) for i,v in enumerate(r))<<8)
            i=livres.pop(0);tab.append((0x1000+i*8,t));L.append(0x2000|pal<<10|i)
        ids[n]=L
    for l,c,ns in mapa:tab.append((0x3C00+l*32+c,[v for n in ns for v in ids[n]]))
    return tab
def codigo(tab,base,ender,s1,s2):
    """rotina do NMI + tabelas para o endereço SNES 'ender' (arquivo 'base'); s1/s2 = sombras de $2101/$2107"""
    w=lambda v:v.to_bytes(2,'little');P=0x70;D=P+2*len(tab);IDX='20fe7f'
    t=b''.join(w(a)+w(len(d))+b''.join(map(w,d)) for a,d in tab);pos=[];o=0
    for _,d in tab:pos.append(o);o+=4+2*len(d)
    L=lambda o:(ender+o).to_bytes(3,'little').hex()
    # só na cena parada da luta: quatro itens por quadro, em roda (repõe tudo sozinho)
    item=bytes.fromhex(f"af{IDX} c9{w(len(tab)).hex()} 9003 a90000 48 1a 8f{IDX} 68 0a aa bf{L(P)} aa"   # n.º do item, validado
          f"bf{L(D)} 8d1621 bf{L(D+2)} 5a a8"                                               # endereço, n.º de palavras
          f"bf{L(D+4)} 8d1821 e8 e8 88 d0f4 7a 88")
    item+=b'\xd0'+bytes([(-len(item)-2)&255])
    corpo=bytes.fromhex('a9808d1521 c220 a00400')+item
    t2=bytes.fromhex(f'af{s2:02x}007ec96ed0')+bytes([len(corpo)])
    t1=bytes.fromhex(f'af{s1:02x}007ec961d0')+bytes([len(t2)+len(corpo)])
    code=bytes.fromhex('08c23048da5ae220')+t1+t2+corpo+bytes.fromhex('c2307afa68289c02219c03216b')
    assert len(code)<=P
    return code.ljust(P,b'\xff')+b''.join(map(w,pos))+t
def aplica(jp,r,lang):
    pt=lang=='ptBR'
    for o,n in((0x80E9,5),(0x8208,4),(0x7FCEE,6)):r[o:o+n]=jp[o:o+n]        # desvios da faixa antiga e as 3 cores que ela trocou no painel
    pecas={'vida':('VIDA' if pt else 'LIFE',2,0,1,3),                                   # vermelho
        'g1':('GARRA',3,1,1,3,1) if pt else ('GUTS',2,1,1,3,1),'g2':('GARRA',3,4,1,3,1) if pt else ('GUTS',2,0,1,3,1),   # 闘気 (força do golpe), branco
        'p1':('PRUMO',3,1,3,3) if pt else ('STANCE',4,1,3,3),'p2':('PRUMO',3,2,3,3) if pt else ('STANCE',3,0,3,3),       # azul
        **({'e1':('EnErgia',4,1,2,1)} if pt else {'e1':('ENERGY',4,1,2,1),'e2':('ENERGY',3,0,2,1)})}                     # amarelo
    e2='e2' if 'e2' in pecas else 'e1';f=lambda n,c:c-pecas[n][1]
    mapa=[(1,15,['vida']),(20,1,['g1']),(20,f('g2',31),['g2']),
        (22,1,['p1']),(22,f('p2',31),['p2']),(26,4,['e1']),(26,f(e2,28),[e2])]
    assert r[0x7FCDC:0x7FCE0]==bytes.fromhex('1f7cf706');r[0x7FCDE:0x7FCE0]=(0x0021).to_bytes(2,'little')   # contorno do amarelo (era só o sombreado da estrela)
    assert r[0x7FCD6:0x7FCD8]==(14|27<<5|31<<10).to_bytes(2,'little'),r[0x7FCCC:0x7FCEC].hex(' ')
    r[0x7FCD6:0x7FCD8]=b'\xff\x7f'                                            # branco de GARRA / GUTS (era só o sombreado da estrela vermelha)
    d=codigo(tabela(pecas,mapa,[*range(0x1F0,0x200),*range(0x1E8,0x1F0)]),0x382000,0xF0A000,0x92,0x95)
    assert len(d)<=len(r)-0x382000,len(d);r[0x382000:0x382300]=d.ljust(0x300,b'\xff')            # onde ficava a faixa antiga
    h=0x36803F;assert r[h:h+6]==bytes.fromhex('9c02219c0321');r[h:h+6]=bytes.fromhex('2200a0f0eaea')
    c=sum(r[:0x7FDC])+sum(r[0x7FE0:])+0x1FE&0xFFFF;r[0x7FDC:0x7FE0]=(c^0xFFFF).to_bytes(2,'little')+c.to_bytes(2,'little')
    return len(d)
if __name__=='__main__':
    r=bytearray(open(sys.argv[2],'rb').read());print('letras das barras:',aplica(open(sys.argv[1],'rb').read(),r,sys.argv[4]),'B');open(sys.argv[3],'wb').write(r)
