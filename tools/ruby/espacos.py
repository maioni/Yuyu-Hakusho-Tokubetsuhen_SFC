#!/usr/bin/env python3
"""Romaji sobre as falas: junta as sílabas de cada palavra ("Tra ceEye" -> "Trace Eye") e separa as palavras vizinhas.
Cada peça cai na coluna de 8 px seguinte à do começo da letra anterior, ou na 0 se a fala começa por ela (main-vwf.asm, $20). ALVO diz, vão a
vão, se ali é fim de palavra (1) ou não (0); a ferramenta escolhe as letras que dão essas colunas com o menor deslocamento.
O tamanho da fala não muda, por isso o texto é trocado no lugar, no .txt e na ROM.
uso: espacos.py <enUS|ptBR> rom.sfc [--write | --write-txt]    (sem isso só lista)"""
import os
import re
import sys

R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
# linha do .txt -> vãos. Falas com as mesmas peças seguem a mesma regra.
COMUM = {62: '0', 134: '0', 152: '1', 170: '0', 212: '0', 218: '0', 248: '0', 260: '1', 74: '0010', 86: '01', 98: '10', 104: '010', 110: '0', 116: '000', 128: '0', 140: '10', 146: '010', 164: '0', 176: '001',
         194: '00', 224: '010', 230: '010', 242: '01', 254: '01', 278: '11', 290: '1', 302: '0', 314: '001', 326: '0', 356: '11',
         380: '0100', 386: '10', 392: '010010', 404: '0101', 410: '010', 422: '01', 446: '0', 452: '011', 482: '101', 554: '1',
         566: '10', 590: '1100', 668: '10', 686: '00', 692: '00', 740: '010', 752: '0101', 758: '0110', 764: '0100', 770: '0100',
         776: '01', 794: '10', 800: '10100', 812: '00'}
ALVO = {
    'ptBR': {**COMUM, 50: '00', 266: '0', 92: '001', 825: '0100', 836: '0100', 842: '0100', 848: '0100', 896: '10', 902: '0010', 908: '0010',
             914: '010', 962: '0010', 992: '01', 998: '010', 1016: '01', 1124: '0', 1148: '0', 1154: '1', 1202: '0', 1238: '010',
             1244: '010', 1250: '010', 1262: '0', 1346: '01101', 1352: '01', 1442: '0010', 1526: '1', 1587: '0110', 1593: '0100',
             1599: '0110', 1605: '0100', 1611: '11', 1623: '10', 1647: '1100', 1659: '0', 1665: '1100', 1677: '0010', 1695: '10010'},
    'enUS': {**COMUM, 50: '00', 92: '001', 266: '0', 827: '0100', 838: '0100', 844: '0100', 850: '0100', 898: '10', 904: '0010', 910: '0010',
             916: '010', 964: '0010', 994: '01', 1000: '010', 1018: '01', 1126: '0', 1150: '0', 1156: '1', 1204: '0', 1240: '010',
             1246: '010', 1252: '010', 1264: '0', 1348: '01101', 1354: '01', 1426: '11', 1444: '0010', 1510: '1', 1588: '0110',
             1594: '0100', 1600: '0110', 1606: '0100', 1612: '11', 1624: '10', 1648: '1100', 1660: '0', 1666: '1100', 1678: '0010',
             1696: '10010'}}


