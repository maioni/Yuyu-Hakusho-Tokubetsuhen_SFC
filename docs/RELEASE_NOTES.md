# Notas de versão / Release notes

Texto pronto para colar em cada release do GitHub (Releases > Draft a new release). Cada patch IPS é aplicado à ROM japonesa **sem cabeçalho de 2 MB** (`YuJ.smc`, Yū Yū Hakusho Tokubetsu-hen). Ferramentas de aplicação: Lunar IPS, Floating IPS, MultiPatch.
Tag sugerida: `ptBR-vX.Y` / `enUS-vX.Y`; anexe o `.ips` correspondente (`ptBR/patch/` ou `enUS/patch/`).

---

## PT-BR

### ptBR-v13.4 / enUS-v13.4 (teste, não publicada / test, not released)
- Rei Gan do Yusuke, da Genkai e do Sensui (↓+X) e golpe do Bui (↓+Y): a bola fica visível o voo todo. No jogo japonês ela saía cedo e a cena ficava vazia. / Yusuke's, Genkai's and Sensui's Rei Gan (↓+X) and Bui's ↓+Y: the ball stays visible for the whole flight. In the Japanese game it left early and the scene stayed empty.
- A lâmina de vento do Jin (↓+X) atravessa a cena toda. / Jin's wind blade (↓+X) crosses the whole scene.
- Purgatório das Chamas do Hiei (↓+Y): a carga da chama roda na velocidade cheia; antes caía pela metade. / Hiei's flame Purgatory (↓+Y): the charging scene runs at full speed; it used to run at half.
- Cenas mais rápidas: no total dos golpes, 49% menos quadros perdidos que na v13.3 e 46% menos que no jogo japonês. / Faster scenes: across all moves, 49% fewer lost frames than v13.3 and 46% fewer than the Japanese game.
- O jogo não para mais à espera do chip de som quando uma voz começa. / The game no longer waits for the sound chip when a voice starts.
- Os arquivos do MSU-1 são os mesmos da v12.5. Testado só no Snes9x. / The MSU-1 files are the same as in v12.5. Tested in Snes9x only.
- Ferramentas / tools: `tools/patch_voo.py`, `tools/patch_veloz.py`, `tools/patch_mascara.py`.

### ptBR-v13.3 / enUS-v13.3 (teste, não publicada / test, not released)
- Créditos da abertura e do final em inglês com os nomes na ordem ocidental, como no resto do jogo. / English opening and ending credits now use Western name order, like the rest of the game.
- Em português, "Yōko" em vez de "Youko" na abertura; "Ryūtoku" com mácron nos dois idiomas. / Portuguese opening: "Yōko" instead of "Youko"; "Ryūtoku" with the macron in both languages.
- Em inglês, "If you" e "of your" separados no resultado do Torneio. / English Tournament result: "If you" and "of your" are properly spaced.
- Tela de título: PRESSIONE START na mesma altura do PRESS START. / Title screen: the Portuguese PRESSIONE START sits at the same height as the English one.
- Romaji das falas que começam com o nome do lutador recalculado para todos os nomes (21 falas), como "yōryoku taka". / Romaji on lines starting with the fighter's name recalculated for every name (21 lines), such as "yōryoku taka".
- Nomes de golpe como "Dance of Death" centralizados na caixa, com a leitura também no centro (33 falas por idioma). / Move names such as "Dance of Death" are now centered in the box, reading included (33 lines per language).
- "Karasu 「" com espaço na Bomba de Luz; endereço do YouTube na introdução sem vãos. / Space before the Flash Bomb line; no gaps in the YouTube address in the intro.
- Soma de verificação da ROM corrigida (estava errada na v13.2, sem efeito no jogo). / ROM checksum fixed (wrong in v13.2, no effect on the game).
- Os arquivos do MSU-1 são os mesmos da v12.5. Testado só no Snes9x. / The MSU-1 files are the same as in v12.5. Tested in Snes9x only.
- Ferramentas / tools: `tools/textos_v133.py`, `tools/title_v133.py`, `tools/abertura_v133.py`, `tools/ponto_v133.py`, `tools/ruby/nomes_v133.py`, `tools/ruby/centro_v133.py`, `tools/checksum.py`.

### ptBR-v13.2 / enUS-v13.2
- Resultado do Torneio: "Nível B" sai inteiro em verde e os pontos ficam alinhados. Em inglês, a letra do Rank não fica mais escondida atrás dos números. / Tournament result: the Rank letter is no longer hidden behind the points; in Portuguese, the level is fully green and the points are aligned.
- Anúncio do vencedor em português: Yūsuke, Tōya e Yōko com o mácron. / Portuguese winner announcement: Yūsuke, Tōya and Yōko now have the macron.
- Apresentação de golpes: "Esquiva", "Equilíbrio" e "Power" sem letras grudadas nem vãos; "Yōko" em vez de "Youko"; palavras coladas separadas; em inglês, nomes na ordem ocidental. / Move demo: header spacing fixed ("Power"), names in Western order; in Portuguese, "Yōko" instead of "Youko" and glued words separated.
- Ainda aberto: em inglês, "If you" e "of your" quase colados no resultado do Torneio. Lista em `docs/GLITCHES.md`. / Still open: "If you" and "of your" are almost glued on the English Tournament result. List in `docs/GLITCHES.md`.
- Lentidão no Purgatório do Hiei: vem do jogo original e não mudou. / Slowdown in Hiei's Purgatory: it comes from the original game and is unchanged.
- Os arquivos do MSU-1 (`.msu`, `.pcm`) são os mesmos da v12.5. / The MSU-1 files are the same as in v12.5.
- Testado só no Snes9x: Torneio até o resultado e anúncio do vencedor, nos dois idiomas. / Tested in Snes9x only: Tournament up to the result and the winner announcement, both languages.
- Guia em PDF: duas páginas novas sobre os orbs (fotos, como ganhar e que botão usar, nos dois jogos), ficha de golpes do Karasu sem máscara e nota D explicada. / PDF guide: two new pages on the orbs (pictures, how to get them and which button to press, both games), a move card for unmasked Karasu, and the D rating explained.
- Ferramenta / tool: `tools/textos_v132.py`.

