"""Moldura colorida na seleção para os lutadores com voz do CD (usada pela msu94_hq.py).

Os retratos são objetos e a camada BG1 fica desligada nessa tela. Quando todos chegam ao lugar, liga a BG1
com um mapa só de molduras de 1 pixel; quando voam para fora, desliga e devolve a VRAM como estava (zeros).
Gancho: $80:8B23 (laço principal, uma vez por quadro). Só aparece com MSU-1 e as vozes no .msu.
"""
import struct
import msu94_voz as M
from msu94_voz import Asm, L, fo, le3
COR = 0x7F80                                    # ciano (0, 28, 31)
CEL = [(0, 0), (1, 0), (2, 0), (3, 0), (1, 2), (4, 2), (5, 2)]   # Yusuke Kuwabara Kurama Hiei Toguro-novo Itsuki Sensui (coluna, linha)
GENKAI = (4, 0)                                 # só quando a forma jovem está escolhida ($0242)
XS, YS = (1, 6, 11, 17, 22, 27), (13, 18, 23)   # posição dos retratos, em tiles de 8x8
EST, VAR = 0x7FFE50, 0x7FFE52                   # EST: 0 fora, 1 mapa enviado, 2 ligada, 3 falta devolver a VRAM; VAR: 1 mapa normal, 2 com Genkai
ORG, DADOS, TAM, VRAM = 0xB000, 0xC000, 0x780, 0x3780 // 2       # tiles $1BC-$1BF e as 28 linhas visíveis do mapa ($3800)
VOZ = 74                                        # se esta voz existe no .msu, as vozes estão lá

def dados(cel):
    pl = lambda li: b''.join(bytes([x, 0]) for x in li) + bytes(16)
    m = [0x01BC] * (32 * 28)                                                 # $1BC = tile vazio, enviado aqui: depois de uma luta sobra lixo nele
    for c, l in cel:
        for y in range(4):
            for x in range(4):
                if 0 < x < 3 and 0 < y < 3: continue
                t = 0x1BD if x in (0, 3) and y in (0, 3) else 0x1BE if y in (0, 3) else 0x1BF
                m[(YS[l] + y) * 32 + XS[c] + x] = t | 0x3C00 | 0x4000 * (x == 3) | 0x8000 * (y == 3)   # paleta 7, frente
    return bytes(32) + pl([0xFF] + [0x80] * 7) + pl([0xFF] + [0] * 7) + pl([0x80] * 8) + struct.pack(f'<{len(m)}H', *m)

