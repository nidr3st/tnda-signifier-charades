import sys; sys.path.insert(0,'/tmp/td3/src')
from world import *
ver=sys.argv[1]
kc = dict(head=1, hat=1, torso=1, arm=1, leg=1, hand=1, foot=1, prop=0)
ac = dict(head=1, hat=1, torso=1, arm=1, leg=1, hand=1, foot=1, prop=0)
BY=565; LY=0.85; KX=400; AX=1200; UN=270
kj=pose([-8,-4],[99,93]); aj=pose([-99,-93],[8,4])
tmp=make_base()
_,_,km=avatar(tmp,'khh',kc,kj,(KX,BY),UN); _,_,am=avatar(tmp,'ams',ac,aj,(AX,BY),UN)
def tip(mask,L,side):
    s=ground_shadow(mask,BY,L,LY); bb=s.point(lambda v:255 if v>60 else 0).getbbox(); return bb[2] if side=='K' else bb[0]
def solve(mask,side):
    lo,hi=0.5,4.0
    for _ in range(14):
        mid=(lo+hi)/2; t=tip(mask,mid if side=='K' else -mid,side)
        if side=='K': (lo,hi)=(mid,hi) if t<800 else (lo,mid)
        else: (lo,hi)=(mid,hi) if t>800 else (lo,mid)
    return (lo+hi)/2
lk=solve(km,'K'); la=solve(am,'A'); print('lk,la',lk,la)
objs=[('K',scooter,60,775,1.1),('K',soy_cup,540,700,0.9),('K',parasol,670,640,0.85),
      ('A',lamp,980,650,0.8),('A',bike,1350,775,1.0),('A',tulip_bucket,1500,705,0.95)]
avs=[('K','khh',kc,kj,(KX,BY),UN),('A','ams',ac,aj,(AX,BY),UN)]
cv,sK,sA,_=render(objs,avs,(lk,LY),(-la,LY),mode='joined',stitch_overlap=True)
cv.save(f'/tmp/td3/ver/A2_{ver}.png')