### ptBR-v13.1 / enUS-v13.1
- Teste de som (OPÇÕES > SOM): com o patch MSU-1, VOZ toca as vozes melhoradas do `.msu`, como na luta. Antes tocava as do cartucho. / Sound test (OPTIONS > SOUND): with the MSU-1 patch, VOICE plays the improved voices from the `.msu` file, as in fights. It used to play the cartridge ones.
- FAIXA vai de 00 a 11: 10 = vitória no Torneio, 11 = encerramento. O jogo original só listava 00 a 09. Vale também para o patch normal. / TRACK goes from 00 to 11: 10 = Tournament victory, 11 = ending. The original game only listed 00 to 09. Also in the standard patch.
- Se você apertar A enquanto uma voz ainda carrega, a próxima espera até 1 segundo. / If you press A while a voice is still loading, the next one waits up to 1 second.
- Os arquivos do MSU-1 (`.msu`, `.pcm`) são os mesmos da v12.5. / The MSU-1 files are the same as in v12.5.
- Testado só no Snes9x: as 95 vozes, as 12 faixas, botões ao acaso e uma luta depois. / Tested in Snes9x only: all 95 voices, all 12 tracks, random buttons and a fight afterwards.
- Ferramenta / tool: `tools/msu1/som94.py`.
- Conjunto MSU-1 Anime: músicas do anime para este mesmo patch (`docs/msu1/LEIA-ME_MSU-1_1994_Anime.txt`, `tools/msu1/anime94.py`). O áudio não está incluído. / MSU-1 Anime set: anime songs for this same patch (`docs/msu1/README_MSU-1_1994_Anime.txt`). Audio not included.
- Guia em PDF: como saber se o MSU-1 e as vozes estão funcionando (moldura azul) e o que são as notas S, A, B e C. / PDF guide: how to tell MSU-1 and the voices are working (blue frame), and what the S, A, B and C ratings mean.

### ptBR-v13.0 / enUS-v13.0
- Karasu transformado na seleção: R duas vezes sobre ele e a luta começa com o Karasu loiro e sem máscara, até o fim. O jogo já tinha a forma, mas ela só aparecia no meio da luta. / Transformed Karasu on character select: press R twice on him and the fight starts with blond, unmasked Karasu, to the end. The game had the form, but only mid-fight.
- Ele tem cor alternativa, retrato e imagem de VS próprios, feitos com a arte do jogo. Vale para 1J e 2J. / He has an alternate color, a portrait and a VS picture of his own, made from the game's art. For both players.
- O retrato mostra a escolha (cor e forma) de quem está com o cursor em cima, para todos os lutadores. / The portrait shows the choice (color and form) of the player whose cursor is on it, for every fighter.
- No Combate Livre, a cor da luta anterior não volta escondida na luta seguinte. / In Free Battle, the color from the previous fight no longer comes back hidden in the next one.
- O Karasu normal não mudou: a máscara ainda cai quando ele é lançado longe com pouca vida, e ↑+B o transforma por um tempo. / Regular Karasu is unchanged: the mask still falls when he is blown away on low life, and ↑+B transforms him for a while.
- Limite: na chave do torneio e na ordem das equipes, o retrato pequeno ainda aparece com a máscara. / Known limit: the small portraits on the tournament bracket and team order still show the mask.
- Guia em PDF: seção nova com transformações, golpes que ficam mais fortes, o que rebate e absorve, e o Hiei absorvendo o Dragão Negro. / PDF guide: new section on transformations, power-ups, what reflects and absorbs, and Hiei absorbing the Black Dragon Wave.
- Os arquivos do MSU-1 (`.msu`, `.pcm`) são os mesmos da v12.5. / The MSU-1 files are the same as in v12.5.
- Testado só no Snes9x; campeonato não testado com esta versão. / Tested in Snes9x only; Championship not tested with this version.
- Ferramentas / tools: `tools/paletas/karasu94.py`, `tools/paletas/paletas94.py`.

