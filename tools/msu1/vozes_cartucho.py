"""Vozes do cartucho na velocidade do CD, com um ajuste fixo de graves e agudos. Nada é inventado acima do que a amostra tem.

uso: python3 tools/msu1/vozes_cartucho.py rom_jp_1994.sfc pasta_saida      (grava N.pcm das falas que não estão no CD)

As falas do CD e do cartucho são as mesmas gravações: a amostra de tom $0578 foi feita a 6000 Hz e a de $0350 a 4000 Hz,
mas o jogo as toca a 5681 e 3444 Hz. EQ6 e EQ4 são a diferença média (em energia, log) entre o CD e o cartucho nas falas
que existem nos dois.
"""
import os, struct, sys
import numpy as np
from scipy.signal import istft, resample_poly, stft
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkvozhq import dec, fo
H, W, HP = 16000, 512, 128
SEM_CD = [*range(9, 29), *range(39, 49), *range(56, 69), *range(80, 90), *range(119, 123), *range(145, 150)]
EQ6 = [-1.0163136582907164, -0.5774229647581227, -0.23878861373698046, -0.11291803002768987, -0.055821977137427356, 0.011223445464647902, 0.07248539012913097, 0.07778212623206562, 0.056953378287856724, 0.042739488218015736, 0.03198179199495089, -0.008439887648880616, -0.07808434405482109, -0.1577155197807845, -0.25032859473232383, -0.3201273873297349, -0.3401001157642045, -0.3261299149367282, -0.28819986955846216, -0.21283107057359174, -0.07592807146204164, 0.1890538140265392, 0.4835427087823183, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6]
EQ4 = [-1.162743233378341, -1.0614528322988013, -0.6946481071856504, -0.3499377262752377, -0.23742680148040873, -0.18886508752603307, -0.13303492905712325, -0.12829822804968707, -0.1387586895247403, -0.1349793050050525, -0.16570269310301633, -0.19049716809353676, -0.1737099418735584, -0.18005031616344588, -0.21521461472762077, -0.2587270779006061, -0.2474820216217695, -0.03856771025899189, 0.3097022210925635, 0.543099774141239, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6]
_e = np.r_[0, np.geomspace(150, 8000, 33)]; FQ = np.arange(W // 2 + 1) * H / W
_b = np.array([((FQ >= a) & (FQ < b)) if ((FQ >= a) & (FQ < b)).any() else np.abs(FQ - (a + b) / 2) < H / W / 1.9 for a, b in zip(_e[:-1], _e[1:])], float)
_c = np.array([(FQ * b).sum() / b.sum() for b in _b]); _i = np.array([np.interp(f, _c, np.arange(len(_c))) for f in FQ])

def nrm(x): v = np.abs(x); return x / np.sqrt((x[v > .02 * v.max()] ** 2).mean() + 1e-9) * .1

def reamostra(x, hz):
    """hz -> 16 kHz, sinc com janela."""
    t = np.arange(0, len(x) - 1, hz / H); k = np.arange(-24, 25); i = np.floor(t).astype(int); d = k[None] - (t - i)[:, None]
    return (np.pad(x, (24, 26))[(i[:, None] + k) + 24] * np.sinc(d) * np.cos(np.pi * d / 50) ** 2).sum(1)

def natural(x, hz, eq):
    """Amostra do cartucho (gravada a hz) -> 16 kHz com o ajuste fixo."""
    x = nrm(reamostra(x, hz)); q = np.array(eq); i = _i.astype(int); w = _i - i
    g = np.exp(.5 * (q[i] * (1 - w) + q[np.minimum(i + 1, len(q) - 1)] * w))[:, None]
    return istft(stft(x, H, nperseg=W, noverlap=W - HP)[2] * g, H, nperseg=W, noverlap=W - HP)[1][:len(x)]

def voz(r, n):
    o = fo(0x80, 0xF4D2) + 3 * (n - 1); a, b = struct.unpack('<HB', r[o:o + 3]); o = fo(b, a)
    c = r[o + 4:o + 6] == b'\x05\x78'; l = int.from_bytes(r[o + 6:o + 8], 'little')
    return natural(dec(r[o + 10:o + 10 + l]), 6000 if c else 4000, EQ6 if c else EQ4)

def grava(f, x):
    z = resample_poly(nrm(x), 441, 160); z = np.rint(z / np.abs(z).max() * 28000).astype('<i2')
    open(f, 'wb').write(b'MSU1\0\0\0\0' + np.repeat(z, 2).tobytes())

if __name__ == '__main__':
    r = open(sys.argv[1], 'rb').read(); os.makedirs(sys.argv[2], exist_ok=True)
    for n in SEM_CD: grava(os.path.join(sys.argv[2], f'{n}.pcm'), voz(r, n))
    print(len(SEM_CD), 'vozes')
