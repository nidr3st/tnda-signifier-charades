import sys; sys.path.insert(0,'/tmp/td3/src')
from layout import *
import numpy as np
for kx,ax,f in ((400,1200,1.0),(460,1140,1.0),(500,1100,1.0),(460,1140,1.12)):
    avs=[('K','khh',kc,kj,(kx,BY),UN),('A','ams',ac,aj,(ax,BY),UN)]
    tmp=make_base()
    _,_,km=avatar(tmp,'khh',kc,kj,(kx,BY),UN); _,_,am=avatar(tmp,'ams',ac,aj,(ax,BY),UN)
    sk=ground_shadow(km,BY,LKX*f,LY); sa=ground_shadow(am,BY,-LAX*f,LY)
    inter=ImageChops.darker(sk,sa).point(lambda v:255 if v>110 else 0)
    a=np.asarray(inter)>0; print(kx,ax,f,a.sum(), inter.getbbox())