### ptBR-v12.7 / enUS-v12.7
- Sem o quadro preto na troca de cena do Jin (↓+X) e do Bui (↓+Y). Era um defeito nosso, desde a v11.1. / No more black frame at the scene change of Jin (↓+X) and Bui (↓+Y). It was our bug, present since v11.1.
- Itsuki (↓+A): o corpo não aparece mais embaralhado por 2 quadros. / Itsuki (↓+A): his body no longer shows up scrambled for 2 frames.
- Shishiwakamaru (↑+A): sem a tela verde de 1 quadro. Existe também no jogo japonês. / Shishiwakamaru (↑+A): no more 1-frame green screen, which is also in the Japanese game.
- Leitura japonesa (romaji) igual à do original em 14 falas (13 em inglês): Kurama, Hiei, Jin, Shishiwakamaru, Karasu, Toguro mais velho, Touya (só ptBR), precisão e outras. / Romaji now matches the original on 14 lines (13 in English): Kurama, Hiei, Jin, Shishiwakamaru, Karasu, elder Toguro, Touya (ptBR only), accuracy and others.
- Hiei: "Não subestime o Jagan!" / "Do not mock the Jagan!". Toguro mais velho: a fala agora tem nome e aspas. Touya (ptBR): a fala cabe na caixa. / Elder Toguro's line now has a name and quotes. Touya's ptBR line fits the box.
- Guia em PDF atualizado (`docs/guide/`). / Updated PDF guide.
- Os arquivos do MSU-1 (`.msu`, `.pcm`) são os mesmos da v12.5. / The MSU-1 files are the same as in v12.5.
- Modo HD opcional: filtros e guia em `hd/`. A ROM não muda. / Optional HD mode: filters and guide in `hd/`. The ROM does not change.
- Testado só no Snes9x. / Tested in Snes9x only.
- Ferramentas / tools: `tools/patch_motor.py`, `tools/ruby/textos127.py`.

### ptBR-v12.6 / enUS-v12.6
- Leitura japonesa (romaji) igual à do original em três golpes: Purotekuto (Aura de Defesa), Batoru (Aura de Combate), Kuesutā Main (Mina do Dominador). / Romaji now matches the original on three moves: Purotekuto (Guard Aura), Batoru (Battle Aura), Kuesutā Main (Ruler Mine).
- Só em inglês: "Hunf" virou "Hmph" (Bui, Toguro); a mensagem da mina dizia que ela grudou no Karasu e agora é "Ruler Mine clung on!!", sem nome, como em japonês. / English only: "Hunf" is now "Hmph" (Bui, Toguro); the mine message named Karasu as the target and is now "Ruler Mine clung on!!", without a name, as in Japanese.
- Os arquivos do MSU-1 (`.msu`, `.pcm`) são os mesmos da v12.5. / The MSU-1 files are the same as in v12.5.
- Testado só no Snes9x. / Tested in Snes9x only.
- Ferramenta / tool: `tools/ruby/textos126.py`.

### ptBR-v12.5 / enUS-v12.5
- Seleção em 1J vs 2J: caixa atrás do nome e do título dos dois lutadores. As molduras dos cursores usam menos sprites para caber no limite de 128. / 1P vs 2P select: a box behind the name and title of both fighters. The cursor frames use fewer sprites to stay under the limit of 128.
- Seleção: R avança e L volta entre as versões do lutador. / Select: R goes forward and L goes back through the versions of a fighter.
- MSU-1: o `.msu` novo traz as 149 falas. As 62 que não estão no CD são as do cartucho na velocidade do CD, com um ajuste fixo de graves e agudos. O `.msu` novo funciona também na v12.4. / The new `.msu` holds all 149 lines. The 62 that are not on the CD are the cartridge samples at CD speed with a fixed tone adjustment. It also works with v12.4.
- Guia em PDF: `docs/guide/`. / PDF guide.
- Testado só no Snes9x. / Tested in Snes9x only.
- Ferramentas / tools: `tools/plates/caixa_2j.py`, `tools/paletas/paletas94.py`, `tools/msu1/vozes_cartucho.py`.

### ptBR-v12.4 / enUS-v12.4
- A ROM com o patch tem 4 MB exatos, byte de tamanho `$7FD7` = `$0C` e soma certa. Antes eram 3,5 MB com `$0B`, o que dava tela preta no MiSTer (diagnóstico de Akira fubuki, no RetroGameTalk). Não testado em MiSTer nem em console. / The patched ROM is exactly 4 MB, with size byte `$7FD7` = `$0C` and a valid checksum. It was 3.5 MB with `$0B`, which gave a black screen on MiSTer (found by Akira fubuki on RetroGameTalk). Not tested on MiSTer or a console.
- O jogo é igual ao da v12.3. / The game is the same as v12.3.
- Ferramenta / tool: `tools/expande4mb.py` (último passo / last step).

### ptBR-v12.3 / enUS-v12.3
- Corrigido: o romaji acima do nome dos golpes voltou a ser azul-claro (estava branco na v12.1 e na v12.2). GARRA continua branca. / Fixed: the romaji above the move names is light blue again (it was white in v12.1 and v12.2). GUTS stays white.
- Ferramenta / tool: `tools/hud/letras94.py`.

### ptBR-v12.2 / enUS-v12.2
- Título: crédito "PT-BR MAIONI-2026 STONEBOAT-2025" e "EN-US MAIONI-2026 STONEBOAT-2025". O PT-BR não aparecia por falta de espaço. / Title: the credit line now names the language in both versions; PT-BR was missing for lack of room.
- O resto do jogo é igual ao da v12.1. / The rest of the game is the same as v12.1.
- Ferramenta / tool: `tools/title/credito.py`.

### ptBR-v12.1 / enUS-v12.1
- Barras da luta com nome: VIDA (topo), GARRA (vermelha, 闘気: quanto mais se segura, mais forte o golpe), PRUMO (azul), ENERGIA. Saiu a faixa de texto de baixo e o painel original voltou inteiro. / Battle bars named: LIFE, GUTS, STANCE, ENERGY. The bottom text strip is gone and the original panel art is whole again.
- Corrigido: lixo amarelo na tela de comandos dos botões (v11.1 a v12.0). / Fixed: yellow garbage on the button settings screen (v11.1 to v12.0).
- Arquivos `.ips` refeitos em 27/12/2026: a expansão de 2 MB para 3,5 MB vai escrita por extenso e funciona também em programas mais simples e em ROM já expandida. O jogo é o mesmo, byte a byte. / Patch files rebuilt on 2026-12-27 with the expansion written out in full; the game is the same, byte for byte.
- Ferramentas / tools: `tools/hud/letras94.py` (antes de / before `msu94.py`), `tools/patch_motor.py`, `tools/emu/mkips.py`.

