YU YU HAKUSHO TOKUBETSU-HEN (1994) (SFC) - MSU-1 VOICES
Character voices come from the CD; the music is still the SNES original
=======================================================================

Pack for v11.0 to v11.2. Since v12.0 the MSU-1 patch plays music and voices at
the same time; see README_MSU-1_1994.txt.

1. WHAT IS DIFFERENT
--------------------
MSU-1 plays one audio stream at a time, so CD music and CD voices cannot be
used together. In this version MSU-1 plays only the voices.

The CD has the voices of 9 characters: Yusuke, Kuwabara, Kurama, Yoko Kurama,
Hiei, Young Genkai, Younger Toguro, Itsuki and Sensui. That is 87 lines and
shouts. The other characters are not on the CD and keep their original SNES
voices.


2. FILES
--------
All in the same folder, with the same base name:

    YuYuHakusho1994_MSU1_Vozes.sfc      <- ROM with the MSU-1 Voices patch
    YuYuHakusho1994_MSU1_Vozes.msu      <- empty file, it just has to exist
    YuYuHakusho1994_MSU1_Vozes-N.pcm    <- voice number N

Do NOT mix with the music packs: the patch is different and the .pcm numbers
mean different things. To play in English, apply the enUS IPS to the Japanese
ROM and give the ROM the same base name.

Emulators with MSU-1 support: Snes9x, bsnes/higan, Mesen (Mesen2/MesenCE)
and Super ZSNES 0.201 or newer.


