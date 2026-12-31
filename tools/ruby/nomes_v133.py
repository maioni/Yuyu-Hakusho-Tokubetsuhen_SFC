#!/usr/bin/env python3
"""v13.3: romaji nas falas que começam com o nome do lutador ("yōryokutaka" -> "yōryoku taka"), conferido com os 17 nomes reais;
e "Karasu 「" com espaço na Bomba de Luz / Flash Bomb. Depois do nome o jogo avança mais 6 px (medido na tela).
uso: nomes_v133.py ptBR|enUS rom.sfc [--write-txt]"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import espacos as E

EXTRA = 6; TAG = re.compile(r'<\$..><\$20>$'); FIM = 0x318000

def acha_nomes(lang, f):
    t = open(os.path.join(E.R, lang, 'battle_name_' + ('enUS' if lang == 'enUS' else 'PTBR') + '.txt'), encoding='utf-8').read()
    return sorted({sum(f.W[f.T[k][0]] for k in f.toks(n)) for n in re.findall(r'^([^#/\n<]+)<end>', t.replace('\r', ''), re.M)})

def colunas(f, o, w):                                       # coluna de cada peça quando o nome tem w pixels
    x = 0; prev = -8; out = []
    for t in o:
        if TAG.match(t): out.append((prev >> 3) + 1)
        elif t.startswith('<name'): x += w + EXTRA; prev = x - 8
        elif t[0] != '<' or len(t) == 1: prev = x; x += f.W[f.T[t][0]]
    return out

def custo(a, b, larg, v):                                   # colunas das duas peças, com vão v pedido
    g = b - a - larg; return 1000 if g < 0 else 30 if g < v else (3 if v else 10) * (g - v)

def melhora(f, o, alvo, L):
    P = [t for t in o if TAG.match(t)]; lg = [f.larg(int(t[2:4], 16)) for t in P]; texto = [t for t in o if not TAG.match(t)]
    ini = next(i for i, t in enumerate(texto) if t.startswith('<name')); pos = range(ini + 2, len(texto) - 1)
    col = {k: [colunas(f, texto[:k] + ['<$00><$20>'], w)[0] for w in L] for k in pos}; at = [colunas(f, o, w) for w in L]
    soma = lambda C: sum(custo(c[q], c[q + 1], lg[q], alvo[q]) for c in C for q in range(len(P) - 1))
    antes = [sum(1 for t in o[:o.index(p)] if not TAG.match(t)) for p in P]
    best = {k: (.1 * abs(k - antes[0]), [k]) for k in pos}
    for q in range(1, len(P)):
        best = {k: min((best[j][0] + sum(custo(a, b, lg[q - 1], alvo[q - 1]) for a, b in zip(col[j], col[k])) + .1 * abs(k - antes[q]), best[j][1] + [k])
                       for j in best if j < k) for k in pos if any(j < k for j in best)}
    c, ks = min(best.values())
    if c >= soma(at) or not any(alvo) and soma(at) == 0: return None, soma(at), c
    for k, p in reversed(list(zip(ks, P))): texto.insert(k, p)
    return texto, soma(at), c

def main(lang, romf, grava):
    r = bytearray(open(romf, 'rb').read()); f = E.Fonte(lang, r); L = acha_nomes(lang, f)
    arq = os.path.join(E.R, lang, 'battle_text_' + ('enUS' if lang == 'enUS' else 'PTBR') + '.txt')
    T = open(arq, encoding='utf-8', newline='').read().split('\n'); limpo = lambda l: l.rstrip('\r'); cods = lambda o: tuple(p[1] for p in f.pecas(o))
    A = {cods(f.toks(limpo(T[n - 1]))): [int(c) for c in v] for n, v in E.ALVO[lang].items()}
    for n, l in enumerate(T):
        l = limpo(l)
        if l.startswith('//') or '<$20>' not in l or '<name' not in l or l.index('<name') > l.index('<$20>'): continue
        o = f.toks(l); alvo = A.get(cods(o))
        if alvo is None or len(alvo) != sum(1 for t in o if TAG.match(t)) - 1: continue
        novo, a, b = melhora(f, o, alvo, L)
        if not novo: continue
        novo = ''.join(novo); v, w = f.bytes(l), f.bytes(novo); assert len(v) == len(w) and r.count(v, 0x310000) == 1, l
        i = r.find(v, 0x310000); r[i:i + len(v)] = w; T[n] = T[n].replace(l, novo); print(lang, n + 1, a, '->', round(b, 1), re.sub('<[^>]*>', '', l))
    # Flash Bomb: o texto cresce 2 bytes, então vai para o fim da área de falas e o ponteiro muda
    n = next(i for i, l in enumerate(T) if '<$F4>' in l and l.startswith('Karas')); l = limpo(T[n]); o = f.toks(l); alvo = f.vaos(o)
    t = re.sub(r'<\$..><\$20>', '', l).replace('Karasu「', 'Karasu 「'); P = ['<$F4><$20>', '<$F5><$20>', '<$F6><$20>']; larg = [f.larg(int(p[2:4], 16)) for p in P]
    tk = f.toks(t); col = {}; x = 0; prev = -8
    for k, q in enumerate(tk[:-1]): col.setdefault((prev >> 3) + 1, k); prev = x; x += f.W[f.T[q][0]]
    rel = [0, larg[0] + alvo[0], larg[0] + alvo[0] + larg[1] + alvo[1]]
    b = min((b for b in range(32) if all(b + q in col for q in rel)), key=lambda b: abs(b - 6))                       # "Trace Eye" também começa na coluna 6
    for q, p in reversed(list(zip(rel, P))): tk.insert(col[b + q], p)
    novo = ''.join(tk); v = f.bytes(l); w = f.bytes(novo); i = r.find(v, 0x310000); assert i > 0; pt = 0x1D686; assert r[pt:pt + 2] == (i & 0xFFFF).to_bytes(2, 'little')
    d = max(k for k in range(0x313000, FIM) if r[k]) + 17; assert d + len(w) < FIM and not any(r[d - 8:d + len(w) + 8])
    r[d:d + len(w)] = w; r[pt:pt + 2] = (d & 0xFFFF).to_bytes(2, 'little'); T[n] = T[n].replace(l, novo); print(lang, n + 1, novo, 'coluna', b, hex(d))
    open(romf, 'wb').write(r)
    if grava: open(arq, 'w', encoding='utf-8', newline='').write('\n'.join(T))

if __name__ == '__main__': main(sys.argv[1], sys.argv[2], '--write-txt' in sys.argv)