### ptBR-v12.0 / enUS-v12.0
- MSU-1: música e vozes do CD ao mesmo tempo. 87 falas de 9 personagens tocam no SPC em 16 kHz, lidas do arquivo `.msu`. / Music and CD voices together: 87 lines of 9 fighters play on the SPC at 16 kHz, read from the `.msu` file.
- Moldura ciano na seleção para quem tem essas vozes; a dourada da cor alternativa (L/R) continua visível. / Cyan frame on character select for fighters with these voices; the gold alternate-color frame still shows.
- Corrigido antes de publicar: ao voltar de uma luta, a seleção enchia de listras (a peça vazia da moldura tinha restos do cenário). / Fixed before release: stripes filled the select screen after a fight.
- Sem o `.msu` com as vozes ou sem MSU-1: vozes originais e sem moldura. / Without the voices file or MSU-1: original voices, no frame.
- O patch `_Vozes` separado termina na v11.2. / The separate `_Vozes` patch ends at v11.2.
- O patch sem MSU-1 é igual ao da v11.2. / The patch without MSU-1 is identical to v11.2.
- Ferramentas / tools: `tools/msu1/msu94_hq.py`, `mkvozhq.py`, `brrenc.c`, `borda94.py`; detalhes em `docs/msu1/VOZES_HQ.md`.

### ptBR-v11.2 / enUS-v11.2
- Romaji sem quebra no meio da palavra ("Tra ceEye" -> "Trace Eye", "Mu ddyBomb" -> "Muddy Bomb"): 75 falas em PT, 92 em EN. / Romaji no longer splits mid-word: 75 lines in PT, 92 in EN.
- Nas falas que começam com o nome do lutador, o espaço ainda pode variar 8 px conforme o nome. / In lines that start with the fighter's name, spacing can still shift by 8 px depending on the name.
- Ferramenta / tool: `tools/ruby/espacos.py`.

### ptBR-v11.1 / enUS-v11.1
- Troca de cena dos golpes sem o quadro montado pela metade (ex.: triângulo azul no ↓+B do Karasu). Erro do jogo japonês. / No more half-built frame on scene changes (e.g. Karasu ↓+B); bug in the Japanese original.
- Kamiya e Itsuki: sprites não aparecem mais embaralhados ao entrar em cena; ficam invisíveis até os gráficos chegarem (1 ou 2 quadros). / Sprites stay hidden until their graphics arrive instead of showing scrambled.
- Aura do Bui já nasce no lugar certo, sem o primeiro quadro em blocos. / Bui's aura starts in the right place, without the blocky first frame.
- Planta do Kurama (↓+B) não some mais pela metade. / Kurama's plant no longer loses half of itself for a frame.
- Romaji colado ou sobreposto: 5 falas em PT, 22 em EN. / Glued or overlapping romaji: 5 lines in PT, 22 in EN.
- Ferramentas / tools: `tools/patch_motor.py`, `tools/ruby/espacos.py`.

### ptBR-v9.23 — `YuYuHakusho1994_ptBR_v9.23.ips`
- Subtítulo completo de volta: "Yu Yu Hakusho - Relatório do Mundo Espiritual". Crédito do rodapé: "PT-BR MAIONI-2026 STONEBOAT" (sem os anos 2017-2025, faltam 2-3 tiles; `orig_logo.py` agora encurta o crédito em degraus).

### ptBR-v9.22 — `YuYuHakusho1994_ptBR_v9.22.ips`
- Banner "EDIÇÃO ESPECIAL" com o texto da v2.7 (cores e sombra originais, sem esticar) sobre a placa do JP, com o brilho branco na base dourada acompanhando as letras (`orig_logo.py ... v27`). Base: v2.21.

### ptBR-v9.21 — `YuYuHakusho1994_ptBR_v9.21.ips`
- Rótulo amarelo do HUD: 1 px de espaço entre o kanji 霊, "Energia" e "MP" (E de 3 px e r-g encostados para caber nos 6 tiles). Base: v2.19.

### ptBR-v9.19 / v2.20 — `YuYuHakusho1994_ptBR_v9.19.ips`, `..._v2.20.ips`
- v2.19: banner "EDIÇÃO ESPECIAL" com os retoques do Daniel (linha de base mais clara, pés das letras, til e cedilha; `tools/title/fixt_ptbr.json`).
- v2.20 (alternativa): mesma base, mas letras 1 px mais finas (sem o engrossamento à esquerda; `orig_logo.py ... ptBR fino`) e sem os retoques.

### ptBR-v9.18 — `YuYuHakusho1994_ptBR_v9.18.ips`
- Placas do tipo de combate: base dos J, do P de "CPU" e do "2" (placa 2J) com uma linha a mais, alinhada à base do C (retoque do Daniel).

### ptBR-v9.17 — `YuYuHakusho1994_ptBR_v9.17.ips`
- Placa "1J vs 2J": contorno escuro nas pontas da barra superior dos dois J (como na placa do CPU).

### ptBR-v9.16 — `YuYuHakusho1994_ptBR_v9.16.ips`
- Placa "2J": faltava 1 pixel de contorno à direita do segundo J (2 px de altura).

