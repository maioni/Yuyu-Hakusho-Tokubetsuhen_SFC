"""v13.3, enUS, Resultado do Torneio: separa "of your" e "If you". uso: textos_v133.py rom.sfc (no lugar)"""
import sys
import numpy as np
from textos_v132 import bloco, dec, enc, mapa

def main(p):
    r = bytearray(open(p, 'rb').read()); m = mapa(9)
    i = r.find(bloco('enUS', 'Tournament/end1_set.bin')); assert i > 0
    o = dec(r[i:i + 0x1200], m); L = o[36:51]; assert not L[:, 253:].any() and not L[:, 201:203].any(); L[:, 202:] = np.roll(L[:, 202:], 2, 1); r[i:i + 0x1200] = enc(o, bytes(r[i:i + 0x1200]), m)      # "your" 2 pixels para a direita
    i = 0x258000 + 2 * 0x1200; assert r[i + 0x200:i + 0x300] == bloco('enUS', 'Tournament/ending2_set.bin')[0x200:0x300]
    o = dec(r[i:i + 0x1200], m); L = o[19:29]; assert not L[:, 49:51].any(); L[:, :51] = np.roll(L[:, :51], -2, 1); r[i:i + 0x1200] = enc(o, bytes(r[i:i + 0x1200]), m)
    open(p, 'wb').write(r); print('of your / If you ok')

if __name__ == '__main__': main(sys.argv[1])