def build(r):
    org, M.ORG = M.ORG, ORG
    a = Asm(); e, br, at = a.emit, a.br, a.at; longe = []
    jmp = lambda n: (longe.append((len(a.code) + 1, n)), e('4c0000'))
    w2 = lambda v: struct.pack('<H', v).hex()
    # e690: o NMI só copia $98 (camadas ligadas) para o vídeo quando $90 não é zero
    fila = lambda: e('af20017e 29ff00')                                      # Z = fila de VRAM vazia
    at('quadro'); e('08 c230 48 da 5a 0b f40000 2b')
    # retratos com destino na grade? objeto da célula 1: desenho $D47D, x $18, y $78
    for ad, v in ((0x537, 0xD47D), (0x531, 0x18), (0x533, 0x78)): e('af' + w2(ad) + '7e c9' + w2(v)); br(0xD0, 'n0')
    br(0x80, 'ok'); at('n0'); jmp('nao'); at('f1'); jmp('fim')
    at('ok'); e('a20100 af42027e'); br(0xF0, 'v1'); e('e8')
    at('v1'); e('8a cf' + L(VAR)); br(0xD0, 'nova'); jmp('mesma'); at('nova')
    e('da a22000'); at('ch'); e('bf1a057e 1f1c057e'); br(0xD0, 'voa'); e('8a 18 692000 aa e04002'); br(0xD0, 'ch'); e('fa'); br(0x80, 'todos')
    at('voa'); e('fa'); br(0x80, 'f1')                                       # ainda há retrato a chegar
    at('todos')
    fila(); br(0xD0, 'f1'); e('af' + L(EST) + 'c90200'); br(0xF0, 'poe')     # só troca de mapa
    e('e220 afbb017e'); br(0xD0, 'f1')                                       # espera a voz que está a ser lida do .msu
    for reg, c in ((0x2002, 'S'), (0x2003, '-'), (0x2004, 'M')): e('af' + L(reg) + f'c9{ord(c):02x}'); br(0xD0, 'f2')
    e('c220 a9' + w2(VOZ * 8) + '8f002000 a90000 8f022000 e220'); at('oc'); e('af002000'); br(0x30, 'oc')
    for c in 'VZ': e(f'af012000 c9{ord(c):02x}'); br(0xD0, 'f2')
    at('poe'); e('c230 8a 8f' + L(VAR) + 'a9' + w2(DADOS) + 'e00200'); br(0xD0, 'p1'); e('a9' + w2(DADOS + TAM))
    at('p1'); e('a00100'); br(0x80, 'envia')
    at('f2'); jmp('fim')
    at('nao'); e('af' + L(EST)); br(0xF0, 'f2'); e('c90300'); br(0xF0, 'devolve')
    e('a90300 8f' + L(EST) + 'a90000 8f' + L(VAR) + 'a598 29feff 8598 e690')
    at('devolve'); fila(); br(0xD0, 'f2'); e('a9' + w2(DADOS + 2 * TAM) + 'a00000')
    # envia: A = origem, Y = novo estado; a cor 1 da paleta 7 acompanha
    at('envia'); e('8f820c7e 98 8f' + L(EST)); br(0xF0, 'c0'); e('a9' + w2(COR))
    at('c0'); e('8fe2087e a9' + w2(TAM) + '8f800c7e a9' + w2(VRAM) + '8f850c7e a90118 8f870c7e a9e000 c5bc'); br(0xB0, 'c1'); e('85bc')
    at('c1'); e('a90001 c5be'); br(0x90, 'c2'); e('85be')
    at('c2'); e(f'e220 a9{M.BANK:02x} 8f840c7e a980 8f890c7e a9ff 8f20017e'); br(0x80, 'fim')
    at('mesma'); e('af' + L(EST) + 'c90100'); br(0xD0, 'prio'); fila(); br(0xD0, 'fim')      # mapa já na VRAM: liga a camada
    e('a90200 8f' + L(EST) + 'a598 090100 8598 e690')
    at('prio'); e('e220 a22000')                                             # retratos atrás da BG1 (prioridade 3 -> 2)
    at('pl'); e('bf16057e 29ef 8908'); br(0xF0, 'pc'); e('0910')      # cor alternativa (paleta 4/6): a moldura dourada fica à frente
    at('pc'); e('9f16057e c220 8a 18 692000 aa e220 e0a002'); br(0xD0, 'pl')    # objetos 1-17 e as formas transformadas (18-20)
    at('fim'); e('c230 2b 7a fa 68 28 5cd0fb80')
    a.link()
    for p, n in longe: a.code[p:p + 2] = struct.pack('<H', ORG + a.lab[n])
    jsl = b'\x22' + le3(a.adr('quadro')); M.ORG = org
    d = dados(CEL) + dados(CEL + [GENKAI]) + bytes(TAM); assert len(d) == 3 * TAM and ORG + len(a.code) <= DADOS
    for ad, b in ((ORG, a.code), (DADOS, d)):
        o = fo(M.BANK, ad); assert not any(r[o:o + len(b)]), 'espaço ocupado'; r[o:o + len(b)] = b
    o = fo(0x80, 0x8B23); assert r[o:o + 4] == bytes.fromhex('22d0fb80'); r[o:o + 4] = jsl
    return len(a.code)
