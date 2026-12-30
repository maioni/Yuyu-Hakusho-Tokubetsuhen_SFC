# SPEC — Yū Yū Hakusho Tokubetsu-hen (SFC): EN-US and PT-BR translations

Reference for how the project is built and the technical facts learned. Read this before changing anything.

## 1. Goal and scope
- Two translations of the SNES/SFC game, both based on stoneboat65816's Vietnamese project (repo root, never modified):
  - `enUS/` — English, version **1.0**, patch `enUS/patch/Yuyu_enUS_v1.0.ips`
  - `ptBR/` — Portuguese (Brazil), version **8.0**, patch `ptBR/patch/Yuyu_PTBR_v8.0.ips`
- Each folder is self-contained and builds with its own `.bat` (`Yuyu_enUS.bat` / `Yuyu_ptBR.bat`: Atlas inserts text, xkas applies code and graphics) on top of the headerless 2 MB Japanese ROM (`YuJ.smc`).
- The repo never contains the ROM. Credit line on the title: `PT-BR MAIONI-2026 STONEBOAT-2025` / `EN-US MAIONI-2026 STONEBOAT-2025`. Set it with `tools/title/credito.py` on the finished ROM. In Portuguese it uses 29 of the 29 free tiles: a longer text does not fit.
- User workflow: compile locally in `C:\Users\admin\Downloads\Yuyu-Hakusho-Tokubetsuhen_SFC`. The old `...-main` folder must not be touched.

## 2. ROM layout facts (LoROM, 2 MB base)
| Item | Location |
|---|---|
| Battle text (2-byte chars) | file offset `0x310000`; must end below `0x318000` (EN ends `0x313c0c`, PT `0x313eea`) |
| Serifu / tutorial text | file offset `0x320000`, single-byte table `serifu_PTBR.tbl` (UTF-8 BOM) |
| Title map / set | `title_map` at `0x290800` (2048 B), `title_set` at `0x291000` (15584 B) |
| Ruby (romaji) glyphs | `0x2010F0 + code*32` (4 tiles x 8 rows, 1bpp); width table `0x201000` |
| HUD label tiles / row | `0x382080` (17*32 B) / `0x3822C0` (64 B), via hooks in `code.asm` at `$F0:A000/A040` |
- Title tilemap is copied to WRAM `$7F:0000` and tiles to `$2000` (`redraw_title` in `code.asm`). Max 496 tiles in `title_set`.
- "PRESS START" is not in the title tilemap: it is blinked by DMA to VRAM `$6220` (`title.asm`); source still to be located.

## 3. Text formats
- Battle text: `battle_text_*.txt`, Atlas format with `#JMP/#WRITE` lines; `<name>` = fighter name; `<end>` ends a line. Lines starting with `//` are the original Japanese (ignored). No `'` exists in the battle font.
- Serifu text: tags `<line>`=F0, `<pause>`=F6, `<clear2>`=F5, `<end>`=FF. No `=` in the serifu font (use `:`). Characters `. ( ) : -` exist. A page may have up to 4 lines.
- Ruby (romaji) pieces: `<$XX><$20>` is ONE 16-bit word `0x20XX`. The engine copies 32 bytes (4 tiles) of glyph `XX` into a row buffer at the tile of the **previous drawn character's start x**, plus 1 tile. Placement rule (verified): `tile = (x_start_of_previous_char >> 3) + 1`. A later piece overwrites the last tiles of an earlier one, so a piece must start at `>= previous tile + ink tiles`. If it does not, letters are cut off (bug seen as "ReGan"). `tools/ruby/val2.py` checks this; `tools/ruby/fixr.py` fixes it by moving the piece one character to the right.
- Known leftover: the long "Mine of the Ruler" / "Mina do Dominador" line (5 pieces) still overlaps.

## 4. Fight bars (v12.1)
- Names: LIFE / VIDA (red, centre of the top), GUTS / GARRA (white; 闘気), STANCE / PRUMO (blue), ENERGY / ENERGIA (yellow). Built by `tools/hud/letras94.py`, applied to the compiled ROM before `msu94.py` / `msu94_hq.py`.
- The letters are on BG3 (the layer of the coloured bars) over the original panel: map `$3C00`, rows 1, 20, 22 and 26; tiles `$1F0-$1FF` (debug digits) and `$1E8-$1EF` (always empty). Routine and tables at `$F0:A000` (where the old strip was), hooked at `$ED:803F`; counter in `$7F:FE20`. While the fight is idle it rewrites four table items per frame.
- Colours: CGRAM 17 (unused magenta filler in the original) becomes white for GUTS / GARRA (BG3 palette 4). Do not touch CGRAM 5: it is the light blue of the romaji (v12.1 and v12.2 made it white by mistake). CGRAM 9 (shade of the yellow star) becomes near black, the outline of ENERGY. In 18 real fights only colours 0 and 31 changed; do not use 31 (it tints the scene).
- The old bottom strip (`tools/hud/glued_labels.py`, tilemap row 30) is still in `code.asm`; `letras94.py` puts back the original Japanese calls and panel colours, so the panel art is whole.
- Meaning from the Japanese game: red orb 愛 = 体力 vitality (HP); teal orb 気 = 体勢 posture/balance (BP); yellow orb 霊 = 霊気 spirit energy (MP). Used with Y or A alone (no direction); taken by whoever lands the next hit after the orb appears in the middle sphere; square orbs restore more than round ones. Life words: P1 `$0E1E`, P2 `$101E`; energy (max 25) `$0E22` / `$1022`. The HP/BP/MP letters on the orbs and the R+direction recovery are stoneboat additions (`kaifuku` in `code.asm`: R+Left BP, R+Right spirit, R+Up HP).

