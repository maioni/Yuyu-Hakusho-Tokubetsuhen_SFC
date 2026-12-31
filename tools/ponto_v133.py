"""v13.3, introdução: ponto estreito dentro de palavra ("www.youtube.com", "etc.)"). O ponto normal já traz o espaço de fim de frase.
Usa o código $9A da fonte (letra vietnamita que os textos não têm). uso: ponto_v133.py rom.sfc (no lugar)"""
import sys
FONTE, LARG, TXT, PONTO, NOVO = 0x238000, 0x23B000, 0x320000, 0x81, 0x9A
p = sys.argv[1]; r = bytearray(open(p, 'rb').read()); fim = next(i for i in range(TXT, TXT + 0x4000) if not any(r[i:i + 64]))
z = r[TXT:fim]; assert NOVO not in z and r[LARG + PONTO] == 7
c = lambda a, b: a in range(0x00, 0x73) and b in [*range(0x00, 0x73), 0x89]          # letra antes; letra ou ")" depois
E = [i for i in range(1, len(z) - 1) if z[i] == PONTO and c(z[i - 1], z[i + 1]) and not (z[i + 1] < 0x1B and z[i - 1] >= 0x1B)]   # maiúscula depois = frase nova
for i in E: r[TXT + i] = NOVO
r[FONTE + NOVO * 64:FONTE + NOVO * 64 + 64] = r[FONTE + PONTO * 64:FONTE + PONTO * 64 + 64]; r[LARG + NOVO] = 5
open(p, 'wb').write(r); print('pontos estreitos:', len(E), [z[i - 3:i + 4].hex() for i in E])
