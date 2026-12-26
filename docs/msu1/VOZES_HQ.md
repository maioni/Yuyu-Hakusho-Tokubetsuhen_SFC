# Vozes do CD em 16 kHz com a música do MSU-1 (teste)

As vozes tocam no SPC (como em Star Ocean e Tales of Phantasia) e a música continua no MSU-1. As vozes ficam no arquivo `.msu`, lido pela porta de dados enquanto a música toca. O patch não contém áudio.

```
python3 tools/msu1/mkvozhq.py pasta_dos_pcm_de_voz rom_jp.sfc jogo.msu
python3 tools/msu1/msu94_hq.py rom_MSU-1.sfc jogo.sfc
```

- 87 falas de 9 personagens (as da versão Vozes). Os outros tocam a voz original.
- `.msu` vazio, ausente ou emulador sem MSU-1: tocam as vozes originais.
- SPC: fila circular de 902 blocos BRR em `$A000-$BFB5`; recepção rápida em `$BFB8`; fim da voz = ENDX ligado e ENVX zero (`$10CE`).
- 16 kHz gasta 150 bytes por quadro; o envio mantém até 3000 bytes de reserva (menor valor medido: 1056).
- O teste de som (VOZ) ainda toca a voz original.
