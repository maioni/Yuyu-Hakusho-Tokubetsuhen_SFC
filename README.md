# Yū Yū Hakusho Tokubetsu-hen (SFC, Namco, 1994) — English & Brazilian Portuguese translation

🇬🇧 English | 🇧🇷 [Português](#português)

![Preview of the translation](docs/preview.png)

## English

Fan translation (English and Brazilian Portuguese) of *Yū Yū Hakusho: Tokubetsu-hen* (Super Famicom, 1994), built on stoneboat65816's Vietnamese project. Sister project of [Yuyu-Hakusho-1993_SFC](https://github.com/maioni/Yuyu-Hakusho-1993_SFC).

**Current version: ptBR v14.0 / enUS v14.0.** This repository does **not** contain the ROM. You need your own Japanese ROM (2 MB, headerless).

### Patches
- English: `enUS/patch/YuYuHakusho1994_enUS_v14.0.ips`
- Brazilian Portuguese: `ptBR/patch/YuYuHakusho1994_ptBR_v14.0.ips`
- MSU-1 (CD music: original, remix or anime set, plus CD voices): `..._v14.0_MSU-1.ips`

The MSU-1 audio is **not** included; see `docs/msu1/` for the tables and how to make the `.pcm` files.

Older patches stay in the same folders. Per-version details: `docs/RELEASE_NOTES.md`. Project folders: `enUS/` and `ptBR/` (the Vietnamese project remains at the repository root).

### How to apply the patch
1. Use your own Japanese ROM: 2 MB (2,097,152 bytes), no header, MD5 `4442fa1537a32909dd1c6d914a12c246`. If the file has 2,097,664 bytes, remove the 512-byte header first.
2. Open Floating IPS or Lunar IPS, choose **one** `.ips` and then the ROM. Always patch the clean Japanese ROM, never an already translated one.
3. **Do not expand the ROM yourself.** The patch already carries the expansion: it takes the 2 MB ROM to 4 MB on its own. If you did expand it to 4 MB before, the patch still works.
4. Check the result: 4,194,304 bytes and one of these MD5 (v14.0):

| Patch | MD5 of the patched ROM |
|---|---|
| PT-BR | `e352544b6809447404ef138e55c3f974` |
| PT-BR MSU-1 | `9ba1c873647f7c5c0b2cccfa71d900f1` |
| EN-US | `2ef8819842c31c859bff3e295faf8558` |
| EN-US MSU-1 | `caa42aebd9e669b059b8b8ba08372902` |

- **Still 2 MB, black screen or freeze?** The program did not expand the file. Patch again with Floating IPS or Lunar IPS.
- **Emulator that patches by itself (`.ips` next to the ROM)?** If it fails, make the patched file first and open that one.

### Highlights of the latest versions
- **v14.0 — energy balls:** Yusuke's, Genkai's and Sensui's Rei Gan and Bui's ↓+Y now stay on screen for the whole flight. In the Japanese game the ball left early and the scene stayed empty.
- **v14.0 — faster scenes:** 46% fewer lost frames than the Japanese game across all moves; the charging scene of Hiei's Purgatory runs at full speed.
- **v14.0 — text:** credits in Western name order, move names centered, and readings above the lines recalculated for every fighter name.
- **HD mode (optional):** smoothing filters for Snes9x and RetroArch on Windows, Linux and Mac, with a step-by-step guide in [`hd/`](hd/README.md).
- **MSU-1 Anime set:** songs from the anime soundtrack for every scene, with the same v14.0 MSU-1 patch. Track list and the script that makes the `.pcm` files from your own CDs: [`README_MSU-1_1994_Anime.txt`](docs/msu1/README_MSU-1_1994_Anime.txt).
- **v13.2 — text fixes:** the Rank letter on the Tournament result is no longer hidden behind the points, names in the move demo follow Western order, and spacing and macron errors were fixed.
- **v13.1 — sound test:** in the options, TRACK now goes from 00 to 11: 10 is the Tournament victory song and 11 the ending song, which the original left out. With the MSU-1 patch, VOICE plays the improved voices there too.
- **v13.0 — play as unmasked Karasu:** on character select, press R twice on Karasu and he starts the fight already transformed, blond and without the mask, and stays that way to the end. The game had this form but only showed it mid-fight. It has an alternate color, its own portrait and its own VS picture, all made from the game's own art. Works for both players, in one-on-one, Team and Tournament.
- **v13.0 — each player sees their own choice:** the portrait now shows the color and form chosen by whoever has the cursor on it, for every fighter.

![Karasu, Yōko, young Genkai and Toguro 100% on character select (composite)](docs/img/select_forms_enUS.png)

- **v12.7 — graphics and text fixes:** no more black frame in Jin's ↓+X and Bui's ↓+Y (it came in v11.1); no scrambled Itsuki in ↓+A; no green flash in Shishiwakamaru's ↑+A (also in the Japanese game). The Japanese reading over 13 lines now matches the original. Hiei now says "Do not mock the Jagan!".
- **v12.6 — text fixes:** the Japanese reading over three moves now matches the original: Purotekuto (Guard Aura), Batoru (Battle Aura) and Kuesutā Main (Ruler Mine). In English, "Hunf" is now "Hmph", and the Ruler Mine message no longer names Karasu as the target.
- **v12.5 — name boxes in 1P vs 2P:** both fighters now have the box behind the name and the title on character select, as in the other modes.
- **v12.5 — R forward, L back:** on character select, R goes to the next version of the fighter (color, form) and L goes back to the previous one. Both used to go forward only.
- **v12.5 — the other 62 voices (MSU-1):** the new `.msu` file also carries the lines that are not on the CD: the cartridge samples at the speed of the CD recording, with a light adjustment. The 87 CD lines are the same.
- **v12.4 — exact 4 MB ROM:** the patch now makes a 4 MB ROM with the right size byte and checksum. Older versions gave a black screen on MiSTer unless you did this by hand (thanks to Akira fubuki for the diagnosis). The game itself is the same as v12.3.
- **v12.3 — romaji color:** the romaji above the move names is light blue again. It had turned white in v12.1 and v12.2.
- **v12.2 — title credit:** the title screen now shows the language in both versions (PT-BR / EN-US), with a shorter credit line. The rest of the game is the same as v12.1.
- **v12.1 — named bars:** every battle bar now has its name next to it (LIFE, GUTS, STANCE, ENERGY) and the original panel art is whole again. Also fixes the button settings screen.
- **v12.0 — music and voices together (MSU-1 patch):** 87 CD lines of 9 fighters now play on the SNES sound chip at 16 kHz (about three times the original quality) while MSU-1 plays the music. Fighters with these voices have a cyan frame on character select. The voices come in the `.msu` file, not in the patch; without it the original voices play. The patch without MSU-1 is the same game as v11.2.
- **v11.2 — romaji spacing:** move names no longer break in the middle of a word ("Tra ceEye" is now "Trace Eye", "Mu ddyBomb" is "Muddy Bomb"). 92 English and 75 Portuguese lines adjusted.
- **v11.1 — graphic fixes:** no more scrambled or half-drawn frame on Karasu ↓+B, Kamiya and Itsuki's entrances, Bui's aura and Kurama's plant (bugs in the original Japanese game), plus glued or overlapping romaji fixed in 22 English and 5 Portuguese lines.
- **v11.0 — MSU-1:** optional patches that play either the CD music (original or remix) or the CD voices of 9 fighters. A missing file falls back to the SNES sound.
- **v10.0 — alternate palettes:** on character select, L / R on the cursor switches the fighter between palette 1 and 2 (gold frame on the portrait). Works in every mode: one-on-one, Team, Tournament and Championship (bracket, team order and result screens, VS and fight).
- **v10.0 — transformations without the secret code:** L / R also reaches Youko Kurama, young Genkai and Toguro 100% (no BABYBABY needed).
- **ptBR v9.28–v9.33:** CPU plate redrawn in the style of the original COM tag; 1J / 2J tags with a J in the style of the original P (same J as the "Choose the type of match" plate).
- **enUS v9.20 / ptBR v9.31:** the player-2 cursor mark ("2") over the portrait is now blue, as in the Japanese original (it was red).
- Sister game: the 1993 translation now uses the same gray Toguro 100% colors and the same CPU letter shapes as this game.

### Guide
Move list, secret forms, passwords and a feature guide for the 1993 and 1994 games, in PDF: [English](docs/guide/Guide_YuYuHakusho_1993_1994_enUS.pdf) · [Português](docs/guide/Guia_YuYuHakusho_1993_1994_ptBR.pdf).

### Battle bars
| Bar | English | Portuguese | What it is |
|---|---|---|---|
| Yellow / red (top) | LIFE | VIDA | 体力: at zero you lose the fight |
| Red (middle) | GUTS | GARRA | 闘気 (*tōki*, fighting spirit): hold a direction to fill it; the fuller it is, the better the action works |
| Blue | STANCE | PRUMO | 気 / 体勢 (balance): drops when hit; at zero the fighter falls. BP on the items |
| Green segments | ENERGY | ENERGIA | 霊: spent by techniques and spirit attacks. MP on the items |

## Português

Tradução de fãs (inglês e português do Brasil) de *Yū Yū Hakusho: Tokubetsu-hen* (Super Famicom, 1994), baseada no projeto vietnamita de stoneboat65816. Projeto irmão do [Yuyu-Hakusho-1993_SFC](https://github.com/maioni/Yuyu-Hakusho-1993_SFC).

**Versão atual: ptBR v14.0 / enUS v14.0.** O repositório **não** contém a ROM. Use a sua ROM japonesa (2 MB, sem header).

### Patches
- Inglês: `enUS/patch/YuYuHakusho1994_enUS_v14.0.ips`
- Português do Brasil: `ptBR/patch/YuYuHakusho1994_ptBR_v14.0.ips`
- MSU-1 (música do CD: conjunto original, remix ou anime, mais vozes do CD): `..._v14.0_MSU-1.ips`

O áudio do MSU-1 **não** está incluído; veja em `docs/msu1/` as tabelas e como gerar os `.pcm`.

Patches antigos ficam nas mesmas pastas. Detalhes por versão em `docs/RELEASE_NOTES.md`.

### Como aplicar o patch
1. Use a sua ROM japonesa: 2 MB (2.097.152 bytes), sem cabeçalho, MD5 `4442fa1537a32909dd1c6d914a12c246`. Se o arquivo tiver 2.097.664 bytes, retire antes o cabeçalho de 512 bytes.
2. Abra o Floating IPS ou o Lunar IPS, escolha **um** `.ips` e depois a ROM. Aplique sempre na ROM japonesa limpa, nunca em uma já traduzida.
3. **Não expanda a ROM por conta própria.** O patch já traz a expansão: leva a ROM de 2 MB para 4 MB sozinho. Se você já a expandiu para 4 MB, o patch também funciona.
4. Confira o resultado: 4.194.304 bytes e um destes MD5 (v14.0):

| Patch | MD5 da ROM com o patch |
|---|---|
| PT-BR | `e352544b6809447404ef138e55c3f974` |
| PT-BR MSU-1 | `9ba1c873647f7c5c0b2cccfa71d900f1` |
| EN-US | `2ef8819842c31c859bff3e295faf8558` |
| EN-US MSU-1 | `caa42aebd9e669b059b8b8ba08372902` |

- **Continua com 2 MB, tela preta ou trava?** O programa não expandiu o arquivo. Aplique de novo com o Floating IPS ou o Lunar IPS.
- **Emulador que aplica sozinho (`.ips` ao lado da ROM)?** Se falhar, gere antes o arquivo já com o patch e abra esse.

### Destaques das últimas versões
- **v14.0 — bolas de energia:** o Rei Gan do Yusuke, da Genkai e do Sensui e o ↓+Y do Bui ficam na tela o voo todo. No jogo japonês a bola saía cedo e a cena ficava vazia.
- **v14.0 — cenas mais rápidas:** 46% menos quadros perdidos que o jogo japonês no total dos golpes; a carga do Purgatório do Hiei roda na velocidade cheia.
- **v14.0 — textos:** créditos em inglês na ordem ocidental, nomes de golpe centralizados e leituras em cima das falas recalculadas para todos os nomes.
- **Modo HD (opcional):** filtros de suavização para Snes9x e RetroArch no Windows, Linux e Mac, com passo a passo em [`hd/`](hd/README.md).
- **Conjunto MSU-1 Anime:** músicas da trilha do anime em todas as cenas, com o mesmo patch MSU-1 da v14.0. Lista das faixas e o script que gera os `.pcm` a partir dos seus CDs: [`LEIA-ME_MSU-1_1994_Anime.txt`](docs/msu1/LEIA-ME_MSU-1_1994_Anime.txt).
- **v13.2 — correções de texto:** resultado do Torneio, anúncio do vencedor (Yūsuke, Tōya, Yōko) e apresentação de golpes, sem letras grudadas nem cores erradas.
- **v13.1 — teste de som:** nas opções, FAIXA agora vai de 00 a 11: 10 é a música de vitória no Torneio e 11 a do encerramento, que o original deixou de fora. Com o patch MSU-1, VOZ toca ali também as vozes melhoradas.
- **v13.0 — jogue com o Karasu sem máscara:** na seleção, aperte R duas vezes no Karasu e ele começa a luta já transformado, loiro e sem a máscara, e fica assim até o fim. O jogo tinha essa forma, mas só a mostrava no meio da luta. Ela tem cor alternativa, retrato e imagem de VS próprios, tudo feito com a arte do jogo. Vale para os dois jogadores, no um contra um, em Equipe e no Torneio.
- **v13.0 — cada jogador vê a própria escolha:** o retrato mostra a cor e a forma de quem está com o cursor em cima, para todos os lutadores.

![Karasu, Yōko, Genkai jovem e Toguro 100% na seleção (montagem)](docs/img/select_forms_ptBR.png)

- **v12.7 — correções de imagem e texto:** sem o quadro preto no ↓+X do Jin e no ↓+Y do Bui (vinha desde a v11.1); sem o Itsuki embaralhado no ↓+A; sem o clarão verde no ↑+A do Shishiwakamaru (existe também no jogo japonês). A leitura japonesa de 14 falas agora é a do original. O Hiei agora diz "Não subestime o Jagan!".
- **v12.6 — correções de texto:** a leitura japonesa sobre três golpes agora é a do original: Purotekuto (Aura de Defesa), Batoru (Aura de Combate) e Kuesutā Main (Mina do Dominador). Em inglês, "Hunf" virou "Hmph" e a mensagem da mina não diz mais que o alvo é o Karasu.
- **v12.5 — caixas de nome em 1J vs 2J:** os dois lutadores têm agora a caixa atrás do nome e do título na seleção, como nos outros modos.
- **v12.5 — R avança, L volta:** na seleção, R vai para a próxima versão do lutador (cor, forma) e L volta para a anterior. Antes os dois só avançavam.
- **v12.5 — as outras 62 vozes (MSU-1):** o arquivo `.msu` novo traz também as falas que não existem no CD: as amostras do cartucho na velocidade da gravação do CD, com um ajuste leve. As 87 do CD são as mesmas.
- **v12.4 — ROM de 4 MB exatos:** o patch agora gera uma ROM de 4 MB, com o byte de tamanho e a soma de verificação certos. As versões anteriores davam tela preta no MiSTer, a não ser que se fizesse isso à mão (diagnóstico de Akira fubuki). O jogo é igual ao da v12.3.
- **v12.3 — cor do romaji:** o romaji acima do nome dos golpes voltou a ser azul-claro. Estava branco na v12.1 e na v12.2.
- **v12.2 — crédito do título:** a tela de título agora indica o idioma nas duas versões (PT-BR / EN-US), com a linha de crédito mais curta. O resto do jogo é igual ao da v12.1.
- **v12.1 — barras com nome:** cada barra da luta tem agora o nome ao lado (VIDA, GARRA, PRUMO, ENERGIA) e o painel original voltou a aparecer inteiro. Corrige também a tela de comandos.
- **v12.0 — música e vozes juntas (patch MSU-1):** 87 falas do CD, de 9 personagens, tocam agora no chip de som do SNES em 16 kHz (quase o triplo da qualidade original) enquanto o MSU-1 toca a música. Quem tem essas vozes aparece com moldura ciano na seleção. As vozes vêm no arquivo `.msu`, não no patch; sem ele, tocam as originais. O patch sem MSU-1 é o mesmo jogo da v11.2.
- **v11.2 — espaços do romaji:** os nomes dos golpes não quebram mais no meio da palavra ("Tra ceEye" agora é "Trace Eye", "Mu ddyBomb" é "Muddy Bomb"). 75 falas em português e 92 em inglês ajustadas.
- **v11.1 — correções gráficas:** sem quadro embaralhado ou pela metade no ↓+B do Karasu, na entrada do Kamiya e do Itsuki, na aura do Bui e na planta do Kurama (erros do jogo japonês original), e romaji colado ou sobreposto corrigido em 5 falas em português e 22 em inglês.
- **v11.0 — MSU-1:** patches opcionais que tocam a música do CD (original ou remix) ou as vozes do CD de 9 lutadores. Arquivo em falta volta ao som do SNES.
- **v10.0 — paletas alternativas:** na seleção, L / R sobre o cursor alternam o lutador entre a paleta 1 e a 2 (moldura dourada no retrato). Vale em todos os modos: Combate Solo, Equipe, Torneio e Campeonato (chave, ordem das equipes, ordem definida, VS e luta).
- **v10.0 — transformações sem o código secreto:** L / R também levam a Youko Kurama, Genkai jovem e Toguro 100% (sem precisar do BABYBABY).
- **ptBR v9.28–v9.33:** placa CPU redesenhada no estilo da etiqueta COM original; etiquetas 1J / 2J com um J no estilo do P original (o mesmo J da placa "Escolha o tipo de combate").
- **enUS v9.20 / ptBR v9.31:** o marcador "2" do jogador 2 sobre o retrato agora é azul, como no original japonês (estava vermelho).
- Jogo irmão: a tradução de 1993 agora usa as mesmas cores cinza do Toguro 100% e as mesmas formas de letra do CPU deste jogo.

### Barras da luta
| Barra | Português | Inglês | O que é |
|---|---|---|---|
| Amarela / vermelha (topo) | VIDA | LIFE | 体力: ao chegar a zero, perde a luta |
| Vermelha (meio) | GARRA | GUTS | 闘気 (*tōki*, espírito de luta): enche enquanto se segura uma direção; quanto mais cheia, melhor sai a ação |
| Azul | PRUMO | STANCE | 気 / 体勢 (equilíbrio): baixa ao levar golpes; em zero, o lutador cai. BP nos itens |
| Segmentos verdes | ENERGIA | ENERGY | 霊: gasta nas técnicas e nos ataques espirituais. MP nos itens |