### ptBR-v9.15 — `YuYuHakusho1994_ptBR_v9.15.ips`
- Placas do tipo de combate com os retoques do Daniel sobre a v2.14: cantos sombreados do J, contorno do J na barra superior, fundo da arte ao redor do J, haste do P de "CPU" fechada e sombreado interno do P/U.

### ptBR-v9.14 — `YuYuHakusho1994_ptBR_v9.14.ips`
- Tela "Escolha o tipo de combate": placas "1P vs COM / 1P vs 2P" → **1J vs CPU / 1J vs 2J**. O P vira J no mesmo estilo da letra (traço de 2 px, contorno 1 px) e em "COM" o C fica, O→P e M→U (`tools/plates/tipo_combate.py`; os gráficos estão em 0x188000 e 0x185FF9 da ROM, recomprimidos no mesmo lugar). enUS não muda.

### ptBR-v9.13 — `YuYuHakusho1994_ptBR_v9.13.ips`
- Crédito completo "PT-BR MAIONI-2026 STONEBOAT-2017-2025" (sem tiles para centralizar na vertical como no enUS: fica numa linha de tiles, mais baixa). Para liberar tiles o subtítulo de cima passou a "Relatório do Mundo Espiritual" (sem "Yu Yu Hakusho -").

### ptBR-v9.12 — `YuYuHakusho1994_ptBR_v9.12.ips`
- Crédito "PT-BR MAIONI" centralizado e sem corte do contorno à esquerda (mesmo conteúdo visual do v2.11 no resto).

### ptBR-v9.11 — `YuYuHakusho1994_ptBR_v9.11.ips`
- Placa "EDIÇÃO ESPECIAL": letras 1 px mais grossas. Crédito do rodapé uma linha mais abaixo, fora da área do "NAMCO". Continua só "PT-BR MAIONI" (faltam tiles para o crédito completo).

### ptBR-v9.10 — `YuYuHakusho1994_ptBR_v9.10.ips`
- Placa "EDIÇÃO ESPECIAL": traço um pouco mais grosso (hastes de 1 px viram 2 px) e degradê com a mesma sequência de cores do kanji do JP (dourado claro, creme, branco, dourado escuro, volta ao branco).

### ptBR-v9.9 — `YuYuHakusho1994_ptBR_v9.9.ips`
- Placa "EDIÇÃO ESPECIAL": traço mais fino e letras mais estreitas (texto de ~120 px), com folga nas laterais da placa e mais espaço entre as letras; mesmo contorno, degradê e brilho do v2.8.

### ptBR-v9.8 — `YuYuHakusho1994_ptBR_v9.8.ips`
- Placa "EDIÇÃO ESPECIAL": usa a placa original do JP (mármore cinza + base dourada, sem o kanji); letras na altura do kanji, traço mais grosso, contorno preto em cima/à direita, degradê dourado claro→branco e dourado escuro→branco, brilho branco na base dourada, acentos e cedilha dentro da placa cinza.
- PRESSIONE START (estilo serifado do original); crédito "PT-BR MAIONI".

### ptBR-v9.7 — `YuYuHakusho1994_ptBR_v9.7.ips`
- Título: PRESSIONE START (estilo serifado do original) no lugar do PRESS START japonês; as linhas de copyright seguem a centralização do original, o © é redondo e do tamanho do JP, e "©1994 NAMCO LTD." é idêntico ao original. Crédito de baixo encurtado para "PT-BR MAIONI" (faltam tiles).

### ptBR-v9.6 — `YuYuHakusho1994_ptBR_v9.6.ips` (patch único; mesmo conteúdo de `Yuyu_PTBR_v2.6.ips`, renomeado para seguir o padrão do 1993)
- A partir daqui só existe o logo japonês original (sem variante de logo personalizado): conteúdo idêntico ao `Yuyu_PTBR_v2.5_LogoOriginal`. Subtítulo fino, linha de versão "PT-BR MAIONI-STONEBOAT", PRESS START serifado, J largo.

### ptBR-v9.5 — `Yuyu_PTBR_v2.5.ips` / `Yuyu_PTBR_v2.5_LogoOriginal.ips`
- Logo personalizado: a linha de versão de baixo agora é branca com contorno roxo (antes verde), como na `_LogoOriginal`. A `_LogoOriginal` é visualmente igual à v2.4.

### ptBR-v9.4 — `Yuyu_PTBR_v2.4.ips` / `Yuyu_PTBR_v2.4_LogoOriginal.ips`
- Logo personalizado: subtítulo de cima ("Relatório do Mundo Espiritual") na mesma fonte de pixel fina da `_LogoOriginal`, e linha de versão de baixo no formato curto "PT-BR MAIONI-STONEBOAT" (`tools/title/toptext.py`). A `_LogoOriginal` é visualmente igual à v2.3.

### ptBR-v9.3 — `Yuyu_PTBR_v2.3.ips` / `Yuyu_PTBR_v2.3_LogoOriginal.ips`
- PRESSIONE START redesenhado no estilo serifado fino do original japonês (antes: sans grosso com sombra) — `tools/title/pressstart.py`. Na `_LogoOriginal` continua o PRESS START do JP.
- `_LogoOriginal`: subtítulo em fonte de pixel fina (traço de 1 px, branco com contorno roxo), no estilo do furigana japonês.
- Etiqueta "J" (1J/2J) com a barra de cima na largura das letras de CPU.

