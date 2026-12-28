#!/usr/bin/env python3
"""v12.6: "Hunf" -> "Hmph" (enUS), romaji das auras do Bui (Purotekuto, Batoru), a mina do Karasu
com a leitura do original (Kuesutā Main) e sem o nome errado (enUS).
Roda uma vez, sobre a ROM v12.5 pronta (com ou sem MSU-1). O tamanho das falas não muda.
uso: textos126.py <enUS|ptBR> entrada.sfc saida.sfc [--write-txt]"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import espacos as E

def monta(lang,src,dst,grava):
    rom=bytearray(open(src,'rb').read());f=E.Fonte(lang,rom)
    c=lambda g,i:bytes(rom[0x2010F0+g*32+i*8:][:8])
    B,a,k=c(0x20,0),c(0x20,1),c(0x20,2);t,o=c(0x4D,0),c(0x4D,1);r=c(0x24,0);u=c(0x20,3);e=c(0x45,1);P=c(0xEB,0);K=c(0x06,0);z=c(0x30,2);M=c(0xA6,0);i=c(0x18,1);n=c(0x18,2)
    am=b'\x78'+a[1:];v=bytes(8)                              # a com traço
    # 8 posicoes que nenhuma fala usa
    for g,l in((0x34,(B,a,t,o)),(0x35,(r,u)),(0x36,(P,u,r,o)),(0x69,(t,e,k,u)),(0x6A,(t,o)),(0x43,(K,u,e,z)),(0x6B,(u,t,am,v)),(0x72,(M,a,i,n))):
        rom[0x2010F0+g*32:0x2010F0+g*32+32]=b''.join(l).ljust(32,b'\0')
    assert len(rom)==4194304
    f=E.Fonte(lang,rom)
    arq=os.path.join(E.R,lang,'battle_text_enUS.txt' if lang=='enUS' else 'battle_text_PTBR.txt')
    txt=open(arq,encoding='utf-8',newline='').read().split('\n')
    acha=lambda s:next(l.rstrip('\r') for l in txt if s in l and not l.startswith('//'))
    def troca(velha,texto,pecas,vaos):
        """texto sem romaji; escolhe as letras de modo que as pecas fiquem juntas e centradas"""
        A=f.bytes(velha)
        n=len(texto)-len(texto.lstrip(' '));T=texto
        while len(f.bytes(T+'<end>'))+2*len(pecas)>len(A) and T[0]==' ':T=T[1:]
        toks=f.toks(T+'<end>');col={};x=0;prev=-8;x0=None
        for i,q in enumerate(toks[:-1]):
            col.setdefault((prev>>3)+1,i);prev=x
            if q!=' ' and x0 is None:x0=x
            x+=f.W[f.T[q][0]]
        rel=[0]
        for p,v in zip(pecas,vaos+[0]):rel.append(rel[-1]+f.larg(p)+v)
        larg=rel[-1];rel=rel[:-1]
        op=[b for b in range(32) if all(b+r in col for r in rel)];assert op,(T,rel,sorted(col))
        b=min(op,key=lambda b:abs(b*8+larg*4-(x0+x)/2))
        for r,p in reversed(list(zip(rel,pecas))):toks.insert(col[b+r],f'<${p:02X}><$20>')
        nova=''.join(toks);N=f.bytes(nova);assert len(N)<=len(A),(len(N),len(A));N=N.ljust(len(A),N[-1:])
        q=rom.count(A,0x310000);assert q,velha
        rom[0x310000:]=rom[0x310000:].replace(A,N);
        for i,l in enumerate(txt):
            if l.rstrip('\r')==velha:txt[i]=nova+l[len(velha):]
        print(lang,q,velha.strip(),'->',nova.strip())
    sem=lambda l:re.sub(r'<[^>]*>','',l)
    for s,p in(('<$7E><$20>Battl' if lang=='enUS' else '<$7E><$20>Aura',[0x34,0x35]),('<$86><$20>Guard' if lang=='enUS' else '<$86><$20> Aura',[0x36,0x69,0x6A])):
        l=acha(s);troca(l,sem(l),p,[0]*(len(p)-1))
    l=acha('<$D5><$20>   Rul' if lang=='enUS' else '<$D5><$20>Mina');troca(l,sem(l).rstrip(' '),[0x43,0x6B,0x72],[0,1])
    if lang=='enUS':
        l=acha('<$D5><$20>Ruler');troca(l,'『Ruler Mine clung on!!』',[0x43,0x6B,0x72],[0,1])
        for w in('Bui','Toguro'):
            l=acha(w+' 「Hunf!');troca(l,l.replace('Hunf','Hmph').replace('<end>',''),[],[])
    rom[0x7FDC:0x7FE0]=bytes.fromhex('ffff0000');s=sum(rom)&0xFFFF
    rom[0x7FDC:0x7FE0]=(s^0xFFFF).to_bytes(2,'little')+s.to_bytes(2,'little');open(dst,'wb').write(rom)
    if grava:open(arq,'w',encoding='utf-8',newline='').write('\n'.join(txt))
if __name__=='__main__':monta(*sys.argv[1:4],'--write-txt' in sys.argv)
