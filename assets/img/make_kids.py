"""Draws the book's characters as SVG (same art as the MATH 153 handouts). Hair and shirts differ, so they work in black and white."""
from pathlib import Path
OR, PAT, GR, MT, INK, BK, PAPER = '#F36E24', '#1F6670', '#A7A9AC', '#5B5F66', '#23262B', '#111111', '#FDF6F0'
A, B, C = '#FCE1D2', '#D9A285', '#7A3A17'
c = lambda x, y, r, f: f'<circle cx="{x}" cy="{-y}" r="{r}" fill="{f}"/>'
p = lambda d, f='none', s='none', w=0: f'<path d="{d}" fill="{f}" stroke="{s}" stroke-width="{w}" stroke-linecap="round"/>'
def body(bg, shirt): return c(0, 0, .55, bg) + f'<path d="M-.42 .56C-.42 .26 .42 .26 .42 .56V.7H-.42Z" fill="{shirt}"/>'
FACE = c(-.12, 0, .035, INK) + c(.12, 0, .035, INK) + p('M-.11 .13C-.05 .2 .05 .2 .11 .13', s=INK, w=.028)
K = {
 'milo': body('#E9EAEB', BK) + c(0, -.03, .31, A) + p('M-.33 -.05L-.36 -.33L-.2 -.27L-.14 -.45L0 -.31L.12 -.46L.19 -.28L.36 -.34L.33 -.05C.2 -.2 -.2 -.2 -.33 -.05Z', INK) + FACE,
 'ada': body(PAPER, OR) + c(-.3, .28, .17, INK) + c(.3, .28, .17, INK) + c(0, -.03, .31, C) + p('M-.31 -.02C-.3 -.38 .3 -.38 .31 -.02C.15 -.17 -.15 -.17 -.31 -.02Z', INK)
   + c(-.13, .02, .05, '#fff') + c(.13, .02, .05, '#fff') + c(-.13, .02, .032, INK) + c(.13, .02, .032, INK) + p('M-.12 .13C-.05 .21 .05 .21 .12 .13', s='#fff', w=.03),
 'theo': body('#FDEADF', PAT) + c(0, -.03, .31, B) + p('M-.33 -.1C-.33 -.48 .33 -.48 .33 -.1Z', OR) + f'<rect x="-.33" y="-.155" width=".83" height=".065" fill="{BK}"/>' + FACE,
 'rosa': c(0, 0, .55, '#DFECEE') + p('M-.4 .42C-.46 -.55 .46 -.55 .4 .42Z', INK) + f'<path d="M-.42 .56C-.42 .26 .42 .26 .42 .56V.7H-.42Z" fill="{MT}"/>' + c(0, -.05, .29, B)
   + p('M-.3 0C-.25 -.35 .25 -.35 .3 0C.2 -.2 0 -.22 -.08 -.2C-.2 -.18 -.3 0 -.3 0Z', INK) + FACE,
 'pat': body('#fff', BK) + c(0, 0, .31, A) + p('M-.31 -.06C-.35 -.42 .2 -.5 .33 -.2C.1 -.28 -.15 -.2 -.31 -.06Z', GR)
   + f'<g fill="none" stroke="{BK}" stroke-width=".028"><circle cx="-.14" cy="-.02" r=".095"/><circle cx=".14" cy="-.02" r=".095"/><path d="M-.045 -.02H.045"/></g>'
   + c(-.14, .02, .028, INK) + c(.14, .02, .028, INK) + p('M-.09 .16L.12 .13', s=INK, w=.025) + p('M0 .42L-.17 .33V.51ZM0 .42L.17 .33V.51Z', OR)}
for k, art in K.items():
    Path(__file__).with_name(f'kid-{k}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-.6 -.6 1.2 1.2" width="240" height="240"><defs><clipPath id="r"><circle r=".55"/></clipPath></defs>'
        f'<g clip-path="url(#r)">{art}</g><circle r=".55" fill="none" stroke="{BK}" stroke-width=".035"/></svg>', encoding='utf-8')
