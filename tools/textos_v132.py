"""Consertos de texto da v13.2, na ROM pronta (normal ou MSU-1): python3 tools/textos_v132.py entrada.sfc saida.sfc ptBR|enUS

1. Apresentação de golpes: cabeçalho [1]..[5] redesenhado (letras coladas), nomes em ordem ocidental (enUS), Yōko (ptBR), palavras coladas (ptBR).
2. Resultado do Torneio: "Nível B," / "Rank B," todo verde, sem encostar nos pontos; algarismos centrados.
3. Narrador: Yūsuke, Tōya e Yōko com mácron (os name*.bin não tinham sido refeitos).
"""
import os, sys
import numpy as np
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
G = {  # fonte 5x7 do cabeçalho; linhas de y=1 a y=8
    '[': '.. ## #. #. #. #. ## ..', ']': '.. ## .# .# .# .# ## ..', '1': '... .#. ##. .#. .#. .#. ### ...', '2': '.... ###. ...# .##. #... #... #### ....', '3': '.... ###. ...# .##. ...# ...# ###. ....',
    '4': '..... ..##. .#.#. #..#. ##### ...#. ...#. .....', '5': '.... #### #... ###. ...# ...# ###. ....',
    'C': '.... .### #... #... #... #... .### ....', 'A': '..... .###. #...# #...# ##### #...# #...# .....', 'E': '.... #### #... ###. #... #... #### ....', 'P': '..... ####. #...# #...# ####. #.... #.... .....',
    'H': '..... #...# #...# ##### #...# #...# #...# .....', 'D': '..... ####. #...# #...# #...# #...# ####. .....', 'B': '..... ####. #...# ####. #...# #...# ####. .....',
    'a': '.... .... .... .### #..# #..# .### ....', 'b': '#... #... #... ###. #..# #..# ###. ....', 'c': '... ... ... .## #.. #.. .## ...', 'd': '...# ...# ...# .### #..# #..# .### ....', 'e': '.... .... .##. #..# #### #... .### ....',
    'g': '.... .... .... .### #..# .### ...# .##.', 'i': '. # . # # # # .', 'í': '.# #. .. #. #. #. #. ..', 'l': '# # # # # # # .', 'n': '.... .... .... ###. #..# #..# #..# ....', 'o': '.... .... .... .##. #..# #..# .##. ....',
    'q': '.... .... .... .### #..# .### ...# ...#', 'r': '... ... ... #.# ##. #.. #.. ...', 's': '... ... ... .## ##. ..# ##. ...', 't': '... .#. .#. ### .#. .#. .## ...', 'u': '.... .... .... #..# #..# #..# .### ....',
    'v': '..... ..... ..... #...# #...# .#.#. ..#.. .....', 'w': '..... ..... ..... #...# #.#.# #.#.# .#.#. .....', ' ': '... ... ... ... ... ... ... ...'}
CAB = {'ptBR': '[1]Custo [2]Acerto [3]Esquiva [4]Poder [5]Equilíbrio', 'enUS': '[1]Cost [2]Hit [3]Dodge [4]Power [5]Balance'}

def linha(t):
    p = [np.array([[c == '#' for c in l] for l in G[ch].split(' ')]) if ch != ' ' else np.zeros((8, 3), bool) for ch in t]
    return np.hstack([np.hstack([g, np.zeros((8, 1), bool)]) for g in p])[:, :-1]

