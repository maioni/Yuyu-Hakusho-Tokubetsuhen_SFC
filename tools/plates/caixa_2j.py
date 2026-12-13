import sys
# 2J: a caixa dos nomes (sprites) era trocada por um conjunto vazio quando $1010==0; NOP no BEQ faz usar as mesmas caixas do modo 1J
r=bytearray(open(sys.argv[1],'rb').read());i=0x302e7b
assert r[i:i+4]==bytes([0xad,0x10,0x10,0xf0]),'padrao nao encontrado'
r[i+3]=r[i+4]=0xea;open(sys.argv[1],'wb').write(r)
