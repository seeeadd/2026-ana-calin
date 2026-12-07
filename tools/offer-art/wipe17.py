import numpy as np
from PIL import Image
a=np.asarray(Image.open('mk/f17dt.jpg').convert('RGB')).astype(float)
rng=np.random.default_rng(3)
def wipe(x0,y0,x1,y1,axis):
    if axis=='v':  # interpolate down each column
        top=np.median(a[y0-3:y0-1,x0:x1],0); bot=np.median(a[y1+1:y1+3,x0:x1],0)
        t=np.linspace(0,1,y1-y0)[:,None,None]; fill=top[None]*(1-t)+bot[None]*t
    else:          # interpolate across each row
        l=np.median(a[y0:y1,x0-3:x0-1],1); r=np.median(a[y0:y1,x1+1:x1+3],1)
        t=np.linspace(0,1,x1-x0)[None,:,None]; fill=l[:,None]*(1-t)+r[:,None]*t
    a[y0:y1,x0:x1]=fill+rng.normal(0,2.2,fill.shape[:2])[...,None]
pts=[];cols=[]
for x in range(1372,1667):
    t=int(round(612+(x-1390)*5/250))+3; b=int(round(634.5+(x-1390)*5.5/250))-2
    for y in range(t,b):
        if a[y,x].mean()>150: pts.append(x); cols.append(a[y,x])
pts=np.array(pts,float); cols=np.array(cols)
A=np.stack([np.ones_like(pts),pts-1500],1); coef=np.linalg.lstsq(A,cols,rcond=None)[0]
from PIL import ImageFilter
nz=np.asarray(Image.fromarray((rng.normal(128,40,a.shape[:2])).clip(0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6))).astype(float)-128
for x in range(1372,1667):
    t=int(round(612+(x-1390)*5/250))+3; b=int(round(634.5+(x-1390)*5.5/250))-2
    c=coef[0]+coef[1]*(x-1500)
    a[t:b,x]=c[None]+nz[t:b,x,None]*0.12
wipe(1449,764,1509,776,'v')
wipe(1732,690,1741,860,'h')
wipe(1428,989,1482,1005,'v')
wipe(1726,1004,1744,1013,'v')
Image.fromarray(a.clip(0,255).astype(np.uint8)).save('mk/f17e.jpg',quality=95)
