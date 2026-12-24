# EP73 — BepiColombo: Two Spacecraft Around Mercury

Unseen Reality · Hinglish science series · 10:34

## Release body (paste into the GitHub release description)

```
EP73 — BepiColombo: Two Spacecraft Around Mercury
Unseen Reality (Hinglish)

9-10 December 2026, 8,847 km above Mercury: a blade cut the wire, a spring
pushed them apart — MPO and Mio are now orbiting Mercury separately. First
mission to orbit Mercury with two spacecraft.

The arrival did not go to plan. On 21 November 2026, 18:24 UTC the stack was
captured into a polar orbit 635 km up using the first interplanetary
"weak stability capture" — the Sun's gravity doing part of the braking. But a
software fault cut the burn to about 77% of the planned velocity change, put
the spacecraft in safe mode, and left a 75-hour orbit instead of 58. The team
re-planned with no extra burns and finished the sequence by 7 December.

Separation on 9 December, 22:47 UTC: Doppler bump at 22:59, Mio's first signal
at JAXA's Usuda station at 23:37, MPO's at ESA's New Norcia at 00:36 (10 Dec).
Mio is the first spin-stabilised spacecraft to orbit Mercury.

Still open: the MOSIF sunshield was to be ejected on 16 December. Initial
telemetry said it was gone; later indirect data suggests it may still be
attached. ESA says both spacecraft are healthy.

Planet facts used: 4,880 km across, 88-day year, iron core reaching ~85% of the
radius, +430 / -180 C surface, water ice in permanently shadowed polar craters
confirmed by MESSENGER. MPO's final science orbit: 10 March 2027; science
phase from 6 April 2027.

Assets in this release
- ep73_mercury.mp4   634.10 s, 1920x1080 30 fps, -17.0 LUFS   (master)
- ep73_short1.mp4     28.77 s, 1080x1920   launch and the eight-year cruise
- ep73_short2.mp4     30.37 s, 1080x1920   9 December separation
- ep73_short3.mp4     31.97 s, 1080x1920   the MOSIF sunshield question

Chapters
00:00 Opening
00:11 Nau December: do hisson mein
00:44 Mercury: sabse chhota grah
01:23 Ek grah, do spacecraft
02:23 Bees October 2018: launch
02:53 Ikkis November: Mercury ne pakda
03:44 Nau December: blade aur spring
04:15 Ek blade, ek spring
05:16 Mio aur MPO
05:55 Solah December: MOSIF
06:28 Poles par barf
07:05 Ek taraf 430, doosri taraf andhera
08:05 Das March: science orbit
08:35 Aath saal, do spacecraft
08:59 Ek launch, do Venus
10:34 End card

Sources: ESA BepiColombo arrival updates and timeline; NASA/JHUAPL MESSENGER.

Image credits: European Space Agency — BepiColombo stack, high-gain antenna,
Earth and Venus flyby images, Mercury magnetosphere visualisation
(CC BY-SA 3.0 IGO); SkywalkerPL — Mio orbiter (CC BY 3.0); NASA/JHUAPL/
Carnegie — Mercury mosaics, Hokusai crater, polar radar and MDIS images
(public domain / CC BY 2.0 as published).

Music: Kevin MacLeod — incompetech.com (CC BY 4.0): Snowdrop, Fretless, Crypto,
Decline.
```

## Manual upload route (works without token write permission)

1. Open https://github.com/amaniimtuniversity-ux/v/releases/new
2. Tag: `ep73` · Target: `main` · Release title: `EP73 — BepiColombo: Two Spacecraft Around Mercury`
3. Paste the body above.
4. Attach the four MP4s from the workspace: `ep73_mercury.mp4`, `ep73_short1.mp4`,
   `ep73_short2.mp4`, `ep73_short3.mp4` (and optionally `ep73_thumbnail.jpg`).
5. Publish.

## What the automated script would do instead

`ur_repo/publish_ep.sh 73 "<title>" "<body>"` — push, tag, release, upload the
four MP4s, verify each with a range GET (expect 206), and (optionally) delete the
local files. It stops safely at step 1 while the token has no Contents: write.
