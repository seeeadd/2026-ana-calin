import sys
from PIL import Image
src='/home/user/2026-ana-calin/share-kit/gifs/countdown-today.gif'
for n in (1,2,3):
    ov=Image.open('ov%d.png'%n).convert('RGBA')
    g=Image.open(src); fr=[]; du=[]
    for i in range(g.n_frames):
        g.seek(i); f=g.convert('RGBA'); f.alpha_composite(ov); fr.append(f.convert('RGB')); du.append(g.info.get('duration',70))
    pal=fr[0].quantize(colors=255,method=Image.MEDIANCUT)
    q=[f.quantize(palette=pal,dither=Image.Dither.NONE) for f in fr]
    out='/home/user/2026-ana-calin/share-kit/gifs/day-%d-seat.gif'%n
    q[0].save(out,save_all=True,append_images=q[1:],duration=du,loop=0,optimize=True)
    fr[-1].save('/home/user/2026-ana-calin/share-kit/gifs/day-%d-seat-still.png'%n,optimize=True)
    print(out)
