"""Personagens secretos sempre liberados (1994): aplica as paletas alternativas com o código secreto
já ativo, sem precisar digitá-lo. L/R: paleta 1 -> paleta 2 -> transformação 1 -> transformação 2.

Uso: python3 tools/secretos/secretos94.py ROM_traduzida.sfc saida.sfc
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'paletas'))
import paletas94  # noqa: E402

if __name__ == '__main__':
    r = bytearray(open(sys.argv[1], 'rb').read())
    open(sys.argv[2], 'wb').write(paletas94.build(r, secretos=True))
