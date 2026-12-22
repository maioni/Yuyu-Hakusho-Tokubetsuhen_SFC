"""Paletas alternativas na seleção (1994): L/R alternam a paleta do lutador sob o cursor.

Ciclo com L ou R: paleta 1 -> paleta 2 -> transformação paleta 1 -> transformação paleta 2 -> paleta 1.
A transformação só entra no ciclo com o código secreto ativo (ou sempre, com secretos=True).
A paleta 2 é a variante que o jogo já usa quando os dois escolhem o mesmo lutador
($0E12/$1012 = FFFF -> $81:84FC + 0x20). Mesmo lutador com a mesma paleta: o jogador 2 recebe a outra.

Uso: python3 tools/paletas/paletas94.py ROM_traduzida.sfc saida.sfc
"""
import sys

BANK = 0xEE                     # banco livre na ROM expandida da tradução ($EE:8000 = arquivo 0x370000)
VAR = 0x7FF000                  # WRAM sem uso (zerada no boot); +X: paleta escolhida (0/1); +4+X: célula onde foi escolhida (X = 0 P1, 2 P2)
TRANSF = {0x06: 0x24, 0x0a: 0x26, 0x1a: 0x28}            # célula ($0248) -> célula da transformação
FLAG = {0x24: 0x0240, 0x26: 0x0242, 0x28: 0x0244}        # liga o retrato da transformação no lugar do base


def fo(b, a):
    return ((b & 0x7f) << 15) | (a & 0x7fff)


def le(v, n=2):
    return bytes((v >> (8 * i)) & 255 for i in range(n))


class Asm:
    """bytes + rótulos; ('b', op, rótulo) = desvio relativo de 8 bits; ('l', op, rótulo) = operando longo"""
    def __init__(self, org):
        self.org, self.items = org, []

    def __call__(self, *xs):
        for x in xs:
            self.items.append(bytes.fromhex(x.replace(' ', '')) if isinstance(x, str) else x)
        return self

    def build(self):
        pos, labels = self.org, {}
        for it in self.items:
            if isinstance(it, tuple) and it[0] == ':':
                labels[it[1]] = pos
            else:
                pos += len(it) if isinstance(it, bytes) else (2 if it[0] == 'b' else 4)
        out, pos = bytearray(), self.org
        for it in self.items:
            if isinstance(it, bytes):
                out += it
            elif it[0] == 'b':
                off = labels[it[2]] - (pos + 2)
                assert -128 <= off < 128, it
                out += bytes([it[1], off & 255])
            elif it[0] == 'l':
                out += bytes([it[1]]) + le(labels[it[2]] & 0xffff) + bytes([BANK])
            else:
                continue
            pos = self.org + len(out)
        return bytes(out), labels


def L(name):
    return (':', name)


def build(r, secretos=False):
    a = Asm(0x8000)
    v, c = le(VAR, 3).hex(), le(VAR + 4, 3).hex()
    # ---- L/R: chamado em $89:E42C com X = cursor (0/2), Y = registro da célula; volta C=1 para refazer
    if secretos:                                                   # transformações liberadas sem código
        a(L('lr'), 'a9ffff 8ff8ff7e')
    else:
        a(L('lr'))
    a('a552 893000', ('b', 0xd0, 'tem'), '18 6b')
    a(L('tem'), 'bd4802 df' + c, ('b', 0xf0, 'mesma'),
      '9f' + c + ' a90000 9f' + v)                                   # célula nova: começa na paleta 1
    a(L('mesma'), 'bf' + v, ('b', 0xd0, 'era2'),
      'a90100 9f' + v, ('b', 0x80, 'fim'))                           # paleta 1 -> 2
    a(L('era2'), 'a90000 9f' + v)                                    # paleta 2 -> 1 (+ transformação)
    if not secretos:
        a('aff8ff7e', ('b', 0xf0, 'fim'))                            # só com o código secreto
    a('da bd4802 aa', ('l', 0xbf, 'nxt'), '29ff00 c9ff00', ('b', 0xf0, 'fimx'),
      '48',                                                          # PHA nova célula
      ('l', 0xbf, 'flg'), ('b', 0xf0, 'semflag'), 'aa a90000 9d0000')  # célula de saída era transformação
    a(L('semflag'), '68 fa 9d4802 9f' + c, ('b', 0x80, 'fim'))
    a(L('fimx'), 'fa')
    a(L('fim'), 'a552 29cfff 8552 38 6b')                            # consome L/R; refaz com a nova célula
    # ---- confirmação: $89:CF2B (STA $0E18,X ; CPX #0), X = 0 (P1) ou $200 (P2), A = slot
    a(L('conf'), '9d180e 48 da 8a eb 29ff00 aa',                     # X = 0 / 2
      'bd5002 df' + c, ('b', 0xd0, 'p1'), 'bf' + v, ('b', 0xf0, 'p1'), 'a9ffff', ('b', 0x80, 'p2'))
    a(L('p1'), 'a90000')
    a(L('p2'), 'fa 9d120e 68 e00000 6b')
    # ---- mesmo lutador ($89:CFA1): o P2 recebe a paleta que o P1 não usa
    a(L('igual'), 'ad120e 49ffff 8d1210 6b')
    nxt = bytearray([0xff, 0]) * 24                                  # índice = código da célula (par)
    for s, t in TRANSF.items():
        nxt[s], nxt[t] = t, s
    flg = bytearray(48)
    for t, f in FLAG.items():
        flg[t:t + 2] = le(f)
    a(L('nxt'), bytes(nxt), L('flg'), bytes(flg))
    code, lab = a.build()

    base = fo(BANK, 0x8000)
    assert all(x == 0 for x in r[base:base + len(code)]), 'banco $EE ocupado'
    r[base:base + len(code)] = code
    jsl = lambda k: bytes([0x22]) + le(lab[k]) + bytes([BANK])
    # E42C: JSL lr ; BCC $E44A ; BRA $E403 ; NOPs até $E44A
    o = fo(0x89, 0xe42c)
    assert r[o:o + 6] == bytes.fromhex('aff8ff7ef018')
    r[o:o + 0x1e] = jsl('lr') + bytes.fromhex('9018 80cf') + b'\xea' * (0x1e - 8)
    o = fo(0x89, 0xcf2b)
    assert r[o:o + 6] == bytes.fromhex('9d180ee00000')
    r[o:o + 6] = jsl('conf') + b'\xea\xea'
    o = fo(0x89, 0xcfa1)
    assert r[o:o + 6] == bytes.fromhex('a9ffff8d1210')
    r[o:o + 6] = jsl('igual') + b'\xea\xea'
    return r


if __name__ == '__main__':
    r = bytearray(open(sys.argv[1], 'rb').read())
    open(sys.argv[2], 'wb').write(build(r, secretos='--secretos' in sys.argv))
