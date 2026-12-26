# Yū Yū Hakusho Tokubetsu-hen (SFC, Namco, 1994) — English & Brazilian Portuguese translation

🇬🇧 English | 🇧🇷 [Português](#português)

![Preview of the translation](docs/preview.png)

## English

Fan translation (English and Brazilian Portuguese) of *Yū Yū Hakusho: Tokubetsu-hen* (Super Famicom, 1994), built on stoneboat65816's Vietnamese project. Sister project of [Yuyu-Hakusho-1993_SFC](https://github.com/maioni/Yuyu-Hakusho-1993_SFC).

**Current version: ptBR v12.0 / enUS v12.0.** This repository does **not** contain the ROM. You need your own Japanese ROM (2 MB, headerless).

### Patches
- English: `enUS/patch/YuYuHakusho1994_enUS_v12.0.ips`
- Brazilian Portuguese: `ptBR/patch/YuYuHakusho1994_ptBR_v12.0.ips`
- MSU-1 (CD music, original or remix set, plus CD voices): `..._v12.0_MSU-1.ips`

The MSU-1 audio is **not** included; see `docs/msu1/` for the tables and how to make the `.pcm` files.

Apply the IPS to the Japanese ROM (Lunar IPS, Floating IPS, etc.). Older patches stay in the same folders. Per-version details: `docs/RELEASE_NOTES.md`. Project folders: `enUS/` and `ptBR/` (the Vietnamese project remains at the repository root).

### Highlights of the latest versions
- **v12.0 — music and voices together (MSU-1 patch):** 87 CD lines of 9 fighters now play on the SNES sound chip at 16 kHz (about three times the original quality) while MSU-1 plays the music. Fighters with these voices have a cyan frame on character select. The voices come in the `.msu` file, not in the patch; without it the original voices play. The patch without MSU-1 is the same game as v11.2.
- **v11.2 — romaji spacing:** move names no longer break in the middle of a word ("Tra ceEye" is now "Trace Eye", "Mu ddyBomb" is "Muddy Bomb"). 92 English and 75 Portuguese lines adjusted.
- **v11.1 — graphic fixes:** no more scrambled or half-drawn frame on Karasu ↓+B, Kamiya and Itsuki's entrances, Bui's aura and Kurama's plant (bugs in the original Japanese game), plus glued or overlapping romaji fixed in 22 English and 5 Portuguese lines.
- **v11.0 — MSU-1:** optional patches that play either the CD music (original or remix) or the CD voices of 9 fighters. A missing file falls back to the SNES sound.
- **v10.0 — alternate palettes:** on character select, L / R on the cursor switches the fighter between palette 1 and 2 (gold frame on the portrait). Works in every mode: one-on-one, Team, Tournament and Championship (bracket, team order and result screens, VS and fight).
- **v10.0 — transformations without the secret code:** L / R also reaches Youko Kurama, young Genkai and Toguro 100% (no BABYBABY needed).
- **ptBR v9.28–v9.33:** CPU plate redrawn in the style of the original COM tag; 1J / 2J tags with a J in the style of the original P (same J as the "Choose the type of match" plate).
- **enUS v9.20 / ptBR v9.31:** the player-2 cursor mark ("2") over the portrait is now blue, as in the Japanese original (it was red).
- Sister game: the 1993 translation now uses the same gray Toguro 100% colors and the same CPU letter shapes as this game.

## Português

Tradução de fãs (inglês e português do Brasil) de *Yū Yū Hakusho: Tokubetsu-hen* (Super Famicom, 1994), baseada no projeto vietnamita de stoneboat65816. Projeto irmão do [Yuyu-Hakusho-1993_SFC](https://github.com/maioni/Yuyu-Hakusho-1993_SFC).

**Versão atual: ptBR v12.0 / enUS v12.0.** O repositório **não** contém a ROM. Use a sua ROM japonesa (2 MB, sem header).

### Patches
- Inglês: `enUS/patch/YuYuHakusho1994_enUS_v12.0.ips`
- Português do Brasil: `ptBR/patch/YuYuHakusho1994_ptBR_v12.0.ips`
- MSU-1 (música do CD, original ou remix, mais vozes do CD): `..._v12.0_MSU-1.ips`

O áudio do MSU-1 **não** está incluído; veja em `docs/msu1/` as tabelas e como gerar os `.pcm`.

Aplique o IPS na ROM japonesa. Patches antigos ficam nas mesmas pastas. Detalhes por versão em `docs/RELEASE_NOTES.md`.

### Destaques das últimas versões
- **v12.0 — música e vozes juntas (patch MSU-1):** 87 falas do CD, de 9 personagens, tocam agora no chip de som do SNES em 16 kHz (quase o triplo da qualidade original) enquanto o MSU-1 toca a música. Quem tem essas vozes aparece com moldura ciano na seleção. As vozes vêm no arquivo `.msu`, não no patch; sem ele, tocam as originais. O patch sem MSU-1 é o mesmo jogo da v11.2.
- **v11.2 — espaços do romaji:** os nomes dos golpes não quebram mais no meio da palavra ("Tra ceEye" agora é "Trace Eye", "Mu ddyBomb" é "Muddy Bomb"). 75 falas em português e 92 em inglês ajustadas.
- **v11.1 — correções gráficas:** sem quadro embaralhado ou pela metade no ↓+B do Karasu, na entrada do Kamiya e do Itsuki, na aura do Bui e na planta do Kurama (erros do jogo japonês original), e romaji colado ou sobreposto corrigido em 5 falas em português e 22 em inglês.
- **v11.0 — MSU-1:** patches opcionais que tocam a música do CD (original ou remix) ou as vozes do CD de 9 lutadores. Arquivo em falta volta ao som do SNES.
- **v10.0 — paletas alternativas:** na seleção, L / R sobre o cursor alternam o lutador entre a paleta 1 e a 2 (moldura dourada no retrato). Vale em todos os modos: Combate Solo, Equipe, Torneio e Campeonato (chave, ordem das equipes, ordem definida, VS e luta).
- **v10.0 — transformações sem o código secreto:** L / R também levam a Youko Kurama, Genkai jovem e Toguro 100% (sem precisar do BABYBABY).
- **ptBR v9.28–v9.33:** placa CPU redesenhada no estilo da etiqueta COM original; etiquetas 1J / 2J com um J no estilo do P original (o mesmo J da placa "Escolha o tipo de combate").
- **enUS v9.20 / ptBR v9.31:** o marcador "2" do jogador 2 sobre o retrato agora é azul, como no original japonês (estava vermelho).
- Jogo irmão: a tradução de 1993 agora usa as mesmas cores cinza do Toguro 100% e as mesmas formas de letra do CPU deste jogo.

