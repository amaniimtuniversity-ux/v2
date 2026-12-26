# EP82 — Hum Asteroid Rok Sakte Hain

**Release:** `ep82` · published 2026-11-24
**Runtime:** 10:53 (653.54 s) · 1920×1080 · 30 fps · −17.3 LUFS · 40.3 MB
**Master:** `ep82_asteroid_rok_sakte_hain.mp4`

---

## What this episode says

2022 mein NASA ne ek asteroid ko jaan-boojh kar takkar mari — DART,
26 September 2022, 6.1 km/s, Dimorphos par. Dimorphos ki orbit 11 h 56 m se
11 h 23 m ho gayi, yaani takreeban 32 minute chhoti. Insaan ne pehli baar
kisi Solar System object ki chaal naapi hui badli.

Chaar saal baad Europe ka Hera us crash site par hai — orbit mein nahi, seedhi
lakeeron mein, 20–30 km door, 12 cm/s par, do CubeSats ke saath. Uska sabse
bada sawaal: Dimorphos ka mass kitna hai.

Phir woh case jo sach mein daraya: 2024 YR4. Sattais December 2024 ko Chile
ke ATLAS ne pakda, February 2025 tak dharti se takrane ka chance 3.1% pahunch
gaya (Torino 3), phir observations ne dharti ka khatra khatam kar diya — aur
ek naya sawaal khada kiya, chaand ka. James Webb ne February 2026 mein ise
chaar arab guna dhundla dekha, orbit ka hisaab 12 guna behtar kiya, aur
22 December 2032 ka chaand flyby 22,900 km par fix ho gaya. Takkar nahi.

Aur phir woh mulaqat jo hum pehle se jaante hain: 13 April 2029, Apophis,
~375 m, dharti ke surface se ~32,000 km upar — geostationary ring se bhi
neeche. Europe, Africa aur Asia se nange aankh se. ESA ka Ramses April 2028
mein jaayega, takkar se pehle wahan pahunchne ke liye.

**Thesis:** takkar kaam karti hai. Asli shart waqt hai — pehle dhoondho,
phir naapo, phir faisla karo.

---

## Assets in this release

| Asset | Size | Note |
|---|---|---|
| `ep82_asteroid_rok_sakte_hain.mp4` | 40,263,737 B | master, CRF 35, AAC 128k, faststart |
| `ep82_short1.mp4` | 1,378,667 B | DART beat (S02), 35.17 s, 1080×1920 |
| `ep82_short2.mp4` | 1,414,836 B | 2024 YR4 beat (S04), 33.57 s |
| `ep82_short3.mp4` | 1,611,668 B | Apophis 2029 beat (S07), 34.50 s |
| `ep82_thumbnail.jpg` | 220,494 B | 1280×720 |

Text kits in the repo (`ur_studio/`): spec JSON, narration, fact-check and
sources, credits and licences, duplicate check, YouTube upload kit, shorts kit,
this file.

---

## How it was built

- **Script:** 10 spoken beats (S00–S09) in Hinglish, voice-00, numbers spelled
  out. Three beats marked SHORT-SAFE became the shorts.
- **Structure:** 14 chapters × 3 shots = 42 shots, four wordless interludes
  (X1–X4) at ~74 s each between the narrated beats; 11 s branded open,
  34 s outro.
- **Images:** 12 NASA stills, all public domain, cropped to 16:9 at
  2800×1575. Hera has no NASA imagery in the library, so the Hera beat is
  carried by NASA asteroid photography and narration — no frame is captioned
  as if it were Hera's own camera. Rejected pulls: Goldstone radar strip of
  Apophis (noise-heavy, burned-in caption), Chicxulub radar strip
  (376×828 portrait), 2002 SD220 radar (600×270), OSIRIS-REx canister
  portrait (8736×11648, no 16:9 crop worth using).
- **Music:** "Crypto", "Fretless", "Snowdrop" — Kevin MacLeod, CC-BY 4.0,
  crossfaded into one bed, sidechain-ducked under the voice, lifted ~4.4 dB
  during the four interludes.
- **Build:** `build_ep.py ep82_spec.json master` (MASTER_CRF 20 intermediate),
  final encode CRF 35. Shorts: `SHORT_CRF 20` → final CRF 38.

---

## Fixes made during the build

1. **Interlude timing.** `mkspec.py` first counted the interludes as 68 s, but
   the builder adds the standard 5.5 s gap and 0.9 s of shot fades to every
   chapter, so each interlude is really 74.4 s. The music bed came out 20 s
   short of the picture. Corrected the interlude arithmetic, regenerated the
   bed to 659.5 s, and re-muxed with `REUSE_SEGMENTS=1` (no re-render).
2. **Survey mandate year.** The narration said "do hazaar pachees" (2025) for
   the 90%-in-10-years survey mandate. The mandate is the 2005 George E.
   Brown Jr. Near-Earth Object Survey Act. Corrected to "do hazaar paanch"
   (2005) — recorded in the fact-check's removal list.
3. **On-screen label.** S02's first shot was badged "launch" against a caption
   about the impact date; changed to "impact".
4. **Duplicate-gate collisions.** "Ek takkar." (EP77), "Aur ek sawaal."
   (EP79 substring) and an internal repeat of "Ek cleanroom." were rewritten
   before the build.
5. **Thumbnail framing.** First cut put Meteor Crater behind the headline;
   re-cropped so the crater sits right of the type and is ringed in cyan.

---

## Verification

- Master: 653.54 s, −17.3 LUFS integrated, true peak −0.8 dBTP, 40,263,737 B.
- 42 shots, 12 plates, no plate twice in a row, no plate twice in a chapter.
- Caption duplicate gate: 46 strings vs 1,913 archived strings — 0 collisions
  (one intentional boilerplate sign-off).
- Every spoken number traced to a source in
  `ep82_fact_check_and_sources.txt`.
- Assets re-downloaded from the release with HTTP Range requests: all five
  return **206**.

---

## Publish log

- Repo `amaniimtuniversity-ux/v2`, tag `ep82`.
- Release assets uploaded: 5 (all 201), verified 206 × 5.
