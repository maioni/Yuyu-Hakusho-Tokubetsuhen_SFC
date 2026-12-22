"""Personagens secretos sempre liberados (1994): aplica as paletas alternativas com o código secreto
já ativo desde a tela de apresentação, sem digitar BABYBABY. L/R: paleta 1 -> paleta 2 -> transformação 1 -> transformação 2.

Uso: python3 tools/secretos/secretos94.py ROM_traduzida.sfc saida.sfc
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'paletas'))
import paletas94  # noqa: E402

BOOT = 0x9000                   # $EE:9000, depois do código das paletas


def build(r):
    r = paletas94.build(r, secretos=True)
    # tela de apresentação ($80:CF60, onde se digita BABYBABY): liga a flag $7E:FFF8 logo ao abrir o jogo
    o = paletas94.fo(0x80, 0xcf60)
    assert r[o:o + 4] == bytes.fromhex('a5700572')
    b = paletas94.fo(paletas94.BANK, BOOT)
    stub = bytes.fromhex('a9ffff 8ff8ff7e a570 0572 6b'.replace(' ', ''))
    assert all(x == 0 for x in r[b:b + len(stub)])
    r[b:b + len(stub)] = stub
    r[o:o + 4] = bytes([0x22, BOOT & 255, BOOT >> 8, paletas94.BANK])
    return r


if __name__ == '__main__':
    r = bytearray(open(sys.argv[1], 'rb').read())
    open(sys.argv[2], 'wb').write(build(r))
