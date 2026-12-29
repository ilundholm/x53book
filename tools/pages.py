"""python tools/pages.py <pdf> <first> <last> <out.jpg> [columns] : several pages in one picture, to look over a layout"""
import subprocess, sys, tempfile, glob
from PIL import Image
pdf, a, b, out = sys.argv[1:5]; cols = int(sys.argv[5]) if len(sys.argv) > 5 else 5
with tempfile.TemporaryDirectory() as d:
    subprocess.run(['pdftoppm', '-r', '60', '-f', a, '-l', b, '-png', pdf, d + '/p'], check=True)
    ims = [Image.open(f).convert('RGB') for f in sorted(glob.glob(d + '/p*.png'))]
w, h = ims[0].size; rows = -(-len(ims) // cols)
sheet = Image.new('RGB', (cols * (w + 6), rows * (h + 6)), '#777')
for i, im in enumerate(ims):
    sheet.paste(im, ((i % cols) * (w + 6), (i // cols) * (h + 6)))
sheet.save(out, quality=88); print(sheet.size)
