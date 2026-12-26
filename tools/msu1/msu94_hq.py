"""Vozes do CD no próprio SPC (HZ, em mkvozhq.py), junto com a música do MSU-1.

uso: python3 tools/msu1/msu94_hq.py rom_MSU-1.sfc saida.sfc      (entrada = saída da msu94.py)
As vozes vêm do arquivo .msu (mkvozhq.py), lido pela porta de dados $2001 enquanto a música toca.
Voz fora do .msu, .msu vazio ou sem MSU-1: toca a voz original da ROM.

O jogo já manda a voz ao SPC em blocos de 96 bytes por quadro e começa a tocar antes do fim. Ganchos:
  $80:FC35  começa a carregar a voz ($50 = número - 1)   ->  ini    procura a voz no .msu
  $80:F83F/F862  lê 3 bytes da ROM                       ->  le     lê do .msu
  $80:F922/F929  próximo bloco da lista                  ->  prox / cab
  $80:F8E3  mais um bloco neste quadro?                  ->  ritmo  mantém LEAD bytes à frente do som
  $80:FC42  bytes enviados antes de tocar                ->  folga  (THR em vez de 450)
  $80:FAE6  programa do SPC no boot                      ->  cópia com recepção rápida (rotina em $BFB8 do SPC)
"""
import os, sys
from msu94_voz import Asm, L, fo, le3
import msu94_voz as M
from mkvozhq import HZ
import borda94
M.BANK, M.ORG = 0xEC, 0x9000
HQ, POS = 0x7FFE48, 0x7FFE4A                    # HQ: 0 = ROM, 1 = .msu
BPF = round(HZ * 9 / 16 / 60.0988)              # bytes por quadro que a voz gasta
T0, TMP = 0x7FFE4E, POS                        # quadro em que a voz começou a tocar
STUB, THR = 0xFCB0, 1200
LEAD, MAXB = int(os.environ.get('LEAD', 4500)), int(os.environ.get('MAXB', 10))                           # bytes de reserva à frente do som; blocos de 96 bytes por volta do jogo

def spc(r):
    """Programa do SPC ($B2:C864) copiado para o banco $EC com uma recepção rápida para blocos de 96 bytes."""
    o = fo(0xB2, 0xC864); d = bytearray(r[o:o + 4 + 2942 + 4]); assert d[:4] == bytes.fromhex('7e0b5005')
    k = 4 + 0x6AA - 0x550; assert d[k:k + 5] == bytes.fromhex('8f01f4cd00'); d[k:k + 5] = bytes.fromhex('5fb8bf0000')
    # o jogo dá a voz por terminada com ENDX, que também liga a cada volta da fila: exige volume (ENVX) zero
    k = 4 + 0x100A - 0x550; assert d[k:k + 5] == bytes.fromhex('36ac10d007'); d[k:k + 3] = bytes.fromhex('5fce10')
    fim = bytes.fromhex('36ac10 d00b f6e010 3f230a d003 5f0f10 5f1610 786800 58')
    d[:2] = (2942 + len(fim)).to_bytes(2, 'little'); d[-4:-4] = fim
    tres = lambda br, ack: bytes.fromhex(f'e4f4{br}fc e4f5d745fc e4f6d745fc e4f78f{ack}f4 d745fc')
    q = bytes.fromhex('8f01f4 7860 47d004 e448f005 cd00 5faf06 8d00') + tres('30', '81') + tres('10', '01') + bytes.fromhex('ad60 d0d0 5ff706')
    d = d[:-4] + len(q).to_bytes(2, 'little') + b'\xb8\xbf' + q + d[-4:]; assert 0xBFB8 + len(q) <= 0xC000
    n = fo(0xEC, 0xA000); assert not any(r[n:n + len(d)]); r[n:n + len(d)] = d
    o = fo(0x80, 0xFAE6); assert r[o:o + 8] == bytes.fromhex('f4b2b2ababa064c8'); r[o:o + 8] = bytes.fromhex('f4ececababa000a0')

