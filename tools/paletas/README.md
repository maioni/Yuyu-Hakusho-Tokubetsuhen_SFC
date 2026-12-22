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
grava `$0E12`/`$1012`) e `$89:CFA1` (mesmo lutador); variáveis em `$7F:FE00-$7F:FE11` (WRAM sem uso, inclusive com o código ativo; `$7F:F000` é buffer da descompressão).