## 5. Title screen
- Credit line and logo text are rendered into `title_set/title_map`; tools in `tools/title/` (`apply.py` credit, `up.py` moves top text up, `grad.py` gives SPECIAL EDITION the same row gradient as EDIÇÃO ESPECIAL, `gf.py` redraws "Ghost Files").
- Palette indices of the banner text: 1 white, 12 cream, 11 gold, 15 dark gold, 13 brown; rows 104-112 gradient 1,1,12,12,11,11,15,13,13.

## 6. Tooling (all local, ephemeral paths under /tmp in the original session)
- `tools/ruby/atl.py` — mini Atlas (`insert(rom, txt, tbl)`).
- `tools/emu/mkips.py JP.smc new.smc out.ips` — IPS writer; always verify that applying the IPS to the JP ROM reproduces the new ROM.
- `tools/emu/emu.py` — snes9x libretro harness (screenshots, VRAM dump); `hud3.py`, `title4.py` boot to a fight / title screen.
- Patching a compiled ROM directly (without xkas): write the new bins at the offsets in section 2, then run `atl.insert` for text.

## 7. Terminology (decided)
- Orbs/HUD: 体力 Life Points = HP, 気 Stance (体勢) Points = BP (bar name since v12.1: STANCE / PRUMO), 霊 Spiritual Energy Points = MP (documented in both READMEs and the tutorial page).
- Names: Japanese romanization (Yūsuke, Kurama...); special moves translated, with romaji above (ruby).

## NMI time (v12.1)
- The end of the NMI (`$E0:9025`) sends the button settings graphics to VRAM in slices. With `$400` bytes per frame there was no time left, so anything added to the NMI cut the end of each slice (yellow garbage, v11.1 to v12.0). `tools/patch_motor.py` makes the slices `$200`. Check that screen after adding NMI code.

## Findings of 2026-11-13
- ROM size matters: a build whose size is not a power of two (e.g. the Vietnamese 3,309,568 B) shows garbage backgrounds in snes9x; padding with zeros to 4 MB fixes it (EN/PT at 3,678,976 B work in snes9x but gave a black screen on MiSTer; since v12.4 `tools/expande4mb.py` makes exactly 4 MB, size byte $0C).
- `enUS/Narrator/narratorNN.bin` / `nameNN.bin` are generated by `Narrator/Narrator.bat` (Insert.exe). `tools/narr/insert.py` is a Linux stand-in (verified byte-identical against the PT bins, except name bins that were hand-edited).
- Linux build without Atlas: copy the last real build, then `xkas -o rom main.asm` over it (xkas-plus from github.com/devinacker/xkas-plus). Needs `Font/furigana.bin` (from `Font.rar`) and `Opening/star.bin` (file is `Star.bin` in git; case matters on Linux).
- Sound screen: JP 'No.' + digit glyphs live at the end of `preset.bin` (VRAM $F200). Key-config header lines: `tools/cfg/hdrlines.py`.
- PT plate 'Combate Livre': `tools/plates/combate_livre.py` redraws `square01_set.bin`.
- Still open (not done):  Rank plate frame, Type 1/2 plates (they are not in config_map; probably sprites), stray yellow/grey block between 'Weak' and 'high' on the EN key-config screen.
- Move-list icons (attract mode, `Opening/intro_bg1_*`): restored pixel-identical to JP: tiles VRAM $7AC0-$7BFF of `intro_bg1_set.bin` (offset $2C0), palettes 4-7 of `intro_bg1_col.bin`, map row 10 cols 2-3 = $1DB8,$1DB6. Reach the screen by waiting on the title (attract mode).
- Key-config A/B/X/Y icons: JP tiles (shaded) restored by `tools/cfg/icons2.py` (JP VRAM dump + JP palette 7, colours mapped to the nearest of the 15 `config_col` colours); config_set grows to 282 tiles, `draw_keyconfig` DMA length is now #$2340.
