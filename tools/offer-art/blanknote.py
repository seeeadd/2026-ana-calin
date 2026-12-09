import sys, numpy as np
from PIL import Image, ImageFilter
im=Image.open(sys.argv[1]).convert('RGBA'); a=np.array(im).astype(float)
L=a[...,:3].mean(2); A=a[...,3]
m=(L<150)&(A>200)
mi=Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(7))
M=np.asarray(mi)>0
keep=(~M)&(A>200)
w=Image.fromarray((keep*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(9))
W=np.asarray(w).astype(float)/255+1e-6
out=a.copy()
for c in range(3):
    ch=Image.fromarray((a[...,c]*keep).astype(np.uint8)).filter(ImageFilter.GaussianBlur(9))
    f=np.asarray(ch).astype(float)/W
    out[...,c][M]=f[M]+np.random.default_rng(c).normal(0,2,M.sum())
Image.fromarray(np.clip(out,0,255).astype(np.uint8)).save(sys.argv[2],quality=90,method=6)
