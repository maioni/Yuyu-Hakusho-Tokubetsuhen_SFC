#!/usr/bin/env python3
"""Seleção 1J vs 2J: caixas atrás do nome e do título, como no modo 1J vs CPU.
O jogo trocava as caixas por uma lista vazia no modo de 2 jogadores ($1010 = 0). Só ligá-las pede 136 sprites
(limite: 128) e apaga os dois últimos retratos. Por isso cada cursor passa de 16 para 10 sprites: os cantos, de
três peças de 8x8, viram uma de 16x16 (tiles 480 e 482 de objeto, livres em todas as telas de menu). Total: 124.
Trabalha na ROM pronta (antes de expande4mb.py). uso: caixa_2j.py rom.sfc saida.sfc"""
import sys

DEST = 0x374000                                      # $EE:C000, banco livre
# listas do cursor ($89:D493): [n] + n x (x, y, tile - 448, atributo; $10 = 16x16, $40/$80 = espelhos)
LISTAS = {
    0x4D493: ('07 ecec0600 f4ec0700 fce80800 ecf40900 ecfc0900 ec040010 fc100880',
              '05 ecec2010 fce80800 ecfc0900 ec040010 fc100880'),
    0x4D4B0: ('09 fce80840 04ec0700 0cec0640 0cf40940 0cfc0940 0c040940 fc1008c0 040c07c0 0c0c06c0',
              '05 fce80840 04ec2050 0cfc0940 040420d0 fc1008c0'),
    0x4D4D5: ('09 ecec0a00 f4ec0b00 fce80c00 ecf40d00 ecfc0d00 ec040d00 ec0c0a80 f40c0b80 fc100c80',
              '05 ecec2210 fce80c00 ecfc0d00 ec042290 fc100c80'),
    0x4D4FA: ('07 fce80c40 04ec0b00 0cec0a40 0cf40d40 0cfc0d40 04040210 fc100cc0',
              '05 fce80c40 04ec2250 0cfc0d40 04040210 fc100cc0'),
}
h = lambda s: bytes.fromhex(s.replace(' ', ''))


def aplica(r):
    i = 0x302E7B
    assert r[i:i + 5] == h('ad1010f035')
    r[i + 3:i + 5] = b'\xea\xea'
    for o, (a, b) in LISTAS.items():
        a, b = h(a), h(b)
        assert r[o:o + len(a)] == a, hex(o)
        r[o:o + len(b)] = b
    # preset2: copia maior (tiles 384-499) com os dois cantos novos
    p = [k for k in range(0x300000, 0x310000) if r[k] == 0xA9 and r[k + 3:k + 21] == h('8d0243 a90118 8d0043 a9000c 8d0543 a90038')]
    assert len(p) == 1
    p = p[0]
    b = r.index(h('8d0443'), p, p + 48) - 1          # LDA #banco
    f = (r[b] & 0x7F) << 15 | (r[p + 1] | r[p + 2] << 8) & 0x7FFF
    t = bytearray(r[f:f + 0xC00]) + bytes(0x280)
    tile = lambda n: bytes(t[(n - 384) * 32:(n - 384) * 32 + 32])
    for novo, base in ((480, 454), (482, 458)):
        lado = tile(base + 3)
        assert all(lado[k:k + 2] == lado[k + 2:k + 4] for k in (*range(0, 14, 2), *range(16, 30, 2))), 'lado não uniforme'
        assert all(v in (0, 255) for v in tile(base + 1)), 'topo não uniforme'
        for d, s in ((0, tile(base)), (1, tile(base + 1)), (16, lado)):
            t[(novo + d - 384) * 32:(novo + d - 384) * 32 + 32] = s
    assert not any(r[DEST:DEST + len(t)]), 'destino ocupado'
    r[DEST:DEST + len(t)] = t
    r[p + 1:p + 3] = (0x8000 | DEST & 0x7FFF).to_bytes(2, 'little')
    r[b] = 0x80 | DEST >> 15
    r[p + 13:p + 15] = len(t).to_bytes(2, 'little')
    return r


if __name__ == '__main__':
    open(sys.argv[2], 'wb').write(aplica(bytearray(open(sys.argv[1], 'rb').read())))
