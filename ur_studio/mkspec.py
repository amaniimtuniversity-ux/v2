#!/usr/bin/env python3
"""EP82 spec + music bed — Hum Asteroid Rok Sakte Hain."""
import json, os, subprocess
EP = 82
W = '/home/user/.cache/ep82'
IMG = f'{W}/plate'
FADE, GAP, LEAD, OUTRO = 0.45, 5.5, 11.0, 34.0
INTER = 68.0
FS = '/home/user/ur_studio/bin/ffprobe'


def dur(p):
    return float(subprocess.check_output([FS, p]).decode().strip().split(': ')[-1])


def shot(img, cap, stat=None):
    return {'type': 'hero', 'img': f'{IMG}/{img}.jpg', 'caption': cap, 'credit': '', 'note': '',
            'stat': stat, 'dim': None}


P1, P2, P3, P4 = 'meteorcrater', 'dartlaunch', 'dartctl', 'dartctl2'
P5, P6, P7, P8 = 'qg', 'chelyabinsk', 'neosbus', 'neosbus2'
P9, P10, P11, P12 = 'neosdetect', 'neossunshade', 'bennucan', 'vesta'

chapters = [
 ('S00', [
   shot(P5, 'Ek chhota asteroid: bas ek lakeer mein.', ['2020 QG', '~3 m']),
   shot(P2, 'Ek mission jo jaan-boojh kar takraya.', ['DART', '26 Sep 2022']),
   shot(P12, 'Aur ek kahani jo abhi baaki hai.', ['planetary defence', '2026']),
 ]),
 ('S01', [
   shot(P6, 'Russia, do hazaar terah: aasman mein aag.', ['Chelyabinsk', '20 m']),
   shot(P1, 'Zameen par nishaan: pachaas hazaar saal purana.', ['Meteor Crater', 'Arizona']),
   shot(P12, 'Har crater ek kahani hai.', ['Vesta', 'Dawn image']),
 ]),
 ('X1', [
   shot(P9, 'Ek detector.'),
   shot(P10, 'Ek sunshade.'),
   shot(P4, 'Ek control room.'),
 ]),
 ('S02', [
   shot(P2, 'Chhabbis September: DART chala.', ['26 Sep 2022', 'impact']),
   shot(P3, 'Takkar se pehle: control room.', ['DART team', 'APL']),
   shot(P4, 'Bahtees minute: orbit badal gayi.', ['-32 min', 'orbit change']),
 ]),
 ('S03', [
   shot(P1, 'Impact ke baad woh jagah khaali nahi hai.', ['Hera', 'Nov 2026']),
   shot(P5, 'Ek chhota asteroid, ab detail mein.', ['Dimorphos', '151 m']),
   shot(P6, 'Aur ek asli sawaal: mass kitna hai?', ['Juventas', 'radar']),
 ]),
 ('X2', [
   shot(P11, 'Ek sample, seal band.'),
   shot(P7, 'Ek bus, cleanroom mein.'),
   shot(P12, 'Ek pathar ka chehra.'),
 ]),
 ('S04', [
   shot(P5, 'Sattais December: ek naya asteroid mila.', ['27 Dec 2024', '2024 YR4']),
   shot(P1, 'Teen point ek percent: dharti ka khatra.', ['3.1%', 'Torino 3']),
   shot(P12, 'Phir chaar percent: chaand ka khatra.', ['4.3%', 'Moon']),
 ]),
 ('S05', [
   shot(P9, 'Nange aankh se chaar arab guna dhundla.', ['V 30.5', 'faintest NEO']),
   shot(P10, 'Isliye Webb ko kaam par lagaya.', ['JWST NIRCam', 'Feb 2026']),
   shot(P11, 'Nateeja: chaand se teis hazaar km door.', ['22,900 km', 'miss distance']),
 ]),
 ('S06', [
   shot(P7, 'Pachees hazaar asteroids, sirf chalees percent mile.', ['~40%', 'found']),
   shot(P8, 'NEO Surveyor: September sattais.', ['Sep 2027', 'launch']),
   shot(P9, 'Infrared: dhoop mein bhi dikhta hai.', ['L1 point', '1.5 M km']),
 ]),
 ('X3', [
   shot(P8, 'Ek cleanroom.'),
   shot(P4, 'Ek screen.'),
   shot(P10, 'Ek lens.'),
 ]),
 ('S07', [
   shot(P12, 'Terah April, untees: ek mulaqat.', ['13 Apr 2029', 'Apophis']),
   shot(P5, 'Sirf battis hazaar km upar se.', ['32,000 km', 'GEO se neeche']),
   shot(P8, 'Ramses: takkar se pehle wahan.', ['Apr 2028', 'launch']),
 ]),
 ('S08', [
   shot(P9, 'Pehle dhoondho.', ['find', 'step 1']),
   shot(P10, 'Phir naapo.', ['measure', 'step 2']),
   shot(P7, 'Phir faisla.', ['decide', 'step 3']),
 ]),
 ('S09', [
   shot(P2, 'Ek takkar, chaar saal pehle.', ['2022', 'DART']),
   shot(P5, 'Ek mulaqat.', ['2029', 'Apophis']),
   shot(P1, 'Aur ek sawaal aapke liye.', ['aapka', 'jawab?']),
 ]),
 ('X4', [
   shot(P3, 'Ek team.'),
   shot(P8, 'Ek saaf kamra.'),
   shot(P10, 'Aur ek aankh.'),
 ]),
]
ch = [{'id': cid, 'audio': f'{W}/audio/{cid}.mp3', 'shots': s} for cid, s in chapters]
spec = {
 'ep': EP,
 'title': 'Hum Asteroid Rok Sakte Hain',
 'tagline': 'Ek takkar, ek crash site, aur do hazaar untees ki mulaqat',
 'cta': 'Agar ek hi mauka ho — aap kya karte? Comments mein likhiye.',
 'outro_sub': 'Sources and image credits: description.',
 'chapter_cards': False, 'motion': True,
 'workdir': W, 'music': f'{W}/music/bed.mp3', 'music_vol': 1.0, 'duck': True,
 'lead': LEAD, 'outro': OUTRO, 'gap': GAP,
 'out': '/tmp/ep82_asteroid.mp4',
 'short_prefix': '/home/user/ep82_short',
 'short_chapters': ['S02', 'S04', 'S07'],
 'chapters': ch,
}
json.dump(spec, open('/home/user/ur_studio/ep82_spec.json', 'w'), indent=1)

