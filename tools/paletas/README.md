# Paletas alternativas na seleção (branch `paletas-alternativas`)

`paletas94.py` aplica-se sobre a ROM já traduzida (ptBR ou enUS):

    python3 tools/paletas/paletas94.py YuYuHakusho1994_ptBR.sfc saida.sfc

- **L / R** sobre um lutador: alterna entre a paleta 1 e a paleta 2 (a variante que o jogo já tem
  para quando os dois jogadores escolhem o mesmo lutador). A escolha aparece no ecrã de VS e na luta.
- Com o código secreto ativo, o ciclo continua para a transformação (Kurama → Yōko Kurama,
  Genkai → Genkai jovem, Toguro → Toguro 100%) e volta ao normal:
  paleta 1 → paleta 2 → transformação paleta 1 → transformação paleta 2 → paleta 1.
- Mesmo lutador com a mesma paleta: o jogador 2 recebe a outra, como no original.

Técnico: código no banco livre `$EE:8000`; ganchos em `$89:E42C` (L/R), `$89:CF2B` (confirmação,
grava `$0E12`/`$1012`) e `$89:CFA1` (mesmo lutador); variáveis em `$7F:FE00-$7F:FE1B` (WRAM sem uso, inclusive com o código ativo; `$7F:F000` é buffer da descompressão).

Modos Torneio, Campeonato e Equipe: a paleta 2 também vale nesses modos. Nos retratos pequenos
(chave do torneio, ordem das equipes e ordem definida), montados por `$89:D81E`, o lutador com a
paleta 2 recebe a cor recolorida (moldura dourada) numa paleta de objeto livre da tela (5 na chave,
4 nas equipes); no torneio o gancho também grava `$02D0,X = FFFF` para a luta usar a paleta 2.
Limites: uma paleta livre por tela (se os dois jogadores usam a paleta 2, só o P1 aparece recolorido)
e, na Equipe, só o último lutador onde se apertou L/R fica com a paleta 2.

## Karasu transformado (`karasu94.py`, v13.0)

    python3 tools/paletas/karasu94.py ROM_v12.7.sfc saida.sfc

Último passo, sobre a ROM pronta: já acerta o checksum. Ciclo do Karasu com R: normal → cor 2 → sem máscara → sem máscara cor 2.
Variáveis novas: `$7F:FE1E` (forma escolhida), `$7F:FE22` (forma fixa na luta), `$7F:FE26` (forma do retrato), +0 = 1J, +2 = 2J.
`karasu94.bin`: retratos `$E0-$FF` originais e com o Karasu novo, paletas e a imagem do VS comprimida no formato do jogo.
