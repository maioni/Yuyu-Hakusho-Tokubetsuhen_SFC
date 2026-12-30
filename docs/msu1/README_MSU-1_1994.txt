YU YU HAKUSHO TOKUBETSU-HEN (1994) (SFC) - MSU-1
Which CD track (MP3/FLAC) matches each game .pcm file
=====================================================

1. HOW MSU-1 FINDS THE FILES
----------------------------
All files go in the SAME folder and share the SAME base name as the ROM:

    RomName.sfc        <- ROM with the MSU-1 patch applied
    RomName.msu        <- voices (v12.0); empty = SNES voices
    RomName-1.pcm      <- track 1
    RomName-2.pcm      <- track 2
    ...

Rules:
- The number comes after a hyphen, with no leading zeros: "-1", "-2", "-10"
  (never "-01").
- If you rename the ROM, rename the .msu and every .pcm the same way.
- A missing .pcm track falls back to the original SNES (SPC) music.

In the provided packs the base name is already:
    1994: YuYuHakusho1994_MSU1  (e.g. YuYuHakusho1994_MSU1-3.pcm)

Since v12.0 the voices of 9 fighters play together with the music. They come in
the .msu file (87 CD lines, 16 kHz), not as .pcm tracks. Fighters with these
voices have a cyan frame on the character select screen. Since v12.5 the .msu
file also holds the other 62 lines, taken from the cartridge.

Emulators with MSU-1 support: Snes9x, bsnes/higan, Mesen (Mesen2/MesenCE)
and Super ZSNES 0.201 or newer. The old ZSNES (1.51) does NOT support it.


2. MP3/FLAC DO NOT WORK JUST BY RENAMING
---------------------------------------
MSU-1 only reads .pcm: 16-bit, stereo, 44100 Hz PCM with an 8-byte header
("MSU1" + the loop point in samples). Each MP3/FLAC has to be CONVERTED to
.pcm, and only then given the name from the tables below.

Note: the CD tracks end with a fade-out and have no loop point. In this
pack each .pcm was converted from the CD (tracks 11-22) and cut where the
song repeats, before the fade, with the loop point aligned to the sample.
All 12 tracks come from the CD.


3. TABLE - YU YU HAKUSHO TOKUBETSU-HEN (1994)
---------------------------------------------
Album: "Yu Yu Hakusho Tokubetsu-hen Game Music Ensemble"
CD tracks 1-10 are remixes (Grand Mix). CD tracks 11-22 are the original
in-game songs, and those are the ones that match the .pcm files
(confirmed by audio comparison).

  .pcm                          CD track (MP3/FLAC)             Type
  ----------------------------  ------------------------------  -------------
  YuYuHakusho1994_MSU1-1.pcm    11. Opening                     plays once
  YuYuHakusho1994_MSU1-2.pcm    12. Selection                   loop
  YuYuHakusho1994_MSU1-3.pcm    13. Forest (Battle)             loop
  YuYuHakusho1994_MSU1-4.pcm    14. Dark Dome (Second Arena)    loop
  YuYuHakusho1994_MSU1-5.pcm    15. Guillotine Hill             loop
  YuYuHakusho1994_MSU1-6.pcm    16. Interstice of Dimensions    loop
  YuYuHakusho1994_MSU1-7.pcm    17. Subspace                    loop
  YuYuHakusho1994_MSU1-8.pcm    18. Technique Introduction      loop
  YuYuHakusho1994_MSU1-9.pcm    19. Match End                   plays once
  YuYuHakusho1994_MSU1-10.pcm   20. Omen                        loop
  YuYuHakusho1994_MSU1-11.pcm   21. Tournament Championship     loop
  YuYuHakusho1994_MSU1-12.pcm   22. Elimination Championship    loop

In the game's sound test, track 00 is -1.pcm, 01 is -2.pcm, and so on up to
11 (-12.pcm). -11 = Tournament victory, -12 = ending. Before v13.1 it stopped at 09.

Not used by the game: 1-10 (remixes) and 23-31 (voices).

To use the remix (Grand Mix) instead, take the CD track with the same name:
1 -> -1.pcm, 2 -> -2.pcm, ... 10 -> -10.pcm.


4. EVERY CD TRACK, AND WHICH VERSION USES IT
--------------------------------------------
  CD track                              Original    Remix       Voices
  ------------------------------------  ----------  ----------  ----------
  01. Opening [Remix]                   not used    -1.pcm      not used
  02. Selection [Remix]                 not used    -2.pcm      not used
  03. Forest (Battle) [Remix]           not used    -3.pcm      not used
  04. Dark Dome (Second Arena) [Remix]  not used    -4.pcm      not used
  05. Guillotine Hill [Remix]           not used    -5.pcm      not used
  06. Interstice of Dimensions [Remix]  not used    -6.pcm      not used
  07. Subspace [Remix]                  not used    -7.pcm      not used
  08. Technique Introduction [Remix]    not used    -8.pcm      not used
  09. Match End [Remix]                 not used    -9.pcm      not used
  10. Omen [Remix]                      not used    -10.pcm     not used
  11. Opening                           -1.pcm      not used    not used
  12. Selection                         -2.pcm      not used    not used
  13. Forest (Battle)                   -3.pcm      not used    not used
  14. Dark Dome (Second Arena)          -4.pcm      not used    not used
  15. Guillotine Hill                   -5.pcm      not used    not used
  16. Interstice of Dimensions          -6.pcm      not used    not used
  17. Subspace                          -7.pcm      not used    not used
  18. Technique Introduction            -8.pcm      not used    not used
  19. Match End                         -9.pcm      not used    not used
  20. Omen                              -10.pcm     not used    not used
  21. Tournament Championship           -11.pcm     -11.pcm     not used
  22. Elimination Championship          -12.pcm     -12.pcm     not used
  23. Yusuke Voice                      not used    not used    10 voices
  24. Kuwabara Voice                    not used    not used    13 voices
  25. Kurama Voice                      not used    not used    8 voices
  26. Hiei Voice                        not used    not used    11 voices
  27. Yoko Kurama Voice                 not used    not used    7 voices
  28. Young Genkai Voice                not used    not used    10 voices
  29. Younger Toguro Voice              not used    not used    7 voices
  30. Itsuki Voice                      not used    not used    9 voices
  31. Sensui Voice                      not used    not used    12 voices

In the Voices version, all music is played by the SNES chip.
