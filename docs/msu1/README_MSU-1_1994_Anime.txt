YU YU HAKUSHO TOKUBETSU-HEN (1994) (SFC) - MSU-1 ANIME
Songs from the anime in place of the game music
=====================================================================

1. WHAT IT IS
-------------
The same v14.0 MSU-1 patch (same .sfc and same .msu, with the improved voices).
Only the music changes: the .pcm files come from the anime soundtrack.
The audio is NOT included. You make the .pcm files from your own CDs.


2. THE SONGS
------------
  OST1 = Yu Yu Hakusho Original Soundtrack
  OST2 = Yu Yu Hakusho Original Soundtrack Vol. 2 ~Makai no Tobira-hen~
  SB   = Yu Yu Hakusho Smile Bomb (vocal songs)
  game = Tokubetsu-hen Game Music Ensemble (the game's own music)

  .pcm  Where it plays          Song                        CD    Track  From    Type
  --------------------------------------------------------------------------------------
  -1    Opening                 The Smile Bomb              OST1  01     0:00    plays once
  -2    Menus and select        I Can't Forgive You!        OST2  04     0:00    loop
  -3    Forest                  Time Limit                  OST1  09     1:58    loop
  -4    Dark Dome               A Time to Fight             OST1  03     2:05    loop
  -5    Hill                    Yusuke Power Up!            OST2  03     0:30    loop
  -6    Dimension               Sensui's Territory          OST2  05     0:00    loop
  -7    Subspace (Itsuki)       Door of the Demon World     OST2  02     0:00    loop
  -8    Move demo               The Sun Will Shine Again    SB    05     0:13.5  plays once
  -9    Match end               Match End                   game  19     0:00    plays once
  -10   Tournament bracket      Monster Suite               OST1  10     2:00    loop
  -11   Tournament victory      The Smile Bomb (instr.)     OST2  01     0:00    loop
  -12   Ending                  Give Me an Unbalanced Kiss  OST2  12     0:00    plays once

"From" is the point of the track where the song starts in the game.


3. HOW TO MAKE THE .PCM FILES
-----------------------------
You need Python 3 with numpy, ffmpeg, and the tracks as FLAC, WAV or MP3 with the
track number first in the name (e.g. "09. Time Limit.flac").

    python3 tools/msu1/anime94.py OST1_folder OST2_folder SB_folder original_folder output

original_folder is the original set (README_MSU-1_1994.txt): it gives the reference
volume and track 9. The start points were set on these CD editions; check the times
if yours is different.


4. FILES
--------
All in the SAME folder with the SAME base name:

    YuYuHakusho1994_MSU1.sfc       ROM with the MSU-1 patch
    YuYuHakusho1994_MSU1.msu       voices
    YuYuHakusho1994_MSU1-1.pcm     track 1, and so on up to -12

If a .pcm is missing, the SNES music plays. With only the .sfc and the .msu, and no
.pcm at all, you get the improved voices with the cartridge music.
To mix the sets (original, remix, anime), swap .pcm files with the same number.
