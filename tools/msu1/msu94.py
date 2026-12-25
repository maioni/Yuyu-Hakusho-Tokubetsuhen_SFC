"""MSU-1 para o Tokubetsu-hen (1994): música em PCM, com o SPC original de reserva.

uso: python3 tools/msu1/msu94.py entrada.sfc saida.sfc
Sem MSU-1 (ou sem a faixa .pcm) o jogo toca a música do SPC como sempre.

Ganchos:
  $80:FB78  carrega a música n e toca      ->  msu_up: cala o MSU-1 durante a carga
  $80:FBCB  JSL $80:FA2B no fim da carga   ->  msu_song: guarda a faixa da música n
  $80:FA2B  "tocar id" (fila do SPC)       ->  msu_cmd: 01/13 = música carregada, 10 = Subspace; outros ids ficam no SPC
  $80:FA65  fade (80 = lento, 90 = rápido) ->  msu_fade
  $80:FA59  FF = parar                     ->  msu_stop
  $80:8241  NMI                            ->  passo do fade
Faixas 1..10 = números 00..09 do teste de som + 1; 11 e 12 = músicas de campeonato (só no torneio).
"""
import sys
BANK, ORG = 0xEC, 0x8000
FLAG, CUR, VOL, STEP = (0x7FFE40 + 2 * i for i in range(4))
ONCE = {1, 9}                        # abertura e fim de luta não repetem
TRACK = (1, 2, 3, 4, 5, 6, 8, 9, 11, 10, 12)   # índice interno da música ($80:FB78) -> faixa; o teste de som usa a tabela $89:F61F
SUBSPACE = 7                         # id 10 do SPC: música que já está no banco de sons
fo = lambda b, a: ((b & 0x7F) << 15) | (a & 0x7FFF)
le3 = lambda v: bytes([v & 255, (v >> 8) & 255, v >> 16])
L = lambda v: le3(v).hex()

class Asm:
    def __init__(s): s.code = bytearray(); s.lab = {}; s.fix = []
    def emit(s, h): s.code.extend(bytes.fromhex(h.replace(' ', '')))
    def br(s, op, name): s.fix.append((len(s.code), name)); s.code.extend([op, 0])
    def at(s, name): s.lab[name] = len(s.code)
    def adr(s, name): return BANK << 16 | (ORG + s.lab[name])
    def link(s):
        for pos, name in s.fix:
            d = s.lab[name] - (pos + 2); assert -128 <= d < 128, name
            s.code[pos + 1] = d & 255

def start(a, ok, fail):
    """X (16 bits) = faixa; entra com A/X de 16 bits, sai com A de 8 bits em ok/fail."""
    a.emit('e220')
    for r, c in ((0x2002, 'S'), (0x2003, '-'), (0x2004, 'M')):
        a.emit('af' + L(r) + f'c9{ord(c):02x}'); a.br(0xD0, fail)
    a.emit('c220 8a 8f042000 e220')
    a.at('wait'); a.emit('af002000 8940'); a.br(0xD0, 'wait')
    a.emit('8908'); a.br(0xD0, fail)                                        # faixa .pcm em falta
    a.emit('c220 a90000 8f' + L(STEP) + ' a900ff 8f' + L(VOL) + ' e220 a9ff 8f062000')
    a.emit('bf' + L(a.ctl - 1) + ' 8f072000 a901 8f' + L(FLAG)); a.br(0x80, ok)

def nmi(a):
    """Fade do MSU-1, um passo por quadro (no NMI, no lugar de LDA #0 / TCD)."""
    a.at('nmi'); a.emit('af' + L(STEP)); a.br(0xF0, 'nd')
    a.emit('af' + L(VOL) + ' 38 ef' + L(STEP)); a.br(0x90, 'ne')
    a.emit('8f' + L(VOL) + ' eb e220 8f062000 c220'); a.br(0x80, 'nd')
    a.at('ne'); a.emit('e220 a900 8f062000 8f072000 8f' + L(FLAG) + ' c220 a90000 8f' + L(STEP))
    a.at('nd'); a.emit('a90000 5b 6b')

def apply(r, a, hooks):
    a.link(); o = fo(BANK, ORG)
    assert not any(r[o:o + len(a.code)]), 'espaço do MSU-1 ocupado'
    r[o:o + len(a.code)] = a.code
    for adr, old, op, name in hooks:
        new = bytes([op]) + le3(a.adr(name)); o = fo(0x80, adr)
        assert r[o:o + 4] == bytes.fromhex(old), hex(adr)
        r[o:o + 4] = new
    return len(a.code)

def build(r):
    a = Asm(); emit, br, at = a.emit, a.br, a.at
    at('ctl'); a.ctl = a.adr('ctl'); emit(''.join('01' if i in ONCE else '03' for i in range(1, len(TRACK) + 2)))
    at('map'); emit(''.join(f'{t:02x}' for t in TRACK) + '00')
    quiet = 'a900 8f072000 8f' + L(FLAG)
    at('up'); emit('08 e220 48' + quiet + ' 68 28 08 8b da 5a 5c7cfb80')
    at('song'); emit('08 c230 48 da a550 29ff00 aa bf' + L(a.adr('map')) + ' 29ff00 8f' + L(CUR) + ' fa 68 28 5c2bfa80')
    at('cmd'); emit('08 c230 48 da c90100'); br(0xF0, 'cur')
    emit('c91300'); br(0xF0, 'cur')
    emit('c91000'); br(0xD0, 'no')
    emit(f'a9{SUBSPACE:02x}00'); br(0x80, 'go')
    at('cur'); emit('af' + L(CUR))
    at('go'); emit('aa')
    start(a, 'ok', 'no')
    at('ok'); emit('c230 fa 68 28 6b')                                     # o SPC não recebe o pedido: fica calado
    at('no'); emit('e220' + quiet + ' c230 fa 68 28 48 a90200 5c2ffa80')
    at('fade'); emit('08 c230 48 da c99000 a28002'); br(0x90, 'f1')
    emit('a20019')
    at('f1'); emit('af' + L(FLAG) + ' 29ff00'); br(0xF0, 'f2')
    emit('8a 8f' + L(STEP))
    at('f2'); emit('fa 68 28 48 a90600 5c69fa80')
    at('stop'); emit('08 c230 48 29ff00 c9ff00'); br(0xD0, 's1')
    emit('e220' + quiet + ' c220')
    at('s1'); emit('68 28 48 a90000 5c5dfa80')
    nmi(a)
    return apply(r, a, ((0xFB78, '088bda5a', 0x5C, 'up'), (0xFBCB, '222bfa80', 0x22, 'song'), (0xFA2B, '48a90200', 0x5C, 'cmd'),
                        (0xFA65, '48a90600', 0x5C, 'fade'), (0xFA59, '48a90000', 0x5C, 'stop'), (0x8241, 'a900005b', 0x22, 'nmi')))

if __name__ == '__main__':
    r = bytearray(open(sys.argv[1], 'rb').read())
    print('MSU-1:', build(r), 'bytes em', hex(BANK))
    open(sys.argv[2], 'wb').write(r)
