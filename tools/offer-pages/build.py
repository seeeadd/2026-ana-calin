#!/usr/bin/env python3
"""Builds the offer pages from their sources: puts Ana's sunflower symbol (#sf) and the footer village from the
registration page (index.html) into program.src.html and join.src.html. Run from anywhere: python3 tools/offer-pages/build.py"""
import os, re
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
reg = open(os.path.join(R, 'index.html')).read()
sf = re.search(r'<symbol id="sf".*?</symbol>', reg, re.S).group(0)
i = reg.find('<svg class="ft-vil"'); vil = reg[i:reg.find('</svg>', i) + 6]
for name, out in (('program', 'program/index.html'), ('join', 'join/index.html')):
    src = os.path.join(R, 'tools/offer-pages', name + '.src.html')
    if not os.path.exists(src): continue
    html = open(src).read().replace('{{SF}}', sf).replace('{{VIL}}', vil)
    open(os.path.join(R, out), 'w').write(html); print('built', out)