### ptBR-v9.2 — `Yuyu_PTBR_v2.2.ips` / `Yuyu_PTBR_v2.2_LogoOriginal.ips`
- `_LogoOriginal`: subtítulo completo "Yu Yu Hakusho - Relatório do Mundo Espiritual" (mesma fonte do v2.0). Sem espaço de tiles, a linha de crédito da tela foi removida nesta variante. A variante de logo personalizado é idêntica à v2.1.

### ptBR-v9.1 — `Yuyu_PTBR_v2.1.ips` (logo personalizado) e `Yuyu_PTBR_v2.1_LogoOriginal.ips` (logo japonês original)
- Etiquetas de jogador: 1P/2P → **1J/2J** e COM → **CPU** (`ptBR/Narrator/preset2.bin`, `tools/plates/jogador.py`).
- `_LogoOriginal`: título com o logo 幽遊白書 original; subtítulo "Relatório do Mundo Espiritual" no lugar do furigana, faixa "Edição Especial", copyright e PRESS START do jogo japonês (`tools/title/orig_logo.py`). Crédito na tela encurtado (sem espaço de tiles).

### ptBR-v9.0 — `Yuyu_PTBR_v2.0.ips`
- Nomes dos golpes unificados com a tradução de 1993 (v1.0): Onda Espiritual (antes Bala de Luz Espiritual), Espada, surja!, Grande Roda (antes Roda Demoníaca), Barreira de Vento Explosivo, Punho do Furacão/Golpe da Rajada/Corte do Vendaval **Shura** (antes Asura), Réquiem do Inferno (antes Canção do Inferno), 16 Cortes, Dança da Morte.
- Numeração: v2.0 é a nova linha unificada dos dois jogos (substitui a série 8.x).

### ptBR-v8.2 — `Yuyu_PTBR_v8.2.ips`
- Rótulos do HUD de luta refeitos com kanji + palavra + sigla: 体力HP · 気PrumoBP (体勢, postura/firmeza) · 霊EnergiaMP.

### ptBR-v8.1 — `Yuyu_PTBR_v8.1.ips`
- Todas as placas de menu agora são geradas por script (placa vazia + rótulo na fonte de pixel condensada): Combate Livre, Opções, Dificuldade, Som, Botões, os 4 modos (Combate Solo, Equipe, Torneio, Campeonato) e as 4 arenas (Floresta, Domo, Colina, Dimensão).
- Tela de som (Modo, Faixa, Voz, Estéreo, Mono), ordem da equipe (Ponta, Meio, Fim, Cancelar, com o personagem desenhado atrás) e tela de retry (Continuar, Desistir) refeitas na mesma fonte.
- "Tipo 1 / Tipo 2" na mesma fonte das demais caixas.
- Destaque amarelo da seleção igual ao do original (anel, moldura e faixa do rótulo); barra amarela superior da faixa agora contínua, sem buracos sob o texto.
- Linha de crédito do título: V8.1.

### ptBR-v8.0 — `Yuyu_PTBR_v8.0.ips`
- Tela de som com os dígitos do original japonês, linhas de cabeçalho da tela de botões, placa "Combate Livre".
- Linha de crédito do título: V8.0. Versão de consolidação antes do redesenho das placas.

### ptBR-v7.0 — `Yuyu_PTBR_v7.0.ips`
- Títulos na tela de seleção (Mestre do Vento, Guardião do Portal, etc.).
- Rótulos da barra de vida (HP / Equi BP / Energia MP) e esclarecimento das esferas.
- Romaji (furigana) sobre os golpes revisado, nomes ocidentais com macrons (Yūsuke, Tōya, Yōko).

### ptBR-v6.6 — `Yuyu_PTBR_v6.6.ips`
- Placas de menu redesenhadas na fonte fina do jogo (modos, arenas, Continuar/Desistir, tela de som, barras da tela de botões, Tipo 1/2).
- Correção de overflow de banco que corrompia paletas; placa "Livre" refeita; cabeçalho "TIME Toguro"; "Apresentando o PROJETO Yu Yu Hakusho".

*(Anteriores: v5.1 e v2.x–v5.x existem só no histórico em `docs/PLAN.md` e `ptBR/NOTAS_PTBR.md`; não há IPS arquivado delas.)*

---

## English (EN-US)

### enUS-v9.15 — `YuYuHakusho1994_enUS_v9.15.ips`
- "SPECIAL EDITION" banner with the v2.7 text (original colours and shadow, not stretched) on the JP plate, white glow on the gold base following the letters. Base: v2.14.

### enUS-v9.14 — `YuYuHakusho1994_enUS_v9.14.ips`
- Yellow HUD label: 1 px gap between the 霊 kanji, "Energy" and "MP" (3 px E to fit the 6 tiles).

### enUS-v9.13 — `YuYuHakusho1994_enUS_v9.13.ips`
- Crédito "EN-US MAIONI-2026 STONEBOAT-2017-2025" centralizado na vertical entre o NAMCO e o fim da tela.

### enUS-v9.12 — `YuYuHakusho1994_enUS_v9.12.ips`
- Crédito "EN-US MAIONI-2026 STONEBOAT-2017-2025" centralizado e sem corte do contorno à esquerda.

### enUS-v9.11 — `YuYuHakusho1994_enUS_v9.11.ips`
- Placa "SPECIAL EDITION": letras 1 px mais grossas. Crédito do rodapé abaixo da linha NAMCO: "EN-US MAIONI-2026 STONEBOAT-2017-2025".

### enUS-v9.10 — `YuYuHakusho1994_enUS_v9.10.ips`
- Placa "SPECIAL EDITION": mesmo ajuste de traço e degradê do ptBR v9.10.