3. VOICE TABLE
--------------
"Test" is the voice number in the game's sound test ("-" = shout that only
plays in fights).

  .pcm                                Character         CD track        Test
  ----------------------------------  ----------------  --------------  -----
  YuYuHakusho1994_MSU1_Vozes-1.pcm    Kurama            25 (line 7)     -
  YuYuHakusho1994_MSU1_Vozes-2.pcm    Kurama            25 (line 8)     -
  YuYuHakusho1994_MSU1_Vozes-3.pcm    Kurama            25 (line 6)     -
  YuYuHakusho1994_MSU1_Vozes-4.pcm    Kurama            25 (line 1)     14
  YuYuHakusho1994_MSU1_Vozes-5.pcm    Kurama            25 (line 2)     15
  YuYuHakusho1994_MSU1_Vozes-6.pcm    Kurama            25 (line 3)     16
  YuYuHakusho1994_MSU1_Vozes-7.pcm    Kurama            25 (line 4)     17
  YuYuHakusho1994_MSU1_Vozes-8.pcm    Kurama            25 (line 5)     18
  YuYuHakusho1994_MSU1_Vozes-29.pcm   Young Genkai      28 (line 9)     -
  YuYuHakusho1994_MSU1_Vozes-30.pcm   Young Genkai      28 (line 10)    -
  YuYuHakusho1994_MSU1_Vozes-31.pcm   Young Genkai      28 (line 8)     -
  YuYuHakusho1994_MSU1_Vozes-32.pcm   Young Genkai      28 (line 2)     36
  YuYuHakusho1994_MSU1_Vozes-33.pcm   Young Genkai      28 (line 3)     37
  YuYuHakusho1994_MSU1_Vozes-34.pcm   Young Genkai      28 (line 4)     38
  YuYuHakusho1994_MSU1_Vozes-35.pcm   Young Genkai      28 (line 6)     40
  YuYuHakusho1994_MSU1_Vozes-36.pcm   Young Genkai      28 (line 7)     41
  YuYuHakusho1994_MSU1_Vozes-37.pcm   Young Genkai      28 (line 1)     35
  YuYuHakusho1994_MSU1_Vozes-38.pcm   Young Genkai      28 (line 5)     39
  YuYuHakusho1994_MSU1_Vozes-49.pcm   Younger Toguro    29 (line 6)     -
  YuYuHakusho1994_MSU1_Vozes-50.pcm   Younger Toguro    29 (line 7)     -
  YuYuHakusho1994_MSU1_Vozes-51.pcm   Younger Toguro    29 (line 5)     -
  YuYuHakusho1994_MSU1_Vozes-52.pcm   Younger Toguro    29 (line 2)     69
  YuYuHakusho1994_MSU1_Vozes-53.pcm   Younger Toguro    29 (line 3)     70
  YuYuHakusho1994_MSU1_Vozes-54.pcm   Younger Toguro    29 (line 1)     68
  YuYuHakusho1994_MSU1_Vozes-55.pcm   Younger Toguro    29 (line 4)     71
  YuYuHakusho1994_MSU1_Vozes-69.pcm   Hiei              26 (line 10)    -
  YuYuHakusho1994_MSU1_Vozes-70.pcm   Hiei              26 (line 11)    -
  YuYuHakusho1994_MSU1_Vozes-71.pcm   Hiei              26 (line 9)     -
  YuYuHakusho1994_MSU1_Vozes-72.pcm   Hiei              26 (line 5)     26
  YuYuHakusho1994_MSU1_Vozes-73.pcm   Hiei              26 (line 6)     27
  YuYuHakusho1994_MSU1_Vozes-74.pcm   Hiei              26 (line 1)     22
  YuYuHakusho1994_MSU1_Vozes-75.pcm   Hiei              26 (line 4)     25
  YuYuHakusho1994_MSU1_Vozes-76.pcm   Hiei              26 (line 7)     28
  YuYuHakusho1994_MSU1_Vozes-77.pcm   Hiei              26 (line 3)     24
  YuYuHakusho1994_MSU1_Vozes-78.pcm   Hiei              26 (line 8)     29
  YuYuHakusho1994_MSU1_Vozes-79.pcm   Hiei              26 (line 2)     23
  YuYuHakusho1994_MSU1_Vozes-90.pcm   Sensui            31 (line 12)    -
  YuYuHakusho1994_MSU1_Vozes-91.pcm   Sensui            31 (line 11)    -
  YuYuHakusho1994_MSU1_Vozes-92.pcm   Sensui            31 (line 1)     85
  YuYuHakusho1994_MSU1_Vozes-93.pcm   Sensui            31 (line 4)     88
  YuYuHakusho1994_MSU1_Vozes-94.pcm   Sensui            31 (line 8)     92
  YuYuHakusho1994_MSU1_Vozes-95.pcm   Sensui            31 (line 2)     86
  YuYuHakusho1994_MSU1_Vozes-96.pcm   Sensui            31 (line 3)     87
  YuYuHakusho1994_MSU1_Vozes-97.pcm   Sensui            31 (line 5)     89
  YuYuHakusho1994_MSU1_Vozes-98.pcm   Sensui            31 (line 9)     93
  YuYuHakusho1994_MSU1_Vozes-99.pcm   Sensui            31 (line 6)     90
  YuYuHakusho1994_MSU1_Vozes-100.pcm  Sensui            31 (line 7)     91
  YuYuHakusho1994_MSU1_Vozes-101.pcm  Sensui            31 (line 10)    94
  YuYuHakusho1994_MSU1_Vozes-102.pcm  Yoko Kurama       27 (line 7)     -
  YuYuHakusho1994_MSU1_Vozes-103.pcm  Yoko Kurama       27 (line 6)     -
  YuYuHakusho1994_MSU1_Vozes-104.pcm  Yoko Kurama       27 (line 5)     -
  YuYuHakusho1994_MSU1_Vozes-105.pcm  Yoko Kurama       27 (line 4)     -
  YuYuHakusho1994_MSU1_Vozes-106.pcm  Yoko Kurama       27 (line 3)     21
  YuYuHakusho1994_MSU1_Vozes-107.pcm  Yoko Kurama       27 (line 2)     20
  YuYuHakusho1994_MSU1_Vozes-108.pcm  Yoko Kurama       27 (line 1)     19
  YuYuHakusho1994_MSU1_Vozes-109.pcm  Yusuke            23 (line 9)     -
  YuYuHakusho1994_MSU1_Vozes-110.pcm  Yusuke            23 (line 10)    -
  YuYuHakusho1994_MSU1_Vozes-111.pcm  Yusuke            23 (line 7)     -
  YuYuHakusho1994_MSU1_Vozes-112.pcm  Yusuke            23 (line 8)     -
  YuYuHakusho1994_MSU1_Vozes-113.pcm  Yusuke            23 (line 1)     00
  YuYuHakusho1994_MSU1_Vozes-114.pcm  Yusuke            23 (line 2)     01
  YuYuHakusho1994_MSU1_Vozes-115.pcm  Yusuke            23 (line 3)     02
  YuYuHakusho1994_MSU1_Vozes-116.pcm  Yusuke            23 (line 5)     04
  YuYuHakusho1994_MSU1_Vozes-117.pcm  Yusuke            23 (line 4)     03
  YuYuHakusho1994_MSU1_Vozes-118.pcm  Yusuke            23 (line 6)     05
  YuYuHakusho1994_MSU1_Vozes-123.pcm  Itsuki            30 (line 8)     -
  YuYuHakusho1994_MSU1_Vozes-124.pcm  Itsuki            30 (line 9)     -
  YuYuHakusho1994_MSU1_Vozes-125.pcm  Itsuki            30 (line 1)     78
  YuYuHakusho1994_MSU1_Vozes-126.pcm  Itsuki            30 (line 2)     79
  YuYuHakusho1994_MSU1_Vozes-127.pcm  Itsuki            30 (line 6)     83
  YuYuHakusho1994_MSU1_Vozes-128.pcm  Itsuki            30 (line 4)     81
  YuYuHakusho1994_MSU1_Vozes-129.pcm  Itsuki            30 (line 3)     80
  YuYuHakusho1994_MSU1_Vozes-130.pcm  Itsuki            30 (line 5)     82
  YuYuHakusho1994_MSU1_Vozes-131.pcm  Itsuki            30 (line 7)     84
  YuYuHakusho1994_MSU1_Vozes-132.pcm  Kuwabara          24 (line 12)    -
  YuYuHakusho1994_MSU1_Vozes-133.pcm  Kuwabara          24 (line 13)    -
  YuYuHakusho1994_MSU1_Vozes-134.pcm  Kuwabara          24 (line 10)    -
  YuYuHakusho1994_MSU1_Vozes-135.pcm  Kuwabara          24 (line 11)    -
  YuYuHakusho1994_MSU1_Vozes-136.pcm  Kuwabara          24 (line 4)     09
  YuYuHakusho1994_MSU1_Vozes-137.pcm  Kuwabara          24 (line 5)     10
  YuYuHakusho1994_MSU1_Vozes-138.pcm  Kuwabara          24 (line 6)     11
  YuYuHakusho1994_MSU1_Vozes-139.pcm  Kuwabara          24 (line 8)     13
  YuYuHakusho1994_MSU1_Vozes-140.pcm  Kuwabara          24 (line 7)     12
  YuYuHakusho1994_MSU1_Vozes-141.pcm  Kuwabara          24 (line 9)     -
  YuYuHakusho1994_MSU1_Vozes-142.pcm  Kuwabara          24 (line 2)     07
  YuYuHakusho1994_MSU1_Vozes-143.pcm  Kuwabara          24 (line 3)     08
  YuYuHakusho1994_MSU1_Vozes-144.pcm  Kuwabara          24 (line 1)     06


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
