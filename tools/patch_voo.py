#!/usr/bin/env python3
"""1994: bola visível o voo todo (Rei Gan do Yusuke e golpe igual do Sensui, Rei Gan da Genkai, ↓+Y do Bui, lâmina de vento do Jin).
No original ela sai pela borda na metade da cena e a floresta segue vazia por 50 a 80 quadros. A duração da cena não muda.
Comandos do roteiro: 06 vx vy = velocidade, 56 ax ay = aceleração, 02 n = espera, 04 = camadas ligadas (1/256 de pixel por quadro).
uso: patch_voo.py rom.sfc   (altera no lugar; não mexe na soma de verificação)"""
import sys

H = bytes.fromhex
TROCAS = [  # (arquivo, original, novo)
    # Yusuke e Sensui: o trecho $85:899F-89DB é reescrito; cada altura (reta, alta, baixa) ganha a própria aceleração
    (0x28996, 'ae89', 'b189'), (0x2899D, 'c089', 'c689'),
    (0x2899F, '0600f000009e6d903c400000a2cf89' '32d4ff0600f060019e6d903c400000a2cf89' '3230000600f0a0fe9e6d903c500000' '020f56c00000000217041000' '00',
              '0600f200009e6d903c4000005618000000' '00' '32d4ff0600f260019e6d903c40000056'
              '1800fbff' '00' '3230000600f2a0fe9e6d903c5000005618000500' '00' '00'),
    # Genkai: baixa, alta e reta
    (0x2B6C8, '0600f600005650', '0680fa0000561a'), (0x2B6DB, '0600f600005650', '0680fa0000561a'), (0x2B6EF, '0600fb00015650', '0600fc5a00561a'),
    (0x2B707, '0600f600005650', '0680fa0000561a'), (0x2B71A, '0600f600ff5650', '0680faa0ff561a'), (0x2B73C, '0600f600005650', '0680fa0000561a'),
    # Bui
    (0x3A2BE, '06000400ff74fcff00000213', '06280276ff74feff00000224'), (0x3A2CF, '3e0002c0ff06000400fe0206', '3e0002ddff062802ebfe020c'),
    # Jin
    (0x38882, '3e8001f9ff', '3e8001fdff'), (0x3888B, '06000400ff5640', '068001a0ff5609'),
]


def aplica(r):
    for a, v, n in TROCAS:
        v, n = H(v), H(n.replace(' ', ''))
        assert len(v) == len(n) and r[a:a + len(v)] in (v, n), hex(a)
        r[a:a + len(v)] = n


if __name__ == '__main__':
    r = bytearray(open(sys.argv[1], 'rb').read())
    aplica(r)
    open(sys.argv[1], 'wb').write(r)
