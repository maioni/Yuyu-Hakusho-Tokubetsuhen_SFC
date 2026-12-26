"""Monta o arquivo .msu com as vozes do CD em BRR, para a msu94_hq.py.

uso: python3 tools/msu1/mkvozhq.py pasta_dos_pcm rom_jp.sfc saida.msu [vozes, ex. 69-79]
Os PCM são os da versão Vozes (N.pcm, 44,1 kHz estéreo, N = número da voz).

.msu: em N*8, 'VZ' + posição (4 bytes) da voz N. Cada voz é uma lista de blocos como a do jogo
(tamanho, destino na memória do SPC, dados), terminada em 0. O áudio passa por uma fila circular
em $A000 (RING bytes): o último bloco BRR da volta leva a marca de repetir.
"""
import glob, os, re, struct, subprocess, sys
import numpy as np
HZ, RING = int(os.environ.get('HZ', 16000)), 902 * 9                      # o fim do espaço ($BFB8) é da rotina rápida da msu94_hq.py
fo = lambda b, a: ((b & 0x7F) << 15) | (a & 0x7FFF)

def dec(b):
    """BRR -> amostras de 15 bits, até a marca de fim."""
    p = q = 0; out = []
    for i in range(0, len(b) - 8, 9):
        r, f = b[i] >> 4, b[i] >> 2 & 3
        for k in range(16):
            n = b[i + 1 + k // 2] >> (0 if k & 1 else 4) & 15; n -= 16 * (n > 7)
            s = (n << r) >> 1
            s += (0, p + (-p >> 4), 2 * p + (-3 * p >> 5) - q + (q >> 4), 2 * p + (-13 * p >> 6) - q + (3 * q >> 4))[f]
            s = max(-16384, min(16383, s)); q, p = p, s; out.append(s)
        if b[i] & 1: break
    return np.array(out, float)

def original(r, n):
    o = fo(0x80, 0xF4D2) + 3 * (n - 1); a, b = struct.unpack('<HB', r[o:o + 3]); o = fo(b, a)
    assert r[o:o + 4] == bytes.fromhex('0200f811'); l, d = struct.unpack('<HH', r[o + 6:o + 10]); assert d == 0xA000
    return dec(r[o + 10:o + 10 + l])

def voz(pcm, ref, enc):
    x = subprocess.run(['ffmpeg', '-v', 'error', '-f', 's16le', '-ar', '44100', '-ac', '2', '-i', '-', '-ac', '1', '-ar', str(HZ), '-f', 'f32le', '-'],
                       input=pcm[8:], capture_output=True, check=True).stdout
    x = np.frombuffer(x, np.float32); x = x[:np.flatnonzero(np.abs(x) > 1e-3 * np.abs(x).max())[-1] + 1]
    rms = lambda v: np.sqrt((v[np.abs(v) > .02 * np.abs(v).max()] ** 2).mean())
    x = x * min(rms(ref) * 2 / rms(x), 30000 / np.abs(x).max())                         # mesmo volume da voz original
    b = bytearray(subprocess.run([enc], input=np.rint(x).astype('<i2').tobytes(), capture_output=True, check=True).stdout)
    for i in range(RING - 9, len(b) - 9, RING): b[i] |= 3
    tom = round(HZ * 0x578 / 5681)                                                         # $0578 toca a 5681 Hz (medido no DSP)
    out = struct.pack('<HH', 2, 0x11F8) + bytes([tom >> 8, tom & 255]) + struct.pack('<HHH', 2, 0x1192, 0xA000)
    for i in range(0, len(b), RING): out += struct.pack('<HH', len(b[i:i + RING]), 0xA000) + b[i:i + RING]
    return bytes(out) + b'\0\0', len(x) / HZ

if __name__ == '__main__':
    pasta, rom, saida = sys.argv[1:4]; lo, hi = map(int, (sys.argv[4] if len(sys.argv) > 4 else '1-149').split('-'))
    r = open(rom, 'rb').read(); enc = '/tmp/brrenc'
    subprocess.run(['gcc', '-O2', '-o', enc, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'brrenc.c')], check=True)
    ind, dados = bytearray(150 * 8), b''
    for f in sorted(glob.glob(os.path.join(pasta, '*.pcm'))):
        n = int(re.search(r'(\d+)\.pcm$', f)[1])
        if not lo <= n <= hi: continue
        v, s = voz(open(f, 'rb').read(), original(r, n), enc)
        ind[n * 8:n * 8 + 6] = b'VZ' + struct.pack('<I', len(ind) + len(dados)); dados += v
        print(n, round(s, 2), 's', len(v), 'bytes')
    open(saida, 'wb').write(ind + dados)
