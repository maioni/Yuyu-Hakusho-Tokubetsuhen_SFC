#!/usr/bin/env python3
"""v12.7: leituras japonesas (romaji) que eram de outra frase ou estavam cortadas; a fala do Touya em ptBR que nao cabia
na caixa; a fala do Toguro mais velho sem nome e sem aspas.
Roda uma vez, sobre a ROM v12.6 pronta (com ou sem MSU-1). O tamanho das falas nao muda.
uso: textos127.py <enUS|ptBR> entrada.sfc saida.sfc [--write-txt]"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import espacos as E

TAB = 0x2010F0
# letra -> (peca, celula) na tabela de leituras
LET = {'B': (0x34, 0), 'a': (0x34, 1), 't': (0x34, 2), 'o': (0x34, 3), 'r': (0x35, 0), 'g': (0x40, 0), 'e': (0x40, 1),
       'k': (0x40, 2), 'i': (0x40, 3), 'M': (0x72, 0), 'c': (0x9A, 0), 'h': (0x9A, 1), 'ū': (0x31, 1), 's': (0x05, 1),
       'u': (0x05, 2), 'J': (0x18, 0), 'n': (0x18, 2), 'f': (0xE5, 0), 'ō': (0x02, 2), 'd': (0x4E, 0), 'b': (0x17, 0),
       'j': (0x42, 0), 'F': (0x14, 0), 'l': (0x56, 0), 'E': (0x16, 0), 'p': (0x63, 0), 'm': (0x79, 0)}
LIMPA = {'c': 0xFE, 'h': 0xFE, 'f': 0xF0}      # nas pecas de origem estas celulas trazem um pedaco da letra vizinha
LIVRES = [0x1B, 0x4D, 0x4E, 0x4F, 0x50, 0x6C, 0x6D, 0xC4, 0xD6, 0xD7, 0xD8, 0xD9] + list(range(0xF0, 0x100))
# fala com <name>: posicoes escolhidas a mao, certas para a largura de qualquer nome (senao a leitura abre no meio)
# (trecho que identifica a fala, texto novo ou None, leitura: str = desenhar, int = peca que ja existe, por lingua)
FALAS = {
    'enUS': [('roses have thorns', None, ['Bara toge']), ('Narrator 『Accuracy went', None, ['Meichūri', 0x82]),
             ('lost accuracy', 'Narrator 『<name>lo<$4E><$20>st acc<$4F><$20>uracy<$82><$20>!』', ['Meichūri', 0x82]), ('Evil Eye!', 'Hiei 「Do not mock the Jagan!」', ['Jagan', '/', 0x9A, 0x9B]),
             ('         Demon Sword', None, [0x3E, '/', 0x08]), ('What a nice breeze', None, [0xCF]),
             ('Explosive Wind Barrier', None, ['Bakufūshōheki']), ('Death energy fills', None, [0x39, '/', 0x93, 0x94]),
             ('Skull Burial', 'Shishiwakamaru 「Skull Burial!」', ['Bakuto dokushokusō']), ('Curse of Grudge', None, [0x20, 'to onbakuju']),
             ('Karasu 「Flash Bomb!', 'Karasu「Flash Bomb」', ['Flash Bomb']), ('Brain Pleasure', None, ['Endorfin']),
             ('I can return to normal', 'Toguro 「I always regenerate...」', ['do motodō'])],
    'ptBR': [('tem espinhos', None, ['Bara toge']), ('A taxa de acerto subiu', None, ['Meichūri', 0x82]),
             ('perdeu precisão', 'Narrador 『<name>pe<$4E><$20>rdeu <$4F><$20>precis<$82><$20>ão!』', ['Meichūri', 0x82]), ('Olho Maligno!', 'Hiei 「Não subestime o Jagan!」', ['Jagan', '/', 0x9A, 0x9B]),
             ('         Espada Demon', None, [0x3E, '/', 0x08]), ('Que vento bom', None, [0xCF]),
             ('Barreira de Vento Explosivo', None, ['Bakufūshōheki']), ('A energia da morte', None, [0x39, '/', 0x93, 0x94]),
             ('Funeral da Caveira', None, ['Bakuto dokushokusō']), ('Maldição do Rancor', None, [0x20, 'to onbakuju']),
             ('Karasu 「Bomba de Luz!', 'Karasu「Bomba de Luz」', ['Flash Bomb']), ('Prazer Cerebral', None, ['Endorfin']),
             ('Volto ao normal quantas', 'Toguro 「Volto ao normal sempre...」', ['do motodō']),
             ('gélida se espalha', '『A aura gélida se espalha!』', [0x9C, '/', 0x93, 0x94])]}


def desenha(rom, t, n):
    """texto em n pecas de 32 px: celulas de 8 px se couber, senao letras juntas com 1 px de folga"""
    cel = lambda ch: [rom[TAB + LET[ch][0] * 32 + LET[ch][1] * 8 + y] & LIMPA.get(ch, 0xFF) for y in range(8)]
    w = n * 32
    if len(t) * 8 <= w:
        pos = [(i * 8, 0, cel(c)) for i, c in enumerate(t) if c != ' ']
    else:
        L = []
        for c in t:
            if c == ' ':
                L.append((0, 3, None)); continue
            g = cel(c); u = 0
            for v in g: u |= v
            a = next(b for b in range(8) if u >> (7 - b) & 1); z = next(b for b in range(7, -1, -1) if u >> (7 - b) & 1)
            L.append((a, z - a + 1, g))
        gap = 1; tot = sum(x[1] for x in L) + gap * (len(L) - 1)
        assert tot <= w, (t, tot, w)
        pos = []; x = 0
        for a, lg, g in L:
            if g: pos.append((x, a, g))
            x += lg + gap
    linhas = [0] * 8
    for x, a, g in pos:
        for y in range(8):
            for b in range(8):
                if g[y] >> (7 - b) & 1: linhas[y] |= 1 << (w - 1 - (x + b - a))
    return [b''.join(bytes([linhas[y] >> (w - 8 - 8 * (p * 4 + c)) & 255 for y in range(8)]) for c in range(4)) for p in range(n)]


def monta(lang, src, dst, grava):
    rom = bytearray(open(src, 'rb').read()); assert len(rom) == 0x400000
    assert not any(rom[TAB + 0xF0 * 32:TAB + 0x100 * 32]), 'posicoes F0-FF ocupadas'
    arq = os.path.join(E.R, lang, 'battle_text_enUS.txt' if lang == 'enUS' else 'battle_text_PTBR.txt')
    txt = open(arq, encoding='utf-8', newline='').read().split('\n')
    sem = lambda l: re.sub(r'<\$[0-9A-F]{2}><\$20>|<end>', '', l.rstrip('\r'))
    livres = list(LIVRES); feito = {}; plano = []
    for s, novo, leit in FALAS[lang]:
        l = [x.rstrip('\r') for x in txt if not x.startswith('//') and s in sem(x)]
        assert len(l) == 1, (s, len(l))
        plano.append((l[0], (novo or sem(l[0]).rstrip(' ')), leit))
    base = bytes(rom)
    for velha, texto, leit in plano:
        for t in leit:
            if isinstance(t, str) and t != '/' and t not in feito:
                n = {'Bakuto dokushokusō': 4, 'Bakufūshōheki': 3, 'Endorfin': 2, 'Bara toge': 2, 'do motodō': 2, 'Flash Bomb': 3}.get(t, -(-len(t) // 4))
                G = desenha(base, t, n); feito[t] = [livres.pop(0) for _ in G]
                for p, g in zip(feito[t], G): rom[TAB + p * 32:TAB + p * 32 + 32] = g
    f = E.Fonte(lang, rom)
    for velha, texto, leit in plano:
        A = f.bytes(velha); pecas = []; rel = []; x = 0
        for t in leit:
            if t == '/': x += 1; continue
            for p in ([t] if isinstance(t, int) else feito[t]):
                pecas.append(p); rel.append(x); x += 4 if isinstance(t, str) and p != feito[t][-1] else f.larg(p)
        larg = x; T = texto
        while len(f.bytes(T + '<end>')) + 2 * len(pecas) > len(A) and T[0] == ' ': T = T[1:]
        for extra in range(0 if '<$' in texto else 9):
            toks = f.toks(T + ' ' * extra + '<end>'); col = {}; x = 0; prev = -8; x0 = None; fim = 0
            for i, q in enumerate(toks[:-1]):
                col.setdefault((prev >> 3) + 1, i); prev = x
                if q in ('「', '『'): x0 = None
                elif q != ' ' and x0 is None: x0 = x
                x += f.W[f.T[q][0]]
                if q != ' ': fim = x
            op = [b for b in range(32) if all(b + r in col for r in rel) and (b + larg) * 8 <= 232]
            if op: break
        if '<$' in texto: toks = [texto + '<end>']
        else:
            assert op, (T, rel)
            b = min(op, key=lambda b: abs(b * 8 + larg * 4 - (x0 + fim) / 2))
            for r, p in reversed(list(zip(rel, pecas))): toks.insert(col[b + r], f'<${p:02X}><$20>')
        nova = ''.join(toks); N = f.bytes(nova)
        assert len(N) <= len(A), (texto, len(N), len(A))
        N = N.ljust(len(A), N[-1:])
        assert rom.count(A, 0x310000), velha
        rom[0x310000:] = rom[0x310000:].replace(A, N)
        txt = [nova + l[len(velha):] if l.rstrip('\r') == velha else l for l in txt]
        print(lang, nova)
    rom[0x7FDC:0x7FE0] = bytes.fromhex('ffff0000'); s = sum(rom) & 0xFFFF
    rom[0x7FDC:0x7FE0] = (s ^ 0xFFFF).to_bytes(2, 'little') + s.to_bytes(2, 'little'); open(dst, 'wb').write(rom)
    if grava: open(arq, 'w', encoding='utf-8', newline='').write('\n'.join(txt))


if __name__ == '__main__': monta(*sys.argv[1:4], '--write-txt' in sys.argv)
