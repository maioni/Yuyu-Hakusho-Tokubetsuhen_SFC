"""Teste de som (OPÇÕES > SOM > VOZ) com as vozes do .msu: usa a mesma fila de vozes da luta.

uso: python3 tools/msu1/som94.py rom.sfc saida.sfc      (ROM pronta, com ou sem MSU-1)
Antes a tela carregava a voz inteira da ROM ($80:F93A), que não sabe ler o .msu.

  $89:F3FB  laço da tela, a cada quadro     ->  passo  anda a fila ($80:FBD0); música, voz e saída esperam a carga acabar
  $89:F566  toca a voz n                    ->  fila ($80:FC72)
  $89:F502/F513  limite de FAIXA            ->  00-11 em vez de 00-09: 10 = vitória no Torneio (.pcm 11), 11 = encerramento (.pcm 12)
O botão A durante a carga fica guardado em PED e vale quando ela termina.
"""
import sys
from msu94_voz import Asm, L, fo, le3
ORG = 0xB200
PED, SIM = 0x7FFE54, 0x5A41
FAIXAS = bytes.fromhex('00010203040510060709 080a')                    # tabela de $89:F61F + as duas músicas que só tocavam no fim dos modos

def build(r):
    a = Asm(); e, br, at = a.emit, a.br, a.at
    adr = lambda n: le3(0xEC0000 | ORG + a.lab[n])
    at('passo'); e('22d0fb80 ae0002 adf101 cdf301'); br(0xF0, 'livre')
    e('e00000'); br(0xD0, 'espera')
    e('a570 898000'); br(0xF0, 'sem'); e(f'a9{SIM & 255:02x}{SIM >> 8:02x} 8f' + L(PED))
    at('sem'); e('a570 293fff 8570 18 6b')                                  # tira A e X deste quadro; o cursor continua livre
    at('espera'); e('38 6b')
    at('livre'); e('af' + L(PED) + '48 a90000 8f' + L(PED) + '68 e00000'); br(0xD0, 'ok')
    e(f'c9{SIM & 255:02x}{SIM >> 8:02x}'); br(0xD0, 'ok'); e('a570 098000 8570')
    at('ok'); e('18 6b')
    at('voz'); e('48 adf101 cdf301'); br(0xD0, 'v1'); e('9cea01')           # fila vazia: começa do estado 0
    at('v1'); e('68 5c72fc80')
    a.link(); o = fo(0xEC, ORG)
    assert not any(r[o:o + len(a.code)]), 'espaço ocupado'
    r[o:o + len(a.code)] = a.code
    def w(ad, old, new, bk=0x89):
        o = fo(bk, ad); old = bytes.fromhex(old); assert r[o:o + len(old)] == old and len(new) <= len(old), hex(ad)
        r[o:o + len(old)] = new.ljust(len(old), b'\xea')
    w(0xF3FB, 'ae00027c01f4', bytes.fromhex('4c6ff5'))
    w(0xF566, '3a85500a186550aabfd2f480a8bfd4f480e2208b48abc220223af980aba90100a201002237fa809c00021860',
      b'\x22' + adr('voz') + bytes.fromhex('9c00021860') + b'\x22' + adr('passo') + bytes.fromhex('b0037c01f41860') + FAIXAS)
    w(0xF502, 'c90a00', bytes([0xC9, len(FAIXAS), 0])); w(0xF512, 'a90900', bytes([0xA9, len(FAIXAS) - 1, 0]))
    w(0xF542, 'bd1ff6', b'\xbd' + (0xF566 + 20).to_bytes(2, 'little'))
    w(0x95EA, 'c90a00', bytes([0xC9, len(FAIXAS), 0]), 0xE0)               # desenho do número
    return len(a.code)

if __name__ == '__main__':
    r = bytearray(open(sys.argv[1], 'rb').read())
    print('teste de som:', build(r), 'bytes')
    c = sum(r[:0x7FDC]) + 510 + sum(r[0x7FE0:]) & 0xFFFF; r[0x7FDC:0x7FE0] = (c ^ 0xFFFF).to_bytes(2, 'little') + c.to_bytes(2, 'little')
    open(sys.argv[2], 'wb').write(r)