class Fonte:
    def __init__(s, lang, rom):
        s.W = list(rom[0x201000:0x201000 + 240]) + [4, 4] + [8] * 14
        s.F = rom[0x2010F0:0x2010F0 + 256 * 32]
        s.T = {}
        for l in open(os.path.join(R, lang, 'Yuyu_PTBR.tbl'), encoding='utf-8').read().split('\n'):
            k, _, v = l.rstrip('\r').partition('=')
            if v and len(k) in (2, 4) and not l.startswith('/'):
                s.T[v] = bytes.fromhex(k.ljust(4, '0'))
        s.n = max(map(len, s.T))
        s.W[s.T['『'][0]] = 7                                # medido na tela

    def toks(s, l):
        o, i = [], 0
        while i < len(l):
            if l[i] == '<':
                m = re.match(r'<\$[0-9A-F]{2}><\$20>|<[^>]*>', l[i:])
                o.append(m.group()); i += m.end(); continue
            t = next(l[i:i + n] for n in range(s.n, 0, -1) if l[i:i + n] in s.T)
            o.append(t); i += len(t)
        return o

    def tinta(s, c):
        x = [t * 8 + b for t in range(4) for b in range(8) if any(s.F[c * 32 + t * 8 + r] >> (7 - b) & 1 for r in range(8))]
        return (x[0], x[-1] + 1) if x else (0, 1)

    def pecas(s, o):
        """[(posição no texto, código, coluna em px)]"""
        x = 0; prev = -8; out = []
        for k, t in enumerate(o):
            if re.fullmatch(r'<\$..><\$20>', t):
                out.append((k, int(t[2:4], 16), ((prev >> 3) + 1) * 8))
            elif t[0] != '<' or len(t) == 1:
                prev = x; x += s.W[s.T[t][0]]
        return out

    def larg(s, c):
        return (s.tinta(c)[1] + 7) // 8

    def vaos(s, o):
        P = s.pecas(o)
        return [(b[2] - a[2]) // 8 - s.larg(a[1]) for a, b in zip(P, P[1:])]

    def bytes(s, l):
        return b''.join(bytes.fromhex(t[2:4] + ('20' if len(t) > 5 else '')) if t.startswith('<$') else s.T[t] for t in s.toks(l))


def ajusta_nome(f, o, alvo):
    """Fala com o nome do lutador antes do romaji: o começo muda com o nome, e o vão entre duas peças pode variar 8 px.
    Escolhe as letras que dão o vão certo no maior número das 8 fases possíveis, e nunca sobreposição."""
    P = f.pecas(o); eh = lambda t: re.fullmatch(r'<\$..><\$20>', t)
    texto = [t for t in o if not eh(t)]; ini = next(i for i, t in enumerate(texto) if t.startswith('<name'))
    x = 0; ant = []                                         # (índice em texto, x da letra anterior), depois do nome
    for k in range(ini + 1, len(texto)):
        if texto[k] == '<end>':
            break
        if k > ini + 1:
            ant.append((k, prev))
        prev = x; x += f.W[f.T[texto[k]][0]]

    def custo(a, b, larg, v):
        c = 0
        for fase in range(8):
            g = (fase + b >> 3) - (fase + a >> 3) - larg - int(v)
            c += 1000 if g + int(v) < 0 else 30 if g < 0 else 10 * g * g
        return c
    antes = lambda k: sum(1 for t in o[:k] if not eh(t))
    best = {i: (abs(k - antes(P[0][0])), [k]) for i, (k, _) in enumerate(ant)}
    for q, v in enumerate(alvo):
        larg = f.larg(P[q][1]); novo = {}
        for j, (k, xb) in enumerate(ant):
            op = [(best[i][0] + custo(ant[i][1], xb, larg, v) + abs(k - antes(P[q + 1][0])), best[i][1] + [k])
                  for i in best if i < j]
            if op:
                novo[j] = min(op)
        best = novo
    c, ks = min(best.values(), default=(1000, 0))
    if c >= 1000:
        return None
    for k, p in reversed(list(zip(ks, P))):
        texto.insert(k, o[p[0]])
    return texto


def ajusta(f, o, alvo):
    P = f.pecas(o); texto = [t for t in o if not re.fullmatch(r'<\$..><\$20>', t)]
    # onde cada peça pode entrar: antes de texto[k], na coluna que isso dá
    col = {}; x = 0; prev = -8
    for k, t in enumerate(texto):
        if t == '<end>':
            break
        if t[0] != '<' or len(t) == 1:
            col.setdefault((prev >> 3) + 1, k); prev = x; x += f.W[f.T[t][0]]
    rel = [0]
    for (_, c, _), v in zip(P, alvo):
        rel.append(rel[-1] + f.larg(c) + int(v))
    velho = [p[2] // 8 for p in P]
    op = [b for b in range(32) if all(b + r in col for r in rel)]
    if not op:
        return None
    b = min(op, key=lambda b: sum(abs(b + r - v) for r, v in zip(rel, velho)))
    for r, p in reversed(list(zip(rel, P))):
        texto.insert(col[b + r], o[p[0]])
    return texto


def main(lang, romf, write):
    rom = bytearray(open(romf, 'rb').read())
    # "lWhe|el" -> "l Wh|eel" e "lYoy|o" -> "l Yo|yo" (Devil Wheel, Devil Yoyo): o vão fica dentro do desenho da peça
    for c, n in ((0x5C, 2), (0x53, 1)):
        q = 0x2010F0 + c * 32; g = rom[q:q + 32 + n * 8]
        if any(rom[q + 32 + n * 8:q + 64]) or not any(g[8:16]):
            continue                                        # já feito
        rom[q:q + 64] = g[:8] + bytes(8) + g[8:24] + g[24:] + bytes(64 - 8 - len(g))
    f = Fonte(lang, rom)
    txt = os.path.join(R, lang, 'battle_text_enUS.txt' if lang == 'enUS' else 'battle_text_PTBR.txt')
    L = open(txt, encoding='utf-8').read().split('\n'); mud = 0
    falas = {n + 1: f.toks(l) for n, l in enumerate(L) if '<$20>' in l and not l.startswith('//')}
    cods = lambda o: tuple(p[1] for p in f.pecas(o))
    alvo = {cods(falas[n]): v for n, v in ALVO[lang].items()}
    for n, o in falas.items():
        v = alvo.get(cods(o))
        nome = '<name' in L[n - 1] and L[n - 1].index('<name') < L[n - 1].rindex('<$20>')
        if v is None or not nome and f.vaos(o) == [int(c) for c in v]:
            continue
        assert len(v) == len(f.vaos(o)), (n, v)
        novo = (ajusta_nome if nome else ajusta)(f, o, v)
        if novo == o:
            continue
        puro = re.sub(r'<[^>]*>', '', L[n - 1]).strip()
        if not novo:
            print(n, 'SEM ESPAÇO', puro, f.vaos(o), v); continue
        assert nome or f.vaos(novo) == [int(c) for c in v], n
        novo = ''.join(novo); a, b = f.bytes(L[n - 1]), f.bytes(novo); assert len(a) == len(b)
        assert rom.count(a, 0x310000), L[n - 1]
        rom[0x310000:] = rom[0x310000:].replace(a, b); L[n - 1] = novo; mud += 1
    print(lang, 'falas ajustadas', mud)
    if write:
        rom[0x7FDC:0x7FE0] = bytes.fromhex('ffff0000'); s = sum(rom) & 0xFFFF
        rom[0x7FDC:0x7FE0] = (s ^ 0xFFFF).to_bytes(2, 'little') + s.to_bytes(2, 'little')
        open(romf, 'wb').write(rom)
        if write == 'txt':
            open(txt, 'w', encoding='utf-8', newline='').write('\n'.join(L))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2], 'txt' if '--write-txt' in sys.argv else '--write' in sys.argv)
