"""Último passo: ROM de 4 MB exatos, byte de tamanho $0C e soma certa (MiSTer e cartuchos precisam disto).
uso: expande4mb.py rom.sfc saida.sfc"""
import sys
def expande(r):
    r=bytearray(r);assert len(r)<=0x400000;r+=bytes(0x400000-len(r));r[0x7FD7]=0x0C
    r[0x7FDC:0x7FE0]=b'\xff\xff\0\0';c=sum(r)&0xFFFF
    r[0x7FDC:0x7FE0]=(c^0xFFFF).to_bytes(2,'little')+c.to_bytes(2,'little')
    assert sum(r)&0xFFFF==c
    return r
if __name__=='__main__':open(sys.argv[2],'wb').write(expande(open(sys.argv[1],'rb').read()))
