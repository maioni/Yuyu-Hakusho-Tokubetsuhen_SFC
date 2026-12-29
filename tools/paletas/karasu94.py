"""Karasu transformado (sem máscara) na seleção do Tokubetsu-hen, sobre a ROM pronta (último passo antes do checksum).

R sobre o Karasu: normal -> cor 2 -> transformado -> transformado cor 2 -> normal. L: o contrário.
O jogo já tem a forma inteira (estado $28 em $0E1A): aqui ela ganha retrato, imagem do VS e fica fixa até o fim da luta.

Uso: python3 tools/paletas/karasu94.py ROM.sfc saida.sfc
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import paletas94 as P  # noqa: E402
from paletas94 import fo, le  # noqa: E402

ARTE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'karasu94.bin')   # 1024 retratos originais, 1024 com o Karasu novo, 64 paletas, VS comprimido
EXT, DADOS, ENT = 0x9100, 0xA000, 0xF930       # $EE código, $EE dados, $89 entrada da tabela do VS
ORIG = {0x89e42c: 'aff8ff7ef018', 0x89cf2b: '9d180ee00000', 0x89d81e: 'da5a8550', 0x89cfa1: 'a9ffff8d1210'}


def build(r):
    arte = open(ARTE, 'rb').read()
    # refaz o código das paletas com as chamadas do Karasu
    base = fo(P.BANK, 0x8000)
    for e, h in ORIG.items():
        h = bytes.fromhex(h)
        r[fo(e >> 16, e & 0xffff):fo(e >> 16, e & 0xffff) + len(h)] = h
    r[base:base + 0x1000] = bytes(0x1000)

    def extra(a, V, L):
        F, Fd = V['F'], V['Fd']
        # troca: X = cursor; só no Karasu (célula $14): liga/desliga a forma
        a(L('troca'), 'bd4802 c91400', ('b', 0xf0, 'tk'), '60', L('tk'), 'bf' + F + ' 490100 9f' + F + ' 60')
        # poe: retratos $E0-$FF (Karasu e o vizinho Bui) na fila de transferência do jogo ($0C80, 6 entradas de 10 bytes,
        # tamanho por último): saem no mesmo apagamento de tela que as cores e os sprites
        a(L('poe'), 'da 5a a0' + le(DADOS).hex() + ' af' + Fd, ('b', 0xf0, 'p0'), 'a0' + le(DADOS + 1024).hex(),
          L('p0'), 'a20000', L('pf'), 'bd800c', ('b', 0xf0, 'pv'), '8a 18 690a00 aa e03c00', ('b', 0x90, 'pf'), 'a23200',
          L('pv'), '98 9d820c a9ee00 9d840c a92e01 9d860c a91880 9d880c a90004 9d800c a90100 8d2001 7a fa 60')
        # volta: repinta a célula A; se o outro cursor está nela, com a escolha dele
        a(L('volta'), 'da 48 8a 490200 aa 68 dd4802', ('b', 0xf0, 'v1'), 'fa da', L('v1'), ('j', 'pinta'), 'fa 60')
        # mov ($89:E47E): o cursor X vai para a célula A. A que ele deixa mostra a escolha do outro, se ele está lá; a nova mostra a sua
        a(L('mov'), '48 bd4802 48 a303 9d4802 8a 490200 aa a301 dd4802', ('b', 0xd0, 'm1'), ('j', 'pinta'),
          L('m1'), '8a 490200 aa 68 68 48', ('j', 'pinta'), '68 a97000 6b')
    extra.paletas = arte[2048:2112]
    r = P.build(r, secretos=True, extra=extra)
    # tudo que muda depois do $9000 do secretos94 (flag do código) continua como estava
    d = fo(P.BANK, DADOS)
    assert not any(r[d:d + len(arte)])
    r[d:d + 2048] = arte[:2048]
    vs = arte[2112:]
    r[d + 2048:d + 2048 + len(vs)] = vs
    G = le(P.VAR + 0x22, 3).hex()
    e = fo(0x89, ENT)
    assert set(r[e:e + 9]) in ({0xff}, {0})
    r[e:e + 9] = bytes.fromhex('b4ff9a') + le(DADOS + 2048) + bytes([P.BANK]) + r[fo(0x89, 0xcbc2) + 6:fo(0x89, 0xcbc2) + 9]
    o = fo(0x89, 0xe47e)
    assert r[o:o + 6].hex() == '9d4802a97000'
    r[o:o + 6] = b'\x22' + le(extra.lab['mov']) + bytes([P.BANK]) + b'\xea\xea'
    a, L = P.Asm(EXT), P.L
    # imagem do VS: $0216/$0218 = estado escolhido
    a(L('vs'), 'a8 be49cb c01200', ('b', 0xd0, 'vf'), 'a554 c90405', ('b', 0xd0, 'v2'), 'ad1602', ('b', 0x80, 'vt'),
      L('v2'), 'ad1802', L('vt'), 'c92800', ('b', 0xd0, 'vf'), 'a2' + le(ENT).hex(), L('vf'), '6b')
    # início da luta ($80:A068): estado $28 usa os desenhos sem máscara
    a(L('ini'), '8b be1a0e e02800', ('b', 0xd0, 'i1'), '8a 99180e', L('i1'), '5c6ca080')
    # fim do efeito de transformação ($82:E715): quem escolheu a forma na seleção não volta
    a(L('rev'), 'da be1a0e e02800', ('b', 0xd0, 'r1'), '98 eb 29ff00 aa bf' + G, ('b', 0xf0, 'r2'), 'fa 5c0fe782',
      L('r2'), 'be1a0e', L('r1'), '5c19e782')
    # entrada na seleção do combate livre ($89:B446): a cor e a forma da luta anterior não voltam escondidas
    a(L('lim'), '9c120e 9c1210 a90000', *['8f' + le(P.VAR + x, 3).hex() for x in (0, 2, 4, 6, 0x1e, 0x20)], '6b')
    code, lab = a.build()
    x = fo(P.BANK, EXT)
    assert not any(r[x:x + len(code)])
    r[x:x + len(code)] = code
    for end, orig, op, k, resto in ((0x89cabf, 'a8be49cb8650', 0x22, 'vs', '8650'), (0x80a068, '8bbe1a0e', 0x5c, 'ini', ''), (0x82e715, 'dabe1a0e', 0x5c, 'rev', ''),
                                     (0x89b446, '9c120e9c1210', 0x22, 'lim', 'eaea')):
        o = fo(end >> 16, end & 0xffff)
        assert r[o:o + len(orig) // 2].hex() == orig, hex(end)
        r[o:o + len(orig) // 2] = bytes([op]) + le(lab[k]) + bytes([P.BANK]) + bytes.fromhex(resto)
    # checksum
    r[0x7fdc:0x7fe0] = b'\xff\xff\0\0'
    s = sum(r) & 0xffff
    r[0x7fdc:0x7fe0] = le(s ^ 0xffff) + le(s)
    return r


if __name__ == '__main__':
    r = bytearray(open(sys.argv[1], 'rb').read())
    open(sys.argv[2], 'wb').write(build(r))
