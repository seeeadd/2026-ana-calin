# add-friend icon in Ana's painted style (Sean, Dec 1: the glossy one "doesn't feel like Ana anymore"):
# a watercolour disc, a gouache person in her blue with loose ink, a sunflower badge with a cream plus.
import math, os
from gen import g, INK
HERE = os.path.dirname(os.path.abspath(__file__))
def friend():
    W = H = 400; L = []
    L.append(g('shadow', '<ellipse cx="200" cy="372" rx="120" ry="12"/>', density=.6, _attrs='fill="#8E98AA"'))
    L.append(g('wash', '<circle cx="190" cy="190" r="168"/>', density=.55, rim=3, _attrs='fill="#BFD7EC"'))
    head = '<circle cx="176" cy="142" r="54"/>'
    body = '<path d="M84 300 C90 236 128 206 176 206 C224 206 262 236 268 300 C240 318 210 326 176 326 C142 326 112 318 84 300 Z"/>'
    L.append(g('gouache', head + body, angle=70, _attrs='fill="#1B63A9"'))
    L.append(g('wash', '<path d="M140 120 C150 100 176 94 196 104 C176 104 160 112 150 128 Z"/><path d="M112 262 C126 232 150 220 176 218 C150 230 132 246 122 272 Z"/>', density=.55, rim=1.5, _attrs='fill="#6FA6DD"'))
    L.append(g('ink', head + body, j=.7, _attrs=INK + ' stroke-width="2.2"'))
    # sunflower badge with a plus
    cx, cy, r = 284, 282, 62; n = 14; petals = ''
    for k in range(n):
        a = 2 * math.pi * k / n; px, py = cx + math.cos(a) * r * .74, cy + math.sin(a) * r * .74
        petals += f'<ellipse cx="{px:.1f}" cy="{py:.1f}" rx="{r*.40:.1f}" ry="{r*.17:.1f}" transform="rotate({math.degrees(a):.1f} {px:.1f} {py:.1f})"/>'
    L.append(g('gouache', petals, angle=30, _attrs='fill="#FFD21F"'))
    L.append(g('wash', f'<circle cx="{cx}" cy="{cy}" r="{r*.6:.1f}"/>', density=.35, rim=2, _attrs='fill="#E9A400"'))
    L.append(g('gouache', f'<circle cx="{cx}" cy="{cy}" r="{r*.47:.1f}"/>', angle=45, _attrs='fill="#7A4A2A"'))
    L.append(g('ink', petals + f'<circle cx="{cx}" cy="{cy}" r="{r*.47:.1f}"/>', j=.6, _attrs=INK + ' stroke-width="1.8"'))
    L.append(g('white', f'<path d="M{cx} {cy-17} V{cy+17} M{cx-17} {cy} H{cx+17}"/>', _attrs='stroke="#FFF8EE" stroke-width="8" fill="none" stroke-linecap="round"'))
    return f'<svg data-art="add-friend" width="{W}" height="{H}" viewBox="0 0 {W} {H}">\n' + ''.join(L) + '</svg>\n'
open(os.path.join(HERE, 'studio-friend.html'), 'w').write('<!doctype html><html><head><meta charset="utf-8"><style>body{margin:0;padding:20px;background:#eee}svg[data-art]{display:block}</style></head><body>' + friend() + '</body></html>')
print('ok')
