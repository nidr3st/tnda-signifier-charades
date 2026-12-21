from world import *
kc = dict(head=1, hat=1, torso=1, arm=1, leg=1, hand=1, foot=1, prop=0)
ac = dict(head=1, hat=1, torso=1, arm=1, leg=1, hand=1, foot=1, prop=0)
BY=600; LY=0.85; KX=460; AX=1140; UN=270
kj=pose([-8,-4],[99,93]); aj=pose([-99,-93],[8,4])
LKX, LAX = 1.456, 1.428
OBJS=[('K',scooter,60,730,1.05),('K',soy_cup,540,712,0.9),('K',parasol,675,672,0.85),
      ('A',lamp,985,672,0.8),('A',bike,1350,735,1.0),('A',tulip_bucket,1510,690,0.95)]
AVS=[('K','khh',kc,kj,(KX,BY),UN),('A','ams',ac,aj,(AX,BY),UN)]
