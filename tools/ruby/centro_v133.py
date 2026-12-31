#!/usr/bin/env python3
"""v13.3: nomes de golpe sem o nome do lutador (33 falas por idioma): texto e romaji no centro da caixa (112 px).
O texto anda de 4 em 4 px (espaços) e o romaji de 8 em 8. O que cresce vai para o fim da área de falas e o ponteiro muda.
uso: centro_v133.py ptBR|enUS rom.sfc [--write-txt]"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import espacos as E

MEIO = 112; TAG = re.compile(r'<\$..><\$20>$')

def monta(f, l):
    o = f.toks(l); assert o[-1] == '<end>' or not ''.join(o[o.index('<end>') + 1:]).strip(), l
    P = [t for t in o if TAG.match(t)]; txt = ''.join(t for t in o if not TAG.match(t) and t != '<end>').strip(); assert '<' not in txt, l
    w = lambda T: sum(f.W[f.T[t][0]] for t in T); T = f.toks(txt); T = [' '] * round((MEIO - w(T) / 2) / 4) + T; meio = w(T) - w(f.toks(txt)) / 2
    if not P: return ''.join(T) + '<end>', meio, None, []
    c = [int(t[2:4], 16) for t in P]; v = f.vaos(o); rel = [0]
    for q, g in zip(c, v): rel.append(rel[-1] + f.larg(q) + g)
    ini, fim = f.tinta(c[0])[0], rel[-1] * 8 + f.tinta(c[-1])[1]; b = round((MEIO - (ini + fim) / 2) / 8); assert b >= 0 and b + rel[-1] + f.larg(c[-1]) <= 28, l
    while True:                                             # espaços no fim, se o romaji for mais largo que o texto
        col = {}; x = 0; prev = -8
        for k, t in enumerate(T + ['<end>']):
            col.setdefault((prev >> 3) + 1, k)
            if t != '<end>': prev = x; x += f.W[f.T[t][0]]
        if max(col) >= b + rel[-1]: break
        T.append(' ')
    assert all(b + r in col for r in rel), (l, col)
    for r, p in reversed(list(zip(rel, P))): T.insert(col[b + r], p)
    n = ''.join(T) + '<end>'; assert f.vaos(f.toks(n)) == v, l
    return n, meio, b * 8 + (ini + fim) / 2, v

def main(lang, romf, grava):
    r = bytearray(open(romf, 'rb').read()); f = E.Fonte(lang, r); mud = novos = 0
    arq = os.path.join(E.R, lang, 'battle_text_' + ('enUS' if lang == 'enUS' else 'PTBR') + '.txt'); T = open(arq, encoding='utf-8', newline='').read().split('\n'); pt = None
    for n, l in enumerate(T):
        l = l.rstrip('\r'); m = re.match(r'#WRITE\(Ptr, \$([0-9A-F]+)\)', l)
        if m: pt = int(m[1], 16); continue
        if l.startswith(('//', '#')) or '<end>' not in l or re.search('[「『]', l) or not re.sub('<[^>]*>', '', l).strip(): continue
        novo, a, b, _ = monta(f, l); assert abs(a - MEIO) <= 2 and (b is None or abs(b - MEIO) <= 4), (l, a, b)
        v = f.bytes(l.rstrip()); w = f.bytes(novo); i = 0x310000 | int.from_bytes(r[pt:pt + 2], 'little'); assert r[i:i + len(v)] == v, (l, hex(i))
        if v == w: continue
        if len(w) > len(v):
            r[i:i + len(v)] = bytes(len(v)); i = max(k for k in range(0x313000, 0x318000) if r[k]) + 17 & ~1; assert i + len(w) < 0x317F00; r[pt:pt + 2] = (i & 0xFFFF).to_bytes(2, 'little'); novos += 1
        r[i:i + len(w)] = w; T[n] = T[n].replace(l, novo); mud += 1
    open(romf, 'wb').write(r); print(lang, 'centradas:', mud, 'mudaram de lugar:', novos)
    if grava: open(arq, 'w', encoding='utf-8', newline='').write('\n'.join(T))

if __name__ == '__main__': main(sys.argv[1], sys.argv[2], '--write-txt' in sys.argv)
