#!/usr/bin/env python3
"""Seleção 1J vs 2J: o marcador "2" do jogador 2 usa a paleta 1 (azul, como no original japonês) em vez da 0 (vermelha).
Em write_mark (code.asm) `LDA #$2305` vira `LDA #$2705` (bit de paleta). uso: marca_2j.py <rom>"""
import sys
r=bytearray(open(sys.argv[1],'rb').read())
i=r.find(bytes.fromhex('AD1010D005A90523'))
assert i>=0 and r.count(bytes.fromhex('AD1010D005A90523'))==1,'trecho nao encontrado'
r[i+7]=0x27
open(sys.argv[1],'wb').write(r)
