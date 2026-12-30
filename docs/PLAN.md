# PLAN / HISTORY — Yū Yū Hakusho Tokubetsu-hen translations

Working log. Update it at the end of every work session. Contains the full chronology (section "History") and the open items.

## History (from the first draft to today)
Sources: `ptBR/NOTAS_PTBR.md` (per-version notes, kept in full), `git log`, and this working session.
Dates are commit dates; the PT-BR work before 2026-11-05 happened outside git (the repo starts with the upload of v4.0), and its early notes (before v2.15) were never itemised, so they are summarised from `NOTAS_PTBR.md`.

### 0. Base project (not ours)
- stoneboat65816's Vietnamese translation (2025-04 / 2025-07 uploads at the repo root): variable-width font, romaji ("furigana") mechanism, button-timing extras, serifu intro text. Our folders reuse its code and never modify it.

### 1. PT-BR, first stage: text only (draft → v2.x)
- **Draft:** 280 of 281 battle entries translated from the Japanese comments; fighter names; glossary (Rei Gan, Espada Espiritual, Mãos Sombrias, Mina do Dominador...). Nothing tested at that point.
- **serifu (intro text):** adapted, not translated literally (credits stoneboat, drops Vietnamese-specific text). Narrator texts (39 lines + 20 names) translated from Vietnamese.
- **ç glyph** drawn in the battle font (tile 41) and the dialogue font (glyph 38). `Yuyu_ptBR.bat` created to build next to the Vietnamese project.
- **Menu graphics** still in Vietnamese at this stage (square*, config, rank, preset, opening, ending, title).

### 2. PT-BR v2.15 → v2.45: menus, graphics, engine fixes
- v2.15-2.28: plates ("Livre", "Opções", rank "Classe"), fighter-select professions in a bigger/thin font, narrator colours, new VS graphic, key-config ring, name shadows, intro text colour, "Apresentado o PROJETO" screen.
- v2.17: battle text format `Nome 「fala」` (new 「 」 glyphs, widths in `tournament.asm`).
- v2.29-2.32: VS sprite sizes, defeat frames restored, Dimensão stripes traced to the special-DMA variables living in game RAM (moved to `$7F:FFD0`).
- v2.33: **romaji fix #1** — the 「 」 width was written over the romaji table; piece positions recomputed (45 lines).
- v2.34-2.41: Dimensão/credits corruption finally traced to data crossing the 64 KB bank limit; fixed with aligned static copies at `$F08000` / `$F09000`. Toguro 100% in the select screen, all profession lines redrawn.
- v2.42-2.45: team-order screens, "EQUIPE" credit, Ponta/Meio/Fim plate colours, Kurama's plant summon with romaji.

### 3. PT-BR v3.x: romaji everywhere
- v3.0 renumbering of 2.45. v3.1-3.11: 76 new ruby pieces (`Font/ruby_extra.bin`, codes `$76-$C1`), romaji over every move/line that has furigana in the Japanese original (Toguro, Kuwabara, Kamiya, Karasu, Yoko...).
- v3.12-3.15: VS graphic redone from the user's drawing and retouched by hand. v3.16: new brush-style "FIM". v3.17: Western name order (Yūsuke Urameshi) and macrons (Yūsuke, Tōya, Yōko).

### 4. PT-BR v4.0 → v5.7
- v4.0 (first version committed to git, 2026-11-05): title screen layout (copyright block and credit line down one tile row, "Relatório do Mundo Espiritual" raised), demo move list with Western names.
- v4.1a-j: battle checks against the original; narrator brackets 『 』 (codes `$F2/$F3`); `<name>` spacing rule (name + last letter); team header "TIME Toguro"; Ponta/Meio/Fim plates recoloured to indices 1,2,5,9; Cancelar without box.
- v5.0 consolidation; **v5.1 (2026-11-06): romaji repositioned (44 lines), IPS v5.1 published**, README with patch instructions and previews.
- v5.3-5.7: demo move list redone, ending cast/staff in Western order, Karasu "Trace Eye" piece fixes, opening credits (maioni / sniperdmaa), final credits "Projeto em pt-BR".

### 5. PT-BR v6.0 → v6.6 (2026-11-09)
- v6.0-6.4: every menu plate redrawn in the game's thin font (modes, arenas, Continuar/Desistir, sound screen, key-config bars, Tipo 1/2). v6.3 fixed an overflow of bank `$C8` (config_set too big) that corrupted palettes.
- v6.5: names back to white-on-grey (shared tiles between sound and select screens); tournament text speed.
- v6.6 (IPS v6.6, preview and README updated): Livre plate hand-drawn from the user's reference, arena boxes, TIME header for Toguro, loser's team header bug fixed in `load_team_name`, "Apresentando o" on the presentation screen.

