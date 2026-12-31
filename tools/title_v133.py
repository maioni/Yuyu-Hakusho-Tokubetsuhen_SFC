"""v13.3, ptBR, tela de título: PRESSIONE START 1 pixel para baixo, na mesma altura do inglês e do original. uso: title_v133.py rom.sfc (no lugar)"""
import struct, sys
import numpy as np
BASE = 0x318140                                       # código, 0x4000 bytes de tiles e 0x800 de mapa (tools/title/orig_logo.py)

def abre(d): b = np.unpackbits(np.frombuffer(d, 'u1').reshape(2, 8, 2, 1), axis=3); return b[0, :, 0] | b[0, :, 1] << 1 | b[1, :, 0] << 2 | b[1, :, 1] << 3
def fecha(t): return b''.join(bytes([np.packbits(l >> p & 1)[0], np.packbits(l >> p + 1 & 1)[0]]) for p in (0, 2) for l in t)

ESP = {0: lambda t: t, 0x4000: lambda t: t[:, ::-1], 0x8000: lambda t: t[::-1], 0xC000: lambda t: t[::-1, ::-1]}

def main(p):
    r = bytearray(open(p, 'rb').read()); n = r.index(bytes.fromhex('5c2bd180'), BASE) + 4; assert n < BASE + 96
    S = bytearray(r[n:n + 0x4000]); M = list(struct.unpack('<1024H', r[n + 0x4000:n + 0x4800])); L = range(28 * 32, 30 * 32)
    P = {M[i] & ~1023 for i in L if M[i] & 1023}; assert len(P) == 1; attr = P.pop()
    I = np.vstack([np.hstack([abre(S[(M[y * 32 + x] & 1023) * 32:][:32]) if M[y * 32 + x] & 1023 else np.zeros((8, 8), 'u1') for x in range(32)]) for y in (28, 29)])
    assert I[0].any() and not I[14:].any(); I = np.roll(I, 1, 0)
    fora = {M[i] & 1023 for i in range(1024) if i not in L}; livre = [t for t in sorted({M[i] & 1023 for i in L}) if t not in fora and t]; ids = {}
    for i in L:
        y, x = divmod(i - 28 * 32, 32); t = I[y * 8:y * 8 + 8, x * 8:x * 8 + 8]
        if not t.any(): M[i] = 0; continue
        k = next((k for k in ESP if fecha(ESP[k](t)) in ids), 0); b = fecha(ESP[k](t))      # espelhar economiza tiles: em 38 não cabia
        if b not in ids: ids[b] = livre.pop(0); S[ids[b] * 32:ids[b] * 32 + 32] = b
        M[i] = attr | k | ids[b]
    r[n:n + 0x4000] = S; r[n + 0x4000:n + 0x4800] = struct.pack('<1024H', *M); open(p, 'wb').write(r); print('título ok:', len(ids), 'tiles, sobraram', len(livre))

if __name__ == '__main__': main(sys.argv[1])