### enUS-v9.9 — `YuYuHakusho1994_enUS_v9.9.ips`
- Placa "SPECIAL EDITION": mesmo ajuste de traço/largura/espaçamento do ptBR v9.9.

### enUS-v9.8 — `YuYuHakusho1994_enUS_v9.8.ips`
- Placa "SPECIAL EDITION" com o mesmo desenho da versão ptBR (placa original do JP, altura do kanji, contorno, degradê e brilho da base).

### enUS-v9.7 — `YuYuHakusho1994_enUS_v9.7.ips`
- Title: copyright lines centered like the Japanese original, round © at the original size, and "©1994 NAMCO LTD." identical to the original.

### enUS-v9.6 — `YuYuHakusho1994_enUS_v9.6.ips` (single patch; same content as `Yuyu_enUS_v9.6.ips`, renamed to match the 1993 naming)
- From now on only the original Japanese logo exists (no custom-logo variant): identical to `Yuyu_enUS_v9.5_LogoOriginal`.

### enUS-v9.5 — `Yuyu_enUS_v9.5.ips` / `Yuyu_enUS_v9.5_LogoOriginal.ips`
- Custom logo: the bottom version line is now white with a purple outline (was green), like `_LogoOriginal`. `_LogoOriginal` looks the same as v2.4.

### enUS-v9.4 — `Yuyu_enUS_v9.4.ips` / `Yuyu_enUS_v9.4_LogoOriginal.ips`
- Custom logo: top subtitle ("Ghost Files") in the same thin pixel font as `_LogoOriginal`, and the bottom version line in the short "EN-US MAIONI-STONEBOAT" format (`tools/title/toptext.py`). `_LogoOriginal` looks the same as v2.3.

### enUS-v9.3 — `Yuyu_enUS_v9.3.ips` / `Yuyu_enUS_v9.3_LogoOriginal.ips`
- PRESS START redrawn in the thin slab-serif style of the Japanese original (`tools/title/pressstart.py`).
- `_LogoOriginal`: subtitle in a thin pixel font (1 px strokes), in the style of the Japanese furigana.

### enUS-v9.2 — `Yuyu_enUS_v9.2.ips` / `Yuyu_enUS_v9.2_LogoOriginal.ips`
- `_LogoOriginal`: full subtitle "Yu Yu Hakusho - Ghost Files" (same font as v2.0); credit line shortened to "EN-US MAIONI-STONEBOAT". The custom-logo variant is identical to v2.1.

### enUS-v9.1 — `Yuyu_enUS_v9.1.ips` (custom logo, same as v2.0) and `Yuyu_enUS_v9.1_LogoOriginal.ips` (original Japanese logo)
- `_LogoOriginal`: title with the original 幽遊白書 logo; "Ghost Files" subtitle in the furigana slot, "Special Edition" banner, translated copyright/version line and the original PRESS START (`tools/title/orig_logo.py`).

### enUS-v9.0 — `Yuyu_enUS_v9.0.ips`
- Move names unified with the 1993 translation (v1.0): Spirit Wave (was Spirit Light Bullet), Sword, rise!, Ruler Mine (was Mine of the Ruler), Shura Whirlwind Fist / Shura Thrust Gale Strike / Shura Raging Wind Slash (was Asura).
- Numbering: v2.0 is the new unified line for both games.

### enUS-v1.2 — `Yuyu_enUS_v1.2.ips`
- Fight-HUD labels redone as kanji + word + abbreviation: 体力HP · 気StanceBP (体勢, posture) · 霊EnergyMP.

### enUS-v1.1 — `Yuyu_enUS_v1.1.ips`
- Every menu plate is now generated by script (empty plate + label in the condensed pixel font): Free Battle, Options, Difficulty, Sound, Buttons, the 4 modes and the 4 arenas.
- Sound screen, team-order (First / Mid / Last / Cancel, with the character art behind) and retry screen (Continue / Give Up) rebuilt in the same font. "Type 1 / Type 2" in the same font.
- Selection highlight matches the original (ring, frame, label strip); the yellow top bar of the strip is now continuous.
- Title credit line: V1.1.

### enUS-v1.0 — `Yuyu_enUS_v1.0.ips`
- First complete release: sound-screen digits from the Japanese original, key-config header lines, narrator texts regenerated, title credit line V1.0.

### enUS-v0.9 — `Yuyu_enUS_v0.9.ips`
- Select-screen titles (Hiei "Jagan - Flying Shadow", Kamiya "Doctor", Hagiri "Sniper", Yōko "Demon Fox", young Genkai "Masked Fighter", Jin "Wind Master", Itsuki "Gatekeeper"); names centred; Toguro labels.
- HUD labels (HP / Bal BP / Energy MP), romaji over 137 + 33 lines, battle-text fixes.

### enUS-v0.8 — `Yuyu_enUS_v0.8.ips`
- English opening/title/ending graphics, menu plates, arenas, fighter titles, END screen, tournament texts and key-config screen (earlier internal v0.3).

### enUS-v0.2 — `Yuyu_enUS_v0.2.ips`
- English opening, title and ending graphics.

### enUS-v0.1 — `Yuyu_enUS_v0.1.ips`
- First draft: English battle text, names, intro and narrator (text only; menus and graphics still in Vietnamese).

