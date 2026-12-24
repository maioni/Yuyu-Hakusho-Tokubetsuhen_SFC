"""MSU-1 para o Tokubetsu-hen (1994): música em PCM de qualidade de CD, com o SPC original de reserva.

uso: python3 tools/msu1/msu94.py entrada.sfc saida.sfc
A ROM continua a funcionar igual sem MSU-1 (ou quando falta a faixa .pcm).

Ganchos:
  $80:FBCB  JSL $80:FA2B (toca a música n carregada em $80:FB78)  ->  JSL msu_play
  $80:FA59  fila "comando 0" (parâmetro $FF = parar a música)     ->  JML msu_stop
Faixa MSU-1 = índice da música + 1 (1..11).
"""
import sys
BANK, ORG = 0xEC, 0x8000
FLAG = 0x7FFE40                 # 1 = MSU-1 a tocar
ONCE = {0, 8}                   # abertura e fim de luta não repetem
NTRACK = 11
fo = lambda b, a: ((b & 0x7F) << 15) | (a & 0x7FFF)
le3 = lambda v: bytes([v & 255, (v >> 8) & 255, v >> 16])

def build(r):
    code = bytearray()
    lab = {}
    def here(): return BANK << 16 | (ORG + len(code))
    def emit(h): code.extend(bytes.fromhex(h.replace(' ', '')))
    def br(op, name): fix.append((len(code), name)); code.extend([op, 0])
    fix = []
    ctl = here(); emit(''.join('01' if i in ONCE else '03' for i in range(NTRACK)) + '00' * 5)
    # --- msu_play: A = id do SPC, $50 = índice da música
    lab['play'] = here()
    emit('08 c230 48 e220')                                  # PHP REP#30 PHA SEP#20
    emit('af022000 c953'); br(0xD0, 'nomsu')                 # "S"
    emit('af032000 c92d'); br(0xD0, 'nomsu')                 # "-"
    emit('af042000 c94d'); br(0xD0, 'nomsu')                 # "M"
    emit('c220 a550 29ff00 1a 8f042000 e220')                # faixa = n+1
    lab['wait'] = len(code)
    emit('af002000 8940'); br(0xD0, 'wait')                  # espera "audio busy"
    emit('8908'); br(0xD0, 'miss')                           # faixa ausente
    emit('a9ff 8f062000')                                    # volume 100%
    emit('c220 a550 29ff00 aa e220 bf' + le3(ctl).hex() + ' 8f072000')   # play / play+repeat
    emit('a901 8f' + le3(FLAG).hex())
    emit('c230 68 28 6b')                                    # não manda o SPC tocar
    lab['miss'] = len(code)
    emit('a900 8f072000 8f' + le3(FLAG).hex())
    lab['nomsu'] = len(code)
    emit('c230 68 28 5c2bfa80')                              # JML $80:FA2B (toca no SPC)
    # --- msu_stop: comando 0 da fila; $FF = parar a música
    lab['stop'] = here()
    emit('48 29ff00 c9ff00'); br(0xD0, 'skip')
    emit('e220 a900 8f072000 8f' + le3(FLAG).hex() + ' c220')
    lab['skip'] = len(code)
    emit('68 48 a90000 5c5dfa80')                            # PHA original; LDA #0; JML $80:FA5D
    for pos, name in fix:
        d = lab[name] - (pos + 2); assert -128 <= d < 128, name
        code[pos + 1] = d & 255
    o = fo(BANK, ORG)
    assert not any(r[o:o + len(code)]), 'espaço do MSU-1 ocupado'
    r[o:o + len(code)] = code
    o = fo(0x80, 0xFBCB); assert r[o:o + 4] == bytes.fromhex('222bfa80'); r[o:o + 4] = b'\x22' + le3(lab['play'])
    o = fo(0x80, 0xFA59); assert r[o:o + 4] == bytes.fromhex('48a90000'); r[o:o + 4] = b'\x5c' + le3(lab['stop'])
    return len(code)

if __name__ == '__main__':
    r = bytearray(open(sys.argv[1], 'rb').read())
    print('MSU-1:', build(r), 'bytes em', hex(BANK))
    open(sys.argv[2], 'wb').write(r)
