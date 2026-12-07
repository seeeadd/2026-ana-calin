import sys, numpy as np
from PIL import Image
im=Image.open(sys.argv[1]).convert('RGBA'); a=np.array(im).astype(float)
dx=int(sys.argv[3]) if len(sys.argv)>3 else 0; dy=int(sys.argv[4]) if len(sys.argv)>4 else 0
def top(x): return 270.5+(x-dx-390)*0.0442+dy
x0,x1=378+dx,806+dx
cols={}
for x in range(x0,x1):
    t=int(np.ceil(top(x)+2)); b=int(np.floor(top(x)+24-2))
    seg=a[t:b+1,x,:3]; L=seg.mean(1)
    cols[x]=(t,b,seg[L>np.percentile(L,60)].mean(0))
xs=np.array(list(cols)); C=np.array([cols[x][2] for x in xs])
k=41; Cs=np.array([np.median(C[max(0,i-k//2):i+k//2+1],0) for i in range(len(xs))])
rng=np.random.default_rng(3)
for i,x in enumerate(xs):
    t,b,_=cols[x]
    for y in range(t,b+1):
        a[y,x,:3]=Cs[i]+rng.normal(0,1.6,3)
Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(sys.argv[2],quality=92,method=6)