## 1994 ptBR v9.24 / enUS v9.16
- Credito completo "MAIONI-2026 STONEBOAT-2017-2025" (ptBR sem o prefixo "PT-BR" por falta de tiles; enUS "EN-US MAIONI-2026 STONEBOAT-2017-2025"). Fonte 3x5 proporcional (I de 1 px, hifen de 2 px).

## 1994 ptBR v9.25 / enUS v9.17
- Tela de seleção de personagem com 2 jogadores: as caixas (sprites) atrás de nome e título agora aparecem como no modo 1 jogador (`tools/plates/caixa_2j.py`: NOP no desvio que trocava o conjunto de sprites por um vazio quando $1010==0, em 0x302E7B).
- ptBR: removido 1 pixel solto entre o A e o R de "START" (recorte da letra A pegava um pixel do R).

## 1994 ptBR v9.26 / enUS v9.18
- Banner EDIÇÃO ESPECIAL / SPECIAL EDITION: sombra preta agora para cima e para a direita (como no JP), em vez de baixo/direita.
- ptBR: a nova sombra usa mais tiles; crédito do rodapé passou para "MAIONI-2026 STONEBOAT" (sem "PT-BR" e sem os anos) por falta de tiles. enUS mantém o crédito completo.
- Esta versão NÃO inclui a caixa do 2J (`caixa_2j.py` da v2.25): ela estourava o limite de 128 sprites e escondia o 17º e 18º personagem. Pendente.

## 1994 ptBR v9.27 / enUS v9.19
- Banner EDIÇÃO ESPECIAL / SPECIAL EDITION na mesma posição nos dois idiomas (sem deslocamento vertical por idioma), sombra para cima/direita.
- Subtítulo do ptBR passou a ficar dentro de uma só linha de tiles (23 tiles em vez de 43; ficou ~4 px mais alto), o que liberou tiles: crédito do ptBR agora "MAIONI-2026 STONEBOAT-2017-2025" em 2 linhas, na mesma posição do enUS (sem o prefixo "PT-BR", que não cabe).
- Sem a caixa do 2J (pendente, limite de 128 sprites).

## 1994 ptBR v9.28 (enUS sem mudança, continua v2.19)
- Placa verde "CPU" (seleção de personagem 1J vs CPU) redesenhada no estilo do COM original: traço branco de 1 px com contorno escuro e cantos cinza, verde por dentro (C igual ao do COM; P e U na grade do O e do M). `tools/plates/jogador.py`, `Narrator/preset2.bin`.
- Crédito do título do ptBR segue sem o prefixo "PT-BR" (não cabe em tiles).

## 1994 ptBR v9.29 (enUS sem mudança, continua v2.19)
- Placas 1J/2J: o J foi redesenhado no estilo do P original de 1P/2P (traço de 2 px, contorno escuro de 1 px, cantos claros). `tools/plates/jogador.py`, `Narrator/preset2.bin`.

## 1994 ptBR v9.30
- Placas 1J/2J: J fechado (gancho ligado à haste, sem falha na borda) e sem pixel cinza fora da área; contorno à esquerda do canto claro da barra.

## 1994 ptBR v9.31 / enUS v9.20
- Seleção 1J vs 2J (um contra um e equipes): o marcador "2" do jogador 2 sobre o retrato agora é azul, como no original japonês (estava vermelho). Em `write_mark` a paleta do marcador do 2P passou de 0 para 1 (`tools/plates/marca_2j.py`, 1 byte). Inclui as mudanças do ptBR v9.30 (J das placas); o enUS segue a v2.19 + este ajuste.

## 1994 ptBR v9.32
- Placas 1J/2J da seleção de personagens: o J agora tem o mesmo desenho do J da tela "Escolha o tipo de combate" (barra de 8 px, haste de 2 px, gancho para a esquerda), com o contorno do 1P/2P original. `tools/plates/jogador.py`.

## 1994 ptBR v9.33
- J das etiquetas 1J/2J mais estreito (barra de 7 px, base de 7 px, sem o canto claro da direita), conforme o desenho do autor. CPU, enUS e o resto iguais à v2.32 (enUS segue v2.20). `tools/plates/jogador.py`.

## 1994 ptBR v10.0 / enUS v10.0
- Paletas alternativas na seleção: L / R alternam paleta 1 / 2 do lutador sob o cursor (retrato com moldura dourada); mesmo lutador com a mesma paleta: o 2P recebe a outra.
- Transformações (Youko Kurama, Genkai jovem, Toguro 100%) liberadas sem o código BABYBABY.
- A paleta 2 vale também nos modos Torneio, Campeonato e Equipe: retratos pequenos da chave, da ordem das equipes e da ordem definida recoloridos (paleta de objeto livre da tela) e a luta usa a paleta 2 (no torneio, `$02D0` por participante).
- Limites: se os dois jogadores usam a paleta 2, só o P1 aparece recolorido nos retratos pequenos; na Equipe só o último lutador onde se apertou L/R fica com a paleta 2.
- Preview do repositório atualizado com as novidades. Código em `tools/paletas/` e `tools/secretos/`.

## 1994 ptBR v11.0 / enUS v11.0
- MSU-1 músicas (`..._v11.0_MSU-1.ips`): trilha do CD; o mesmo patch serve para o conjunto original e para o remix.
- MSU-1 Vozes (`..._v11.0_MSU-1_Vozes.ips`): 87 falas do CD de 9 lutadores, com a música do SNES. O MSU-1 toca um áudio de cada vez, por isso é um patch separado.
- Guias em `docs/msu1/` (pt/en); código em `tools/msu1/`. O repositório não inclui áudio.
- A versão sem MSU-1 é igual à v10.0.