ss = {k: v for k, v in spec.items() if k != 'chapters'}
ss['chapters'] = [c for c in ch if c['id'] in ('S02', 'S04', 'S07')]
ss['lead'], ss['outro'], ss['gap'] = 2.0, 2.0, 1.2
ss['out'] = '/tmp/ep82_short_master.mp4'
json.dump(ss, open('/home/user/ur_studio/ep82_short_spec.json', 'w'), indent=1)

os.makedirs(f'{W}/audio', exist_ok=True)
for cid in ('X1', 'X2', 'X3', 'X4'):
    p = f'{W}/audio/{cid}.mp3'
    if not os.path.exists(p):
        subprocess.run(['/home/user/ur_studio/bin/ffmpeg', '-v', 'error', '-y', '-f', 'lavfi',
                        '-i', 'anullsrc=r=48000:cl=stereo', '-t', str(int(INTER)),
                        '-c:a', 'libmp3lame', '-b:a', '128k', p], check=True)

t = LEAD
windows = []
for c in ch:
    n = len(c['shots'])
    if c['id'].startswith('X'):
        seg = INTER + GAP + (n - 1) * FADE
        windows.append((t, t + seg))
    else:
        seg = dur(c['audio']) + GAP + (n - 1) * FADE
    t += seg
total = t + OUTRO
print('chapters', len(ch), 'shots', sum(len(c['shots']) for c in ch))
print('interludes', [(round(a, 1), round(b, 1)) for a, b in windows])
print('total %.2f s (%.2f min)' % (total, total / 60))

BASE, LIFT_, Rr = 0.13, 0.215, 1.6
expr = f'{BASE}'
for a, b in windows:
    expr += f'+{LIFT_ - BASE}*(min(max((t-{a:.2f})/{Rr},0),1)-min(max((t-{b:.2f})/{Rr},0),1))'
mf = f'{W}/music'
os.makedirs(mf, exist_ok=True)
A, B, C = f'{mf}/Crypto.mp3', f'{mf}/Fretless.mp3', f'{mf}/Snowdrop.mp3'
if not os.path.exists(A):
    for n in ('Crypto', 'Fretless', 'Snowdrop'):
        subprocess.run(['curl', '-sL', '-o', f'{mf}/{n}.mp3',
                        f'https://incompetech.com/music/royalty-free/mp3-royaltyfree/{n}.mp3'], check=True)
need = total + 6
chain = dur(A) + dur(B) + dur(C) - 10
order = [A, B, C]
while chain < need:
    chain += dur(A) + dur(B) - 10
    order = order + [A, B]
n = len(order)
ins = [x for p in order for x in ('-i', p)]
fg = ''
prev = '0:a'
for i in range(1, n):
    fg += f'[{prev}][{i}:a]acrossfade=d=5:c1=tri:c2=tri[x{i}];'
    prev = f'x{i}'
fg += f"[{prev}]volume=eval=frame:volume='{expr}',afade=t=in:st=0:d=2.5[a2]"
cmd = ['/home/user/ur_studio/bin/ffmpeg', '-v', 'error', '-y'] + ins + ['-filter_complex', fg, '-map', '[a2]',
       '-t', f'{need:.2f}', '-ar', '48000', '-ac', '2', '-c:a', 'libmp3lame', '-b:a', '192k', f'{mf}/bed.mp3']
subprocess.run(cmd, check=True)
print('bed %.2f s (%d segments)' % (dur(f'{mf}/bed.mp3'), n))