def mapa(alt):     # (linha, coluna) do bloco 8x8 na imagem -> tile; alt = 12: blocos de 16x16 (demo); 9: tiles soltos (resultado)
    m = np.zeros((alt, 32), int)
    for y in range(alt):
        for x in range(32):
            m[y, x] = ((x // 16) * (alt // 2) * 32 + (y // 2) * 32 + (y % 2) * 16 + x % 16 if alt == 12 else (x // 16) * alt * 16 + y * 16 + x % 16)
    return m

def dec(b, m):
    a = np.frombuffer(bytes(b), np.uint8).reshape(-1, 8, 2); o = np.zeros((m.shape[0] * 8, m.shape[1] * 8), np.uint8)
    for y, x in np.ndindex(m.shape): t = a[m[y, x]]; o[y * 8:y * 8 + 8, x * 8:x * 8 + 8] = np.unpackbits(t[:, :1], axis=1) | np.unpackbits(t[:, 1:], axis=1) << 1
    return o

def enc(o, b, m):
    a = np.frombuffer(bytes(b), np.uint8).reshape(-1, 8, 2).copy()
    for y, x in np.ndindex(m.shape): q = o[y * 8:y * 8 + 8, x * 8:x * 8 + 8]; a[m[y, x], :, 0] = np.packbits(q & 1, axis=1)[:, 0]; a[m[y, x], :, 1] = np.packbits(q >> 1, axis=1)[:, 0]
    return a.tobytes()

def bloco(lang, nome): return open(os.path.join(RAIZ, lang, nome), 'rb').read()

def troca(r, velho, novo):
    assert len(velho) == len(novo) and r.count(velho) == 1, (r.count(velho), len(velho)); i = r.find(velho); r[i:i + len(novo)] = novo

def abre(o, y0, y1, x, n):          # empurra n pixels para a direita o que vem depois de x (até a coluna dos números)
    s = o[y0:y1]; fim = 189; assert not s[:, fim - n:fim].any(), (y0, x); s[:, x + n:fim] = s[:, x:fim - n].copy(); s[:, x:x + n] = 0

def demo(r, lang):
    m = mapa(12); I = {l: [dec(bloco(l, f'Opening/demo{n:02d}_set.bin'), m) for n in range(20)] for l in ('ptBR', 'enUS')}
    h = linha(CAB[lang]); w = h.shape[1]; assert w <= 226, w; X = 128 - w // 2
    for n in range(20):
        o = I[lang][n].copy(); o[:11, 9:247] = 0; o[1:9, X:X + w] = h
        if lang == 'enUS' and n in (0, 1, 13, 14, 16): o[12:32, 9:188] = I['ptBR'][n][12:32, 9:188]
        if lang == 'ptBR':
            if n == 17: o[12:32, 9:188] = I['enUS'][n][12:32, 9:188]
            for l, x, k in VAOS.get(n, ()): abre(o, 32 + 16 * l, 48 + 16 * l, x, k)
        troca(r, bloco(lang, f'Opening/demo{n:02d}_set.bin'), enc(o, bloco(lang, f'Opening/demo{n:02d}_set.bin'), m))

# golpes condensados com palavras coladas: tela -> (linha, começo da 2ª palavra, pixels a mais), da direita para a esquerda
VAOS = {2: [(2, 147, 3)], 6: [(1, 143, 3)], 7: [(0, 136, 3), (2, 137, 3), (2, 85, 3)], 16: [(1, 121, 3)]}

def nivel(r, lang):
    m = mapa(9); f = lambda l, n: dec(bloco(l, f'Tournament/ending{n}_set.bin'), m)
    for n in range(5):
        o = f(lang, n).copy(); pt = f('ptBR', n)[:16]; l = np.zeros((16, 256), np.uint8)
        if lang == 'ptBR': l[:, 55:253] = pt[:, 58:256]
        else:                                                               # "Rank B, points:" com letras das próprias telas
            d = dec(bloco('enUS', 'Opening/demo00_set.bin'), mapa(12)); l[:15, 61:70] = d[65:80, 40:49]; l[:, 70:92] = f('enUS', 0)[:16, 139:161]
            l[:, 96:129] = pt[:, 96:129]; l[:, 130:133] = f('ptBR', 2)[16:32, 74:77]; l[:, 134:146] = pt[:, 130:142]; l[:, 147:155] = pt[:, 150:158]
        o[:16] = l; b = bloco(lang, f'Tournament/ending{n}_set.bin'); troca(r, b, enc(o, b, m))
    b = bloco(lang, 'Tournament/eisuji.bin'); a = np.frombuffer(b, np.uint8).reshape(-1, 8, 2).copy()
    for t in range(10):                                                     # algarismo no meio da célula de 8 pixels
        c = np.unpackbits(np.vstack([a[t], a[t + 16]]).T.reshape(2, 16, 1), axis=2).astype(bool); k = np.flatnonzero(c.any((0, 1))); p = (8 - (k[-1] - k[0] + 1)) // 2 - k[0]
        q = np.packbits(np.roll(c, p, 2), axis=2)[:, :, 0].T; a[t], a[t + 16] = q[:8], q[8:]
    troca(r, b, a.tobytes())
    # cor verde: colunas 7-13 em vez de 9-13
    v = bytes.fromhex('bf12e87f09000c9f12e87fbf52e87f09000c9f52e87fe8e8e00a00'); troca(r, v, bytes.fromhex('bf0ee87f09000c9f0ee87fbf4ee87f09000c9f4ee87fe8e8e00e00'))

def nomes(r, lang):
    i = r.find(bloco(lang, 'Narrator/name00.bin')); assert i > 0          # name00 a name19 ficam juntos na ROM
    for k, cod in (('00', 0x7F), ('06', 0x7E), ('17', 0x7E)):
        b = bloco(lang, f'Narrator/name{k}.bin'); p = [j for j in range(i, i + 0x200) if r[j:j + len(b)] == b]; assert len(p) == 1, (k, p, b.hex())
        assert b[1] in (cod, 0x2F if cod == 0x7F else 0x29), b.hex(); r[p[0] + 1] = cod

if __name__ == '__main__':
    r = bytearray(open(sys.argv[1], 'rb').read()); lang = sys.argv[3]
    demo(r, lang); nivel(r, lang); nomes(r, lang); open(sys.argv[2], 'wb').write(r); print(sys.argv[2], 'ok')
