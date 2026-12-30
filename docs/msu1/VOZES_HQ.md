# Vozes do CD com a música do MSU-1

As vozes tocam no SPC (como em Star Ocean e Tales of Phantasia) e a música continua no MSU-1. As vozes ficam no arquivo `.msu`, lido pela porta de dados enquanto a música toca. O patch não contém áudio.

```
python3 tools/msu1/mkvozhq.py pasta_dos_pcm_de_voz rom_jp.sfc jogo.msu
python3 tools/msu1/msu94_hq.py rom_MSU-1.sfc jogo.sfc
```

- 87 falas de 9 personagens (as da versão Vozes). Os outros tocam a voz original.
- `.msu` vazio, ausente ou emulador sem MSU-1: tocam as vozes originais.
- SPC: fila circular de 902 blocos BRR em `$A000-$BFB5`; recepção rápida em `$BFB8`; fim da voz = ENDX ligado e ENVX zero (`$10CE`).
- A qualidade se escolhe com a variável `HZ` (a mesma nos dois comandos). Medido em 14 lutas no Snes9x (quadros lentos em 50400; sem vozes novas: 5012) e a menor reserva da fila, em bytes:

| HZ | bytes/quadro | quadros lentos | reserva mínima |
|---|---|---|---|
| 16000 (padrão) | 150 | 5548 | 1920 |
| 21333 | 200 | 6264 | 1440 |
| 24000 | 225 | 6615 | 153 (no limite) |
| 32000 | 300 | 7382 | a fila esvazia: a voz falha |

- O teste de som (VOZ) também lê o `.msu` desde a v13.1 (`som94.py`, aplicado na ROM pronta).

## As 62 falas que não estão no CD (v12.5)
`vozes_cartucho.py` grava essas falas em `N.pcm` a partir da ROM; junte-as aos `.pcm` do CD na mesma pasta antes da `mkvozhq.py`. São as amostras do cartucho a 6000 Hz (tom `$0578`) ou 4000 Hz (`$0350`), a velocidade da gravação do CD (o jogo toca a 5681 e 3444 Hz), com um ajuste fixo medido nas falas que existem nos dois. Agudos recriados foram testados e recusados: soam metálicos.

## Moldura na seleção
Os lutadores com voz do CD têm moldura ciano (`tools/msu1/borda94.py`, aplicado pela `msu94_hq.py`): Yusuke, Kuwabara, Kurama/Yoko, Hiei, Toguro novo/100%, Itsuki, Sensui e, só na forma jovem, Genkai.
- Mapa na BG1 (desligada nessa tela no jogo original), ligado quando todos os retratos chegam e desligado quando saem; a VRAM volta a zeros.
- A moldura dourada da cor alternativa (L/R) fica à frente da ciano.
- Sem MSU-1 ou sem as vozes no `.msu`, não aparece.
