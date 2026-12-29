"""Paletas alternativas na seleção (1994): L/R alternam a paleta do lutador sob o cursor.

Ciclo com R: paleta 1 -> paleta 2 -> transformação paleta 1 -> transformação paleta 2 -> paleta 1. L: o contrário.
A transformação só entra no ciclo com o código secreto ativo (ou sempre, com secretos=True).
A paleta 2 é a variante que o jogo já usa quando os dois escolhem o mesmo lutador
($0E12/$1012 = FFFF -> $81:84FC + 0x20). Mesmo lutador com a mesma paleta: o jogador 2 recebe a outra.

Uso: python3 tools/paletas/paletas94.py ROM_traduzida.sfc saida.sfc
"""
import sys

BANK = 0xEE                     # banco livre na ROM expandida da tradução ($EE:8000 = arquivo 0x370000)
VAR = 0x7FFE00                  # WRAM sem uso (zerada no boot); +X: paleta escolhida (0/1); +4+X: célula onde foi escolhida (X = 0 P1, 2 P2)
TRANSF = {0x06: 0x24, 0x0a: 0x26, 0x1a: 0x28}            # célula ($0248) -> célula da transformação
FLAG = {0x24: 0x0240, 0x26: 0x0242, 0x28: 0x0244}        # liga o retrato da transformação no lugar do base


def fo(b, a):
    return ((b & 0x7f) << 15) | (a & 0x7fff)


def le(v, n=2):
    return bytes((v >> (8 * i)) & 255 for i in range(n))


class Asm:
    """bytes + rótulos; ('b', op, rótulo) = desvio relativo de 8 bits; ('l', op, rótulo) = operando longo"""
    def __init__(self, org):
        self.org, self.items = org, []

    def __call__(self, *xs):
        for x in xs:
            self.items.append(bytes.fromhex(x.replace(' ', '')) if isinstance(x, str) else x)
        return self

    def build(self):
        pos, labels = self.org, {}
        for it in self.items:
            if isinstance(it, tuple) and it[0] == ':':
                labels[it[1]] = pos
            else:
                pos += len(it) if isinstance(it, bytes) else {'b': 2, 'j': 3, 'J': 3}.get(it[0], 4)
        out, pos = bytearray(), self.org
        for it in self.items:
            if isinstance(it, bytes):
                out += it
            elif it[0] == 'b':
                off = labels[it[2]] - (pos + 2)
                assert -128 <= off < 128, it
                out += bytes([it[1], off & 255])
            elif it[0] in 'jJ':
                out += (b'\x20' if it[0] == 'j' else b'\x4c') + le(labels[it[1]] & 0xffff)
            elif it[0] == 'l':
                out += bytes([it[1]]) + le(labels[it[2]] & 0xffff) + bytes([BANK])
            else:
                continue
            pos = self.org + len(out)
        return bytes(out), labels


def L(name):
    return (':', name)


MOLDURA = 0x3BBF                                     # dourado claro (BGR555): o branco dos olhos usa a mesma cor
RETRATOS = 0x7FAB7                                   # paletas 0-3 dos retratos da seleção (16 cores cada)


def w16(r, o):
    return r[o] | r[o + 1] << 8


def retratos_pal2(r):
    """paleta de cada retrato (células 1-20) com as cores da paleta 2 do lutador: cada cor do retrato
    que coincide (±2 por canal) com uma cor da paleta 1 do lutador vira a cor correspondente da paleta 2"""
    ch = lambda c: (c & 31, (c >> 5) & 31, (c >> 10) & 31)
    tbl, orig = bytearray(21 * 32), bytearray(21)
    for c in range(1, 21):
        e = r[fo(0x89, 0xd8cf) + 5 * c:fo(0x89, 0xd8cf) + 5 * c + 2]
        p = (e[1] >> 1) & 7
        orig[c] = p
        base = [w16(r, RETRATOS + 32 * p + 2 * i) for i in range(16)]
        pi = r[fo(0x89, 0xcf63) + c - 1] // 2
        q = fo(r[0x84fe + 3 * pi], w16(r, 0x84fc + 3 * pi))
        n = [w16(r, q + 2 * i) for i in range(16)]
        al = [w16(r, q + 0x20 + 2 * i) for i in range(16)]
        new = list(base)
        for i in range(1, 16):
            j = min(range(1, 16), key=lambda j: max(abs(x - y) for x, y in zip(ch(base[i]), ch(n[j]))))
            if max(abs(x - y) for x, y in zip(ch(base[i]), ch(n[j]))) <= 2 and n[j] != al[j]:
                d = [x - y for x, y in zip(ch(base[i]), ch(n[j]))]
                k = [min(31, max(0, x + y)) for x, y in zip(ch(al[j]), d)]
                new[i] = k[0] | k[1] << 5 | k[2] << 10
        new[1] = MOLDURA                               # cor 1 = moldura branca do retrato -> dourada: sinal da paleta 2
        tbl[32 * c:32 * c + 32] = b''.join(le(x) for x in new)
    return bytes(tbl), bytes(orig)


