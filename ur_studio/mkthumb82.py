#!/usr/bin/env python3
"""EP82 thumbnail — 1280x720, Meteor Crater plate + DART inset strip."""
import sys
sys.path.insert(0, '/home/user/ur_studio')
from PIL import Image, ImageDraw, ImageFilter, ImageFont

FB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
CYAN, PEACH, WHITE, MUTED = (137, 231, 242), (247, 197, 132), (255, 255, 255), (158, 176, 200)
W, H = 1280, 720

bg = Image.open('/home/user/.cache/ep82/plate/meteorcrater.jpg').convert('RGB')
# zoom onto the crater (centre ~ (0.56, 0.41) of the plate) so the story reads
gx, gy = int(bg.width * 0.575), int(bg.height * 0.44)
cw = int(bg.width * 0.50)
chh = int(cw * H / W)
left = max(0, min(bg.width - cw, gx - int(cw * 0.74)))
top_ = max(0, min(bg.height - chh, gy - int(chh * 0.46)))
bg = bg.crop((left, top_, left + cw, top_ + chh))
# mark the crater so the frame reads at small size
_c = ImageDraw.Draw(bg, 'RGBA')
_c.ellipse([int(bg.width * 0.728) - 46, int(bg.height * 0.445) - 46,
            int(bg.width * 0.728) + 46, int(bg.height * 0.445) + 46],
           outline=(137, 231, 242, 210), width=4)
sc = max(W / bg.width, H / bg.height)
bg = bg.resize((int(bg.width * sc + 1), int(bg.height * sc + 1)), Image.LANCZOS)
l, t = (bg.width - W) // 2, (bg.height - H) // 2
bg = bg.crop((l, t, l + W, t + H)).filter(ImageFilter.UnsharpMask(2.0, 80, 3))

# darken left/bottom for type
sh = Image.new('RGBA', (W, H), (0, 0, 0, 0))
d = ImageDraw.Draw(sh)
for x in range(0, int(W * 0.68)):
    a = int(236 * max(0.0, 1 - x / (W * 0.68)) ** 1.10)
    d.line([(x, 0), (x, H)], fill=(4, 9, 20, a))
for y in range(int(H * 0.52), H):
    a = int(190 * max(0.0, (y - H * 0.52) / (H * 0.48)) ** 1.2)
    d.line([(0, y), (W, y)], fill=(4, 9, 20, a))
bg = Image.alpha_composite(bg.convert('RGBA'), sh)

# DART launch inset, right side
ins = Image.open('/home/user/.cache/ep82/plate/dartlaunch.jpg').convert('RGB')
iw, ih = 430, 280
ins = ins.resize((iw, int(ins.height * iw / ins.width)), Image.LANCZOS)
top = (ins.height - ih) // 2
ins = ins.crop((0, top, iw, top + ih))
x0, y0 = W - iw - 44, H - ih - 46
bg.alpha_composite(ins.convert('RGBA'), (x0, y0))
d2 = ImageDraw.Draw(bg)
d2.rectangle([x0, y0, x0 + iw, y0 + ih], outline=(*CYAN, 255), width=4)
f_ins = ImageFont.truetype(FB, 20)
d2.rectangle([x0, y0 + ih - 34, x0 + iw, y0 + ih], fill=(4, 9, 20, 235))
d2.text((x0 + 12, y0 + ih - 31), 'DART · 26 SEP 2022', font=f_ins, fill=PEACH)

# kicker
f_kick = ImageFont.truetype(FB, 30)
d2.rectangle([64, 58, 64 + 372, 58 + 50], fill=(4, 9, 20, 235))
d2.text((84, 68), 'PLANETARY DEFENCE · EP 82', font=f_kick, fill=CYAN)

# headline
head = ['ASTEROID', 'ROK SAKTE', 'HAIN?']
y = 132
for i, line in enumerate(head):
    fs = 118 if i != 2 else 118
    f = ImageFont.truetype(FB, fs)
    col = WHITE if i < 2 else (255, 214, 120)
    d2.text((62, y), line, font=f, fill=col, stroke_width=3, stroke_fill=(3, 7, 16))
    y += int(fs * 0.96)
d2.line([(66, y + 6), (66 + 250, y + 6)], fill=CYAN, width=7)

# bottom stat strip
f_sub = ImageFont.truetype(FB, 33)
d2.text((66, H - 86), '2029: APOPHIS, 32,000 KM', font=f_sub, fill=PEACH,
        stroke_width=2, stroke_fill=(3, 7, 16))
f_br = ImageFont.truetype(FB, 24)
d2.text((66, H - 44), 'UNSEEN REALITY', font=f_br, fill=MUTED)

bg.convert('RGB').save('/home/user/ep82_thumbnail.jpg', quality=90, subsampling=1)
print('ok', bg.size)