### 6. English (enUS) 2026-11-10 → 11
- 2026-11-10: English draft of battle text, names, intro and narrator (v0.1, text only) → full build project copied into `enUS/` → v0.2 (English opening/title/ending graphics) → menu plates, arenas, fighter titles, END screen, tournament texts, key-config screen → IPS v0.3 renamed **v0.8** (matches build number) → preview and README.
- 2026-11-11: **v0.9** select-screen titles (Hiei "Jagan - Flying Shadow", Kamiya Doctor, Hagiri Sniper, Yoko Demon Fox, young Genkai Masked Fighter), Jin "Wind Master", Itsuki "Gatekeeper", names centred, Toguro labels.

### 7. Joint v0.9 (EN) / v7.0 (PT) — 2026-11-11 → 12
- ptBR v6.7 (select-screen titles) renamed **v7.0** on 2026-11-11.
- Fight HUD labels under the bars: first "Life/Spirit/Energy", then the orb research (red 愛 = vitality, teal 気 = balance, yellow 霊 = spirit energy) led to the user's choice **kanji + abbreviation** (HP / Bal BP / Energy MP; HP / Equi BP / Energia MP); orbs explained in READMEs and a new tutorial page; labels re-centred.
- Romaji: EN got furigana over 137 + 33 lines (ported from PT placement), PT +32 lines; today's simulation of the engine found overlapping pieces in 24 EN / 4 PT lines (fixed 23 + 3), including "Rei Gan".
- Move list text starts at x=40; Hiei "Evil Flame".
- Title: credit line `V0.9 EN-US 2026 MAIONI / SNIPERDMAA - STONEBOAT 2017-2025` (PT `V7.0 ...`), top text raised 6 px, EN SPECIAL EDITION gradient copied from PT, "Ghost Files" redrawn (the "s" looked like a "2").
- Battle text fixes from the user's screenshots (Ura-otoko lines, "Broke through!!", Kage spacing, PT spirit-attack wording).
- `docs/SPEC.md`, `docs/PLAN.md` and `tools/` added.

### Version map
| Line | Versions | Last IPS |
|---|---|---|
| PT-BR | draft, 2.15-2.45, 3.0-3.17, 4.0-4.5, 5.0-5.7, 6.0-6.6, 6.7 → **7.0** | `ptBR/patch/Yuyu_PTBR_v7.0.ips` |
| EN-US | 0.1, 0.2, 0.3→0.8, **0.9** | `enUS/patch/Yuyu_enUS_v0.9.ips` |

