#!/usr/bin/env python3
"""Romaji sobre as falas: separa palavras que ficaram coladas ("JaōEnSatsu") e peças que se sobrepõem ("ReKō dan").
A peça é presa a uma letra do texto e só anda de 8 em 8 px; aqui ela passa para uma letra mais à direita, e as seguintes
acompanham. O tamanho da fala não muda, por isso o texto é trocado no lugar, no .txt e na ROM.
uso: espacos.py <enUS|ptBR> rom.sfc [--write]    (sem --write só lista)"""
import os
import re
import sys

R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
# frase traduzida (sem marcas) -> vãos (índice da peça anterior) que são fim de palavra
FIM = {
    'enUS': {'has techniques sealed': [0], 'had techniques sealed': [0], 'fully regained stance': [1], 'regained stance!': [0],
             'Spirit Wave': [0], 'Rose Whip': [0], 'Evil Flame Black Dragon Wave': [0, 2, 3], 'Evil Flame Purgatory Scorch': [0, 2],
             'Flame Slaying': [0], 'Spirit Mirror Reflection': [0], 'Cursed Ice: Freeze Formation': [3],
             'Double Whirlwind Fist': [0], 'Grudge Binding Wall': [2], 'Curse of Grudge': [2],
             'Underground Bomb': [1], 'Demon Battle Axe': [0], 'Demon Slicing Palm': [0], 'Chop': [0]},
    'ptBR': {'técnicas seladas': [0], 'recuperou toda a postura': [1], 'recuperou a postura': [0]}}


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
        x = prev = 0; out = []
        for k, t in enumerate(o):
            if re.fullmatch(r'<\$..><\$20>', t):
                out.append((k, int(t[2:4], 16), ((prev >> 3) + 1) * 8))
            elif t[0] != '<' or len(t) == 1:
                prev = x; x += s.W[s.T[t][0]]
        return out

    def vaos(s, o):
        P = s.pecas(o)
        return [b[2] + s.tinta(b[1])[0] - a[2] - s.tinta(a[1])[1] for a, b in zip(P, P[1:])]

    def bytes(s, l):
        return b''.join(bytes.fromhex(t[2:4] + ('20' if len(t) > 5 else '')) if t.startswith('<$') else s.T[t] for t in s.toks(l))


def ajusta(f, l, fim, minimo=6):
    o = f.toks(l)
    if fim == [0] and len(f.vaos(o)) == 1:                  # nome curto no fim da linha: recua a 1ª peça nos espaços
        k = f.pecas(o)[0][0]
        while k and o[k - 1] == ' ' and f.vaos(o)[0] < minimo:
            o[k - 1:k + 1] = [o[k], ' ']; k -= 1
        if f.vaos(o)[0] >= minimo:
            return ''.join(o)
    alvo = [max(g, 1) for g in f.vaos(o)]
    alvo = [max(a, minimo) if i in fim else min(a, 3) if a < 8 else 3 for i, a in enumerate(alvo)]
    for i, a in enumerate(alvo):
        while f.vaos(o)[i] < a:
            k = f.pecas(o)[i + 1][0]
            if o[k + 1] == '<end>' or k + 1 >= len(o):
                return None
            j = k + 1
            while re.fullmatch(r'<\$..><\$20>', o[j]):      # não pula por cima de outra peça: leva junto
                j += 1
            if o[j] == '<end>':
                return None
            o[k:j + 1] = [o[j]] + o[k:j]
    return ''.join(o)


def main(lang, romf, write):
    rom = bytearray(open(romf, 'rb').read()); f = Fonte(lang, rom)
    txt = os.path.join(R, lang, 'battle_text_enUS.txt' if lang == 'enUS' else 'battle_text_PTBR.txt')
    L = open(txt, encoding='utf-8').read().split('\n'); mud = 0
    for n, l in enumerate(L):
        if l.startswith('//') or '<$20>' not in l:
            continue
        try:
            o = f.toks(l)
        except StopIteration:
            continue
        g = f.vaos(o)
        puro = re.sub(r'<[^>]*>', '', l)
        fim = next((v for k, v in FIM[lang].items() if k in puro), []) + [i for i, v in enumerate(g) if v < 0]
        if not any(g[i] < 5 for i in fim if i < len(g)):
            continue
        novo = ajusta(f, l, fim)
        if not novo or novo == l:
            print(n + 1, 'SEM ESPAÇO', puro); continue
        a, b = f.bytes(l), f.bytes(novo); assert len(a) == len(b)
        c = rom.count(a, 0x310000)
        print(n + 1, puro.strip(), g, '->', f.vaos(f.toks(novo)), 'na ROM: %d' % c)
        assert c, l
        rom[0x310000:] = rom[0x310000:].replace(a, b); L[n] = novo; mud += 1
    print(lang, 'falas ajustadas', mud)
    if write:
        rom[0x7FDC:0x7FE0] = bytes.fromhex('ffff0000'); s = sum(rom) & 0xFFFF
        rom[0x7FDC:0x7FE0] = (s ^ 0xFFFF).to_bytes(2, 'little') + s.to_bytes(2, 'little')
        open(romf, 'wb').write(rom)
        if write == 'txt':
            open(txt, 'w', encoding='utf-8', newline='').write('\n'.join(L))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2], 'txt' if '--write-txt' in sys.argv else '--write' in sys.argv)