def build(r):
    spc(r)
    a = Asm(); e, br, at = a.emit, a.br, a.at
    seek = lambda w: (e('8f022000 e220'), at(w), e('af002000'), br(0x30, w))
    # --- ini: A 8 bits, X/Y 16; DB:Y = voz na ROM
    at('rom'); e('a900 8f' + L(HQ) + '28 5cb8fa80')
    at('ini'); e('08 e220')
    for reg, c in ((0x2002, 'S'), (0x2003, '-'), (0x2004, 'M')): e('af' + L(reg) + f'c9{ord(c):02x}'); br(0xD0, 'rom')
    e('c220 a550 1a 0a0a0a 8f002000 a90000'); seek('s1')
    for c in 'VZ': e(f'af012000 c9{ord(c):02x}'); br(0xD0, 'rom')
    for i in range(4): e('af012000 8f' + L(POS + i))
    e('c220 af' + L(POS) + '8f002000 af' + L(POS + 2)); seek('s2')
    e('a980 8dc101 a901 8f' + L(HQ) + 'af012000 8dc201 af012000 8dc301'); br(0x80, 'dest')
    # --- cab: começa o próximo bloco da lista (no lugar de JSL $80:FAB8)
    at('cab'); e('08 e220 af' + L(HQ)); br(0xD0, 'dest'); e('28 5cb8fa80')
    at('dest'); e('af012000 8dbd01 af012000 8dbe01 a9ff 8dbb01 5cd8fa80')
    # --- prox: tamanho do próximo bloco em A (16 bits), Z = acabou
    at('prox'); e('e220 af' + L(HQ)); br(0xD0, 'p1'); e('c220 b90000 6b')
    at('p1'); e('af012000 8dc201 af012000 8dc301 c220 adc201 6b')
    # --- le: até 3 bytes, X = quantos faltam (igual a $80:F9EC)
    at('le')
    for v in ('b6', 'b5', 'b4'): e('ca'); br(0x30, 'lf'); e(f'af012000 8d{v}01')
    at('lf'); e('6b')
    # --- folga
    at('folga'); e('af' + L(HQ)); br(0xD0, 'f1'); e('aeec01 e0c201 6b')
    at('f1'); e('c220 af08007e 8f' + L(T0) + 'e220 aeec01 e0' + f'{THR & 255:02x}{THR >> 8:02x}' + '6b')
    # --- ritmo: C = para por agora. Voz da ROM: 2 blocos e só até a linha $C0, como no jogo
    at('ritmo'); e('ceb301 af' + L(HQ) + 'c901'); br(0xF0, 'r1')
    e('adb301'); br(0x30, 'rp'); e('af372100 af3d2100 eb af3d2100 eb c9c0 6b')
    at('rp'); e('38 6b')
    at('r1'); e(f'adb301 c9{(1 - MAXB) & 255:02x}'); br(0xF0, 'rp'); e('adea01 c904'); br(0x90, 'rc')
    e('c220 af08007e 38 ef' + L(T0) + '8f' + L(TMP))                                                # quadros desde o início
    for bit in bin(BPF)[3:]: e('0a' + ('18 6f' + L(TMP) if bit == '1' else ''))                      # x BPF = bytes já tocados
    e(f'18 69{LEAD & 255:02x}{LEAD >> 8:02x} cdec01 e220'); br(0x90, 'rp'); at('rc'); e('18 6b')
    a.link(); o = fo(M.BANK, M.ORG)
    assert not any(r[o:o + len(a.code)]), 'espaço ocupado'
    r[o:o + len(a.code)] = a.code
    jsl = lambda n: b'\x22' + le3(a.adr(n))
    st = bytes.fromhex('af' + L(HQ) + 'd003 4cecf9') + jsl('le') + b'\x60'
    def w(ad, old, new):
        o = fo(0x80, ad); assert r[o:o + len(new)] == bytes.fromhex(old), hex(ad)
        r[o:o + len(new)] = new
    w(STUB, 'ff' * len(st), st)
    for ad in (0xF83F, 0xF862): w(ad, '20ecf9', b'\x20' + STUB.to_bytes(2, 'little'))
    w(0xFC35, '22b8fa80', jsl('ini')); w(0xF929, '22b8fa80', jsl('cab'))
    w(0xF922, 'c220b90000', jsl('prox') + b'\xea')
    w(0xF8E3, 'ceb3013025ad3721ad', jsl('ritmo') + bytes.fromhex('b0244c03f8'))
    w(0xFC42, 'aeec01e0c201', jsl('folga') + b'\xea\xea')
    return len(a.code)

if __name__ == '__main__':
    r = bytearray(open(sys.argv[1], 'rb').read())
    print('vozes no .msu:', build(r), 'bytes em', hex(M.BANK))
    print('moldura na seleção:', borda94.build(r), 'bytes')
    c = sum(r[:0x7FDC]) + 510 + sum(r[0x7FE0:]) & 0xFFFF; r[0x7FDC:0x7FE0] = (c ^ 0xFFFF).to_bytes(2, 'little') + c.to_bytes(2, 'little')
    open(sys.argv[2], 'wb').write(r)