def build(r, secretos=False, extra=None):
    a = Asm(0x8000)
    v, c = le(VAR, 3).hex(), le(VAR + 4, 3).hex()
    # Karasu transformado (karasu94.py): F = forma ligada na seleção, G = luta com a forma fixa (+0 P1, +2 P2)
    # Fd = forma do retrato que está sendo pintado
    F, G, Fd = (le(VAR + x, 3).hex() for x in (0x1e, 0x22, 0x26))
    # ---- L/R: chamado em $89:E42C com X = cursor (0/2), Y = registro da célula; volta C=1 para refazer
    if secretos:                                                   # transformações liberadas sem código
        a(L('lr'), 'a9ffff 8ff8ff7e')
    else:
        a(L('lr'))
    a('a552 893000', ('b', 0xd0, 'tem'), '18 6b')
    a(L('tem'), 'bd4802 df' + c, ('b', 0xf0, 'mesma'),
      'a90000 9f' + v, *(['9f' + F] if extra else []), ' bf' + c, ('j', 'volta' if extra else 'pinta'),   # célula nova: devolve a cor da anterior
      'bd4802 9f' + c)
    a(L('mesma'), 'a552 892000', ('b', 0xf0, 'frente'), ('J', 'tras'))
    a(L('frente'), 'bf' + v, ('b', 0xd0, 'era2'),
      'a90100 9f' + v + ' bd4802', ('j', 'pinta'), ('b', 0x80, 'fim'))   # paleta 1 -> 2 (retrato recolorido)
    a(L('era2'), 'a90000 9f' + v, *([('j', 'troca')] if extra else []), ' bd4802', ('j', 'pinta'))          # paleta 2 -> 1 (+ transformação)
    if not secretos:
        a('aff8ff7e', ('b', 0xf0, 'fim'))                            # só com o código secreto
    a('da bd4802 aa', ('l', 0xbf, 'nxt'), '29ff00 c9ff00', ('b', 0xf0, 'fimx'),
      '48',                                                          # PHA nova célula
      ('l', 0xbf, 'flg'), ('b', 0xf0, 'semflag'), 'aa a90000 9d0000')  # célula de saída era transformação
    a(L('semflag'), '68 fa 9d4802 9f' + c, ('b', 0x80, 'fim'))
    a(L('fimx'), 'fa')
    a(L('fim'), 'a552 29cfff 8552 38 6b')                            # consome L/R; refaz com a nova célula
    # L: paleta 2 -> 1 na mesma célula; paleta 1 -> paleta 2 da outra forma (ou do próprio, se não tem forma)
    a(L('tras'), 'bf' + v, ('b', 0xf0, 'tras1'), 'a90000 9f' + v, ('b', 0x80, 'trasp'))
    a(L('tras1'), 'a90100 9f' + v, *([('j', 'troca')] if extra else []))
    if not secretos:
        a('aff8ff7e', ('b', 0xf0, 'trasp'))
    a('da bd4802 aa', ('l', 0xbf, 'nxt'), '29ff00 c9ff00', ('b', 0xf0, 'trasx'), '48',
      ('l', 0xbf, 'flg'), ('b', 0xf0, 'trass'), 'aa a90000 9d0000')
    a(L('trass'), '68 fa 9d4802 9f' + c, ('b', 0x80, 'trasp'))
    a(L('trasx'), 'fa')
    a(L('trasp'), 'bd4802', ('j', 'pinta'), ('J', 'fim'))
    # ---- pinta: A = célula ($0248), X = cursor; paleta 2 -> retrato usa a paleta de objeto 4 (X=0) / 6 (X=2)
    t_v, t_p, t_o = le(0x7FFE0C, 3).hex(), le(0x7FFE0E, 3).hex(), le(0x7FFE10, 3).hex()
    a(L('pinta'), 'da 5a 48')
    if extra:                                                      # o retrato mostra a escolha deste jogador: outra célula = cor e forma normais
        a('df' + c, ('b', 0xf0, 'dele'), 'a90000 8f' + Fd, ('b', 0x80, 'pv0'), L('dele'), 'bf' + F + ' 8f' + Fd)
    a('bf' + v, L('pv0'), '8f' + t_v + ' 8a 18 690400 8f' + t_p,
      '68 4a c90100', ('b', 0xb0, 'pc1'), ('J', 'pout'))
    a(L('pc1'), 'c91500', ('b', 0x90, 'pc2'), ('J', 'pout'))
    a(L('pc2'), '48 0a 0a 0a 0a 0a 18 691605 8f' + t_o)
    if extra:                                                      # Karasu transformado: paletas 21 e 22
        a('a301 c90a00', ('b', 0xd0, 'nkar'), ('j', 'poe'), 'af' + Fd, ('b', 0xf0, 'nkar'), '68 af' + t_v + ' 18 691500', ('b', 0x80, 'pcal'))
    a(L('nkar'), 'af' + t_v, ('b', 0xf0, 'prest'), '68')
    a(L('pcal'), '0a 0a 0a 0a 0a aa af' + t_p + ' 0a 0a 0a 0a 0a 18 690009 a8')
    a(L('pcp'), ('l', 0xbf, 'rtbl'), 'da bb 9f00007e fa e8 e8 c8 c8 8a 291f00', ('b', 0xd0, 'pcp'),
      'af' + t_p + ' 0a 0a 0a 0a 0a 18 690001 c5bc', ('b', 0xb0, 'pd1'), '85bc')
    a(L('pd1'), '18 692000 c5be', ('b', 0x90, 'pd2'), '85be')
    a(L('pd2'), 'af' + t_p + ' 0a', ('b', 0x80, 'pset'))
    a(L('prest'), '68 aa', ('l', 0xbf, 'rorig'), '29ff00 0a')
    a(L('pset'), '8f' + t_v + ' af' + t_o + ' aa e220 bd0000 29f1 0f' + t_v + ' 9d0000 c220')
    a(L('pout'), '7a fa 60')
    # ---- confirmação: $89:CF2B (STA $0E18,X ; CPX #0), X = 0 (P1) ou $200 (P2), A = slot
    a(L('conf'), '9d180e 48 da 8a eb 29ff00 aa',                     # X = 0 / 2
      *(['a90000 9f' + G] if extra else []),
      'bd5002 df' + c, ('b', 0xd0, 'p1'),
      *(['bf' + F, ('b', 0xf0, 'semk'), 'a90100 9f' + G + ' da a303 aa a92800 9d1a0e fa', L('semk')] if extra else []),
      'bf' + v, ('b', 0xf0, 'p1'), 'a9ffff', ('b', 0x80, 'p2'))
    a(L('p1'), 'a90000')
    a(L('p2'), 'fa 9d120e 68 e00000 6b')
    # ---- mesmo lutador ($89:CFA1): o P2 recebe a paleta que o P1 não usa
    a(L('igual'), 'ad120e 49ffff 8d1210 6b')
    # ---- retratos pequenos: $89:D81E monta os objetos a partir da lista $0250 (atributo do objeto em Y+$12).
    # O retrato do lutador escolhido com a paleta 2 recebe a cor recolorida numa paleta de objeto livre na tela:
    #   chave do torneio (chamada de $89:BB98): entrada 0 = P1, 1 = P2, paleta 5
    #   ordem das equipes ($89:B6CB) e ordem definida ($89:B7EB): 1a metade = P1, 2a = P2, paleta 4
    # shortcut: uma paleta livre por tela -> se P1 e P2 usam paleta 2, só o P1 aparece; outras telas sem mudança.
    h = lambda x: le(x, 3).hex()
    t_n, t_r, t_b, t_o, t_m, t_c = (h(0x7FFE12 + 2 * i) for i in range(6))
    c2 = h(VAR + 4)
    a(L('brk'), 'da 5a 8550 8f' + t_n + ' a305 8f' + t_r + ' a95002 8552 e8 8654')
    a(L('bl'), 'b252 e652 e652 29ff00 855a 4a 18 655a 655a 6554 aa',
      'bd0000 991100 bd0200 991300 bd0300 991400 a9ffff 991a00 98 18 692000 a8 c650', ('b', 0xd0, 'bl'))
    a('af' + t_r + ' c99abb', ('b', 0xd0, 'bt2'),
      'a9a009 8f' + t_b + ' a90a00 8f' + t_o + ' a90000 8f' + t_m, ('b', 0x80, 'bgo'))
    a(L('bt2'), 'c9cdb6', ('b', 0xf0, 'bt3'), 'c9edb7', ('b', 0xf0, 'bt3'), ('J', 'bdone'))
    a(L('bt3'), 'a98009 8f' + t_b + ' a90800 8f' + t_o + ' a90100 8f' + t_m)
    a(L('bgo'), '7a 5a a20000')
    a(L('bp'), '8a 4a cf' + t_n, ('b', 0x90, 'bp1'), ('J', 'bdone'))
    a(L('bp1'), 'af' + t_m, ('b', 0xd0, 'bm1'), 'e00400', ('b', 0x90, 'bp2'), ('J', 'bdone'))
    a(L('bp2'), '8a', ('b', 0x80, 'bpl'))
    a(L('bm1'), '8a cf' + t_n + ' a90000', ('b', 0x90, 'bpl'), 'a90200')
    a(L('bpl'), 'da aa e00200', ('b', 0xd0, 'bq'), 'af' + v, ('b', 0xd0, 'bskip'))   # P1 já ocupa a paleta
    a(L('bq'), 'bf' + v, ('b', 0xf0, 'bskip'), 'bf' + c2 + ' 8f' + t_c + ' fa da',
      'bd5002 29ff00 cf' + t_c, ('b', 0xd0, 'bskip'), 'fa bd5002 29ff00', ('j', 'mark'),
      'af' + t_m, ('b', 0xd0, 'bnx'), 'a9ffff 9dd002', ('b', 0x80, 'bnx'))   # torneio: $02D0,X = paleta 2 na luta
    a(L('bskip'), 'fa')
    a(L('bnx'), '98 18 692000 a8 e8 e8', ('J', 'bp'))
    a(L('bdone'), '7a fa 5c62d889')                                   # JML $89:D862 (RTS original)
    a(L('mark'), '5a da 4a 0a 0a 0a 0a 0a aa af' + t_b + ' a8')
    a(L('mk'), ('l', 0xbf, 'rtbl'), 'da bb 9f00007e fa e8 e8 c8 c8 8a 291f00', ('b', 0xd0, 'mk'),
      'af' + t_b + ' 38 e90008 cfbc007e', ('b', 0xb0, 'mk1'), '8fbc007e')
    a(L('mk1'), '18 692000 cfbe007e', ('b', 0x90, 'mk2'), '8fbe007e')
    a(L('mk2'), 'fa 7a e220 b91200 29f1 0f' + t_o + ' 991200 c220 60')
    nxt = bytearray([0xff, 0]) * 24                                  # índice = código da célula (par)
    for s, t in TRANSF.items():
        nxt[s], nxt[t] = t, s
    flg = bytearray(48)
    for t, f in FLAG.items():
        flg[t:t + 2] = le(f)
    rtbl, rorig = retratos_pal2(r)
    if extra:
        extra(a, dict(F=F, G=G, Fd=Fd), L)
        rtbl += extra.paletas
    a(L('nxt'), bytes(nxt), L('flg'), bytes(flg), L('rtbl'), rtbl, L('rorig'), rorig)
    code, lab = a.build()

    base = fo(BANK, 0x8000)
    assert all(x == 0 for x in r[base:base + len(code)]), 'banco $EE ocupado'
    r[base:base + len(code)] = code
    if extra:
        extra.lab = lab
    jsl = lambda k: bytes([0x22]) + le(lab[k]) + bytes([BANK])
    # E42C: JSL lr ; BCC $E44A ; BRA $E403 ; NOPs até $E44A
    o = fo(0x89, 0xe42c)
    assert r[o:o + 6] == bytes.fromhex('aff8ff7ef018')
    r[o:o + 0x1e] = jsl('lr') + bytes.fromhex('9018 80cf') + b'\xea' * (0x1e - 8)
    o = fo(0x89, 0xcf2b)
    assert r[o:o + 6] == bytes.fromhex('9d180ee00000')
    r[o:o + 6] = jsl('conf') + b'\xea\xea'
    o = fo(0x89, 0xd81e)
    assert r[o:o + 4] == bytes.fromhex('da5a8550')
    r[o:o + 4] = bytes([0x5c]) + le(lab['brk']) + bytes([BANK])
    o = fo(0x89, 0xcfa1)
    assert r[o:o + 6] == bytes.fromhex('a9ffff8d1210')
    r[o:o + 6] = jsl('igual') + b'\xea\xea'
    return r


if __name__ == '__main__':
    r = bytearray(open(sys.argv[1], 'rb').read())
    open(sys.argv[2], 'wb').write(build(r, secretos='--secretos' in sys.argv))
