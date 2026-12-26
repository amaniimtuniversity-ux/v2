#!/usr/bin/env python3
"""EP82: normalise the raw image pulls into 2800x1575 photo plates."""
import os
from PIL import Image, ImageFilter

RAW = '/home/user/.cache/ep82/raw'
OUT = '/home/user/.cache/ep82/plate'
TW, TH = 2800, 1575
# (name, crop box in fractions (l,t,r,b) or None)
SPEC = {
    'meteorcrater': None,
    'dartlaunch':   None,
    'dartctl':      None,
    'dartctl2':     None,
    'qg':           (0.0, 0.10, 1.0, 1.0),     # trim the "2020 QG" caption band
    'chelyabinsk':  None,
    'neosbus':      None,
    'neosbus2':     None,
    'neosdetect':   None,
    'neossunshade': (0.0, 0.14, 1.0, 0.86),
    'bennucan':     (0.0, 0.16, 1.0, 0.84),
    'vesta':        None,
}
os.makedirs(OUT, exist_ok=True)
for name, box in SPEC.items():
    src = Image.open(f'{RAW}/{name}.jpg').convert('RGB')
    if box:
        src = src.crop((int(box[0] * src.width), int(box[1] * src.height),
                        int(box[2] * src.width), int(box[3] * src.height)))
    sc = max(TW / src.width, TH / src.height)
    sw, sh = max(TW, int(src.width * sc + 0.5)), max(TH, int(src.height * sc + 0.5))
    im = src.resize((sw, sh), Image.LANCZOS)
    l, t = (sw - TW) // 2, (sh - TH) // 2
    im = im.crop((l, t, l + TW, t + TH))
    im = im.filter(ImageFilter.UnsharpMask(radius=1.6, percent=55, threshold=3))
    im.save(f'{OUT}/{name}.jpg', quality=92, subsampling=1)
    print(f'{name}: {src.width}x{src.height} -> {TW}x{TH}')
