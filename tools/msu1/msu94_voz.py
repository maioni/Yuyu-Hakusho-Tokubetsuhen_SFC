"""MSU-1 "Vozes" para o Tokubetsu-hen (1994): as falas vêm do CD e a música fica no SPC.

uso: python3 tools/msu1/msu94_voz.py entrada.sfc saida.sfc
O MSU-1 toca um áudio de cada vez: por isso esta versão não tem a música em PCM (é a msu94.py).
Voz sem .pcm (personagens que não estão no CD) ou sem MSU-1: toca a amostra original no SPC.

Ganchos (JSL $80:FA37, "tocar a amostra de voz"):
  $80:FC50  fila de vozes da luta ($01F5,X = número da voz)  ->  voz_luta
  $89:F589  teste de som ($50 = número - 1)                  ->  voz_teste
Faixa MSU-1 = número da voz (1..149, ordem da tabela $80:F4D2).
"""
import sys
BANK, ORG = 0xEC, 0x8000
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

def build(r):
    a = Asm(); emit, br, at = a.emit, a.br, a.at
    at('luta'); emit('08 c230 48 da aff1017e 29ff00 aa bff5017e'); br(0x80, 'go')
    at('teste'); emit('08 c230 48 da a550 1a')
    at('go'); emit('29ff00'); br(0xF0, 'no')
    emit('aa e220')
    for reg, c in ((0x2002, 'S'), (0x2003, '-'), (0x2004, 'M')):
        emit('af' + L(reg) + f'c9{ord(c):02x}'); br(0xD0, 'no')
    emit('a900 8f072000 c220 8a 8f042000 e220')                             # nova voz corta a anterior (é o mesmo canal no SPC)
    at('wait'); emit('af002000 8940'); br(0xD0, 'wait')
    emit('8908'); br(0xD0, 'no')
    emit('a9ff 8f062000 a901 8f072000 c230 fa 68 28 6b')
    at('no'); emit('c230 fa 68 28 5c37fa80')
    a.link(); o = fo(BANK, ORG)
    assert not any(r[o:o + len(a.code)]), 'espaço do MSU-1 ocupado'
    r[o:o + len(a.code)] = a.code
    for bank, adr, name in ((0x80, 0xFC50, 'luta'), (0x89, 0xF589, 'teste')):
        o = fo(bank, adr); assert r[o:o + 4] == bytes.fromhex('2237fa80'), hex(adr)
        r[o:o + 4] = b'\x22' + le3(a.adr(name))
    return len(a.code)

if __name__ == '__main__':
    r = bytearray(open(sys.argv[1], 'rb').read())
    print('MSU-1:', build(r), 'bytes em', hex(BANK))
    open(sys.argv[2], 'wb').write(r)
