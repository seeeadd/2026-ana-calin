import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
k=Image.open(sys.argv[1]).convert('RGBA'); a=np.array(k).astype(float)
W,H=k.size; R,G,B,A=[a[...,i] for i in range(4)]; L=(R+G+B)/3
yy,xx=np.mgrid[0:H,0:W]
def box(x0,y0,x1,y1): return (xx>=x0)&(xx<=x1)&(yy>=y0)&(yy<=y1)
ghost=np.zeros((H,W),bool)
ghost|=box(250,944,287,985)&(L>175)&(R-B>6)                    # pale slab beside the day pad
m=Image.new('L',(W,H),0); ImageDraw.Draw(m).polygon([(985,944),(1127,953),(1157,951),(1157,995),(985,995)],fill=255)
ghost|=np.asarray(m)>0                                           # see-through copy of the certificate stand
ghost|=box(1250,940,1445,985)&(L>150)&(R-B>14)                   # beige slab behind the phone's foot
solid=(A>=230)&~ghost
near=np.asarray(Image.fromarray((solid*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(5)))>0
floor=(yy>=880)
A2=A.copy()
A2[ghost]=0
A2[floor&~solid&~near]=0                                         # floor shading goes; the page draws one soft shadow
a[...,3]=A2
Image.fromarray(a.astype(np.uint8)).save(sys.argv[2])
