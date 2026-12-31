"""v13.3, créditos da abertura e do final: nomes na ordem ocidental (enUS, como no resto do jogo), "Yōko" no lugar de "Youko" na abertura (ptBR)
e "Ryūtoku" com mácron nas duas telas do final. uso: abertura_v133.py rom.sfc ptBR|enUS (no lugar)"""
import sys
import numpy as np
from textos_v132 import bloco, dec, enc, mapa

M = mapa(12); F = {'a1': (33, 47), 'p1': (47, 62), 'a2': (67, 81), 'p2': (81, 96), 'u': (50, 63)}            # faixas de cada linha de texto
# tela -> linhas a trocar: (faixa, número de palavras, primeira das duas que trocam de lugar)
TROCA = {n: [('a1', 2, 0), ('a2', 2, 0)] for n in (1, 2, 4, 5, 6, 7, 8, 9, 10)}
TROCA[1] += [('p1', 3, 1), ('p2', 3, 1)]; TROCA[9] += [('p1', 3, 1), ('p2', 3, 1)]; TROCA[10] += [('p2', 3, 1)]; TROCA[3] = [('u', 4, 0)]

def abre(b): u = np.unpackbits(np.frombuffer(b, 'u1').reshape(-1, 8, 1), axis=2); return np.vstack([np.hstack([u[n] for n in l]) for l in M]).copy()

def fecha(a):
    o = np.zeros((384, 8), 'u1')
    for y, x in np.ndindex(M.shape): o[M[y, x]] = np.packbits(a[y * 8:y * 8 + 8, x * 8:x * 8 + 8], axis=1)[:, 0]
    return o.tobytes()

def palavras(L):
    k = np.flatnonzero(L.any(0)); c = [k[0]] + [v for a, b in zip(k, k[1:]) if b - a > 4 for v in (a + 1, b)] + [k[-1] + 1]; return list(zip(c[::2], c[1::2]))

G = np.array([[(x // 16) * 96 + y * 16 + x % 16 for x in range(32)] for y in range(6)])                        # telas do final: 256x48
tela = lambda l, n: dec(bloco(l, f'Ending/gekishu{n:02d}_set.bin'), G)
# equipe em inglês: canto (x, y) a partir do qual os nomes vêm da tela em português, que já está na ordem ocidental
EQ = {21: (130, 24), 22: (130, 0), 24: (130, 0), 25: (130, 24), 26: (130, 24), 27: (145, 0), 28: (145, 0), 29: (120, 24), 30: (120, 24), 31: (150, 0), 32: (122, 30),
      33: (130, 0), 34: (130, 0), 35: (130, 0), 36: (140, 0), 37: (140, 24), 40: (135, 24), 41: (130, 24)}

def final(r, lang):
    N = {}
    for n in range(1, 20) if lang == 'enUS' else ():
        N[n] = a = tela('enUS', n).copy(); P = tela('ptBR', n); a[:24] = P[:24]; L = a[24:]; w = palavras(L)
        if n in (1, 2, 16, 17, 19):
            assert len(w) == 3, (n, w); (a0, a1), (b0, b1) = w[1:]; L[:, a0:b1] = np.hstack([L[:, b0:b1], L[:, a1:b0], L[:, a0:a1]])
        if n == 3: v = palavras(P[24:])[-2:]; x = w[-2][0]; q = P[24:, v[0][0]:v[1][1]]; assert w[-1][1] - x == q.shape[1]; L[:, x:x + q.shape[1]] = q
    for n, (x, y) in EQ.items() if lang == 'enUS' else ():
        N[n] = a = tela('enUS', n).copy(); a[y:, x:] = tela('ptBR', n)[y:, x:]
    a = N[25] = N.get(25, tela(lang, 25)).copy(); q = tela('ptBR', 41)[24:, 130:]; v = a[24:, 130:]                      # mesmo nome da tela 41, na posição da 25
    base = lambda t: int(np.flatnonzero(t[:, palavras(t)[1][0]:].any(1))[-1]); fim = lambda t: int(np.flatnonzero(t.any(0))[-1])
    dy, dx = base(v) - base(q), fim(v) - fim(q); assert dy >= 0 and dx <= 0; a[24:, 130:] = np.roll(q, (dy, dx), (0, 1))
    for n, a in N.items():
        v = bloco(lang, f'Ending/gekishu{n:02d}_set.bin'); assert r.count(v) == 1; i = r.find(v); r[i:i + len(v)] = enc(a, v, G)

def main(p, lang):
    r = bytearray(open(p, 'rb').read())
    for n in (TROCA if lang == 'enUS' else (2,)):
        v = bloco(lang, f'Opening/{n}.bin'); assert r.count(v) == 1; a = abre(v); assert fecha(a) == v
        if lang == 'enUS':
            for f, q, i in TROCA[n]:
                L = a[slice(*F[f])]; w = palavras(L); assert len(w) == q, (n, f, w); (a0, a1), (b0, b1) = w[i:i + 2]
                L[:, a0:b1] = np.hstack([L[:, b0:b1], L[:, a1:b0], L[:, a0:a1]])
        else:                                                                                   # "Yōko" vem da tela em inglês
            e = abre(bloco('enUS', f'Opening/{n}.bin'))[slice(*F['p2'])]; L = a[slice(*F['p2'])]; k, x = palavras(L)[-1], palavras(e)[-1]
            y = e[:, slice(*x)]; L[:, slice(*k)] = 0; L[:, k[0]:k[0] + y.shape[1]] = y; L[:] = np.roll(L, (k[1] - k[0] - y.shape[1]) // 2, 1)
        i = r.find(v); r[i:i + len(v)] = fecha(a)
    final(r, lang); open(p, 'wb').write(r); print('abertura ok', lang)

if __name__ == '__main__': main(*sys.argv[1:])
