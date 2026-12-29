"""Cut a page's long phone screenshots into short strips, side by side, so they're readable.

    python checks/tile.py work/ch05/shots sec-fold-it <folder for the results> [--open]     writes sec-fold-it-1.jpg, -2.jpg, ...
"""
import glob, sys
from pathlib import Path
from PIL import Image

args = [a for a in sys.argv[1:] if a != '--open']
shots, page, out = args[0], args[1], Path(args[2])
kind = 'open-phone' if '--open' in sys.argv else 'phone'
files = sorted(glob.glob(f'{shots}/{page}-{kind}-*.png'), key=lambda f: int(f.rsplit('-', 1)[1][:-4]))
H, PER = 1600, 4
strips = []
for f in files:
    im = Image.open(f).convert('RGB')
    strips += [im.crop((0, y, im.size[0], min(y + H, im.size[1]))) for y in range(0, im.size[1], H)]
out.mkdir(parents=True, exist_ok=True)
for k in range(0, len(strips), PER):
    part = strips[k:k + PER]
    w = part[0].size[0] + 10
    sheet = Image.new('RGB', (w * len(part), H), 'gray')
    for i, s in enumerate(part):
        sheet.paste(s, (i * w, 0))
    name = out / f'{page}-{k // PER + 1}.jpg'
    sheet.save(name, quality=85)
    print(name)