### 8. v12.0 → v12.1 (2026-12-26)
- v12.0: MSU-1 music and CD voices together (87 lines, 16 kHz, `.msu` stream), cyan frame on character select.
- v12.1: names next to the bars (user's choice: one word per bar, no kanji and no HP / BP / MP), original panel back, button settings screen fixed.
- v12.2 (2026-12-27): title credit with the language in both versions (user's wording: STONEBOAT-2025).
- v12.3 (2026-12-27): romaji above the move names light blue again (broken by the v12.1 bar names).
- v12.4 (2026-12-27): exact 4 MB ROM, size byte $0C and checksum, for MiSTer (`tools/expande4mb.py`, always the last step).
- v12.5 (2026-12-28): name boxes on 1P vs 2P (user's option B), R forward / L back, the 62 voices that are not on the CD (user's option A: no synthetic treble, it sounded metallic), PDF guide in `docs/guide/`.
- v12.6 (2026-12-28): text fixes from `tools/ruby/textos126.py` (romaji of Bui's auras and of the Ruler Mine, EN Hmph, EN mine message without a name).
- v12.7 (2026-12-28): `ajustes` in `tools/patch_motor.py` (mode 7 scenes keep their sprites, same fighter returning with new graphics stays hidden until they arrive, aura colour waits one frame after a fade) and `tools/ruby/textos127.py` (readings). Run both over the v12.6 ROMs, motor first.
- v13.2 (2026-12-30): text fixes, `tools/textos_v132.py` runs on the finished v13.1 ROMs (standard and MSU-1).
- v13.1 (2026-12-30): sound test. `tools/msu1/som94.py` runs on the finished v13.0 ROM (standard and MSU-1, code at `$EC:B200`, RAM `$7F:FE54`). The voice test now uses the fight voice queue (`$80:FC72`, stepped with `$80:FBD0` every frame), so it streams from the `.msu`; the track list has 12 entries (songs 8 and 10 of `$80:FB78` added). The ending uses one song only (track 12) from the cast list to the FIM screen, about 4 minutes. Tournament victory = track 11, attract move demo = track 8, tournament bracket = track 10 (6 to 8 s at a time), Itsuki ↑+Y = track 7.
- v13.0 (2026-12-29): unmasked Karasu on character select. `tools/paletas/karasu94.py` runs on the finished v12.7 ROM (rebuilds the palette code at `$EE:8000`, new code at `$EE:9100`, data at `$EE:A000`, VS entry at `$89:F930`) and fixes the checksum. The form is state `$28` in `$0E1A`; `$0E18` = `$28` picks the unmasked art, set only at fight start (`$80:A068`) because the VS screen has no picture for it. `$82:E715` (end of the timed transformation) is skipped when the form was picked on select. Portrait tiles go through the game's own VRAM queue (`$0C80`) so they change in the same frame as the colors.
- Widescreen: tested and dropped by the user (2026-12-28).
- Idea on hold: smaller voice blocks (`MAXB=4`) to halve the 2-3 frame hiccups.

## Open items
1. **Tutorial 4th line glitch** (all dialogue boxes): the 4th text line shows a horizontal line through the letters. The original also has 4-line pages (25 pages with 3 `<line>`); the box clears 0x1000 bytes (4 lines x 64 tiles). Suspect: the dialog tilemap (`serifu_map.bin`) rows or the tile offset of line 4. Next step: compare rendered VRAM of line 4 against the map.
2. **PRESS START / PRESSIONE START** should look the same in both versions (size, font, position). Find where the text is stored first (blinking DMA to VRAM `$6220`, see SPEC).
3. Title element positions differ between EN and PT (logo, banner, press start); user noticed, wants them aligned.
4. "Mine of the Ruler" / "Mina do Dominador" ruby overlap.
5. Visual check in game of the 26 romaji lines changed (Rose Whip, Yo-Yo, bombs, Bui, Kamiya, Hagiri, Sensui).
6. Black screen after the Sensui demo / ending FIM screen (to investigate).
7. Done (2026-12-30): orbs confirmed in game. They show up in the middle sphere, go to whoever lands the next hit, and are used with Y or A with no direction held. Round / square: HP +23% / +29% of full life, BP part / all of the stance, MP about +6 / +9.
8. Open glitches (list in `docs/GLITCHES.md`; add every new one found during any analysis).
9. User actions: delete remote branch `ptbr-translation`; decide what to do with the old `...-main` folder (never delete without explicit confirmation).

## Working rules
- Update only the project folder without `-main`; never touch the old one.
- After any ROM change: regenerate both IPS, verify IPS-on-JP equals the build, copy changed files to the PC folder, commit and push.
- Commit trailers: `Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>` and `Claude-Session: ...`.
- Verify visually (emulator screenshot) before telling the user something is fixed; say plainly what was not verified.

- v8.0 (PT-BR) / v1.0 (EN) built 2026-11-13: sound-screen JP digits, key-config header lines, "Combate Livre" plate (PT), title credit line V8.0/V1.0, EN narrator bins regenerated in repo. Open: shaded JP A/B/X/Y icons, Rank plate frame, Type 1/2 plates.

- v8.1 (PT-BR) / v1.1 (EN) built 2026-11-14: text-free plates + label drawn by script (`tools/plates/modes.py` for the 4 mode plates, `tools/plates/menus.py` for Free Battle / Options / Difficulty / Sound / Buttons; condensed-caps pixel font from `tools/font/bigfont2.py`). Strips keep the original game's pixels (JP screenshots in `tools/plates/ref/jp_*.png`), only the pixels under the Japanese lettering come from the clean squares (`docs/reference-art/`). Tile maps measured in the emulator (`ref/menu_tilemaps.json`). Title credit line V1.1 / V8.1 (`tools/title/apply.py`). IPS: `enUS/patch/Yuyu_enUS_v1.1.ips`, `ptBR/patch/Yuyu_PTBR_v8.1.ips`. Also: arena plates (`menus.py`), sound-screen plates (`tools/plates/sound2.py`), team-order screen First/Mid/Last + Cancel (`tools/plates/order.py`; Cancel cell body repainted from `ref/27_ordem_equipe_sem_texto.png`). Retry-screen Continue/Give Up plates (`tools/plates/retry.py`, `square14_set.bin`). Options background text stays (part of the art).
- Fight HUD labels redone, kanji first and glued: 体力HP / 気StanceBP / 霊EnergyMP (PT 気PrumoBP / 霊EnergiaMP); 体勢 = posture checked in the Japanese. EN v1.2, PT-BR v8.2 (`tools/hud/glued_labels.py`).
