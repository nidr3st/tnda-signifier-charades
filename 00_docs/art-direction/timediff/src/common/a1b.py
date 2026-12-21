import sys; sys.path.insert(0,'/tmp/td3/src')
from world import *
ver=sys.argv[1]
kc = dict(head=1, hat=1, torso=1, arm=1, leg=1, hand=1, foot=1, prop=0)
ac = dict(head=1, hat=1, torso=1, arm=1, leg=1, hand=1, foot=1, prop=0)
objs=[('K',scooter,80,800,1.15),('K',soy_cup,345,650,0.95),('K',parasol,640,700,0.9),
      ('A',lamp,905,672,0.9),('A',bike,1250,806,1.05),('A',tulip_bucket,1470,690,1.0)]
avs=[('K','khh',kc,pose([-8,-4],[20,12]),(500,760),300),('A','ams',ac,pose([-20,-12],[8,4]),(1090,740),300)]
def go(lk, la, name):
    cv,_,_,_=render(objs,avs,(lk,0.62),(-la,0.62),mode='tape')
    cv.save(f'/tmp/td3/ver/{name}.png'); return cv
if ver=='hero': 
    cv=go(2.0,1.5,'A1_hero_v3'); frame_out(cv,'/tmp/td3/ver/A1_hero_v3f.png')
else:
    for i,(lk,la) in enumerate(((0.35,0.30),(1.1,0.85),(2.0,1.5))): go(lk,la,f'A1_s{i+1}_v1')
