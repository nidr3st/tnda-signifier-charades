import sys; sys.path.insert(0,'/tmp/td3/src')
from render2 import *
from layout import kc, ac, UN
ver=sys.argv[1]
LY=0.85; LK=(1.45,LY); LA=(-1.0,LY)   # 高雄午後長影、荷蘭早晨短影
BY=600
# 站著的物件：高雄 scooter/parasol；荷蘭 lamp/tulips；訪客影子：對方的物件
own=[('K',scooter,70,760,1.05),('K',parasol,330,680,0.85),('A',lamp,1020,670,0.8),('A',tulip_bucket,1480,720,0.95)]
guests=[('A',scooter,1180,760,1.0,'K'),('A',soy_cup,1330,690,0.85,'K'),   # 高雄的東西，在荷蘭的光下
        ('K',bike,200,790,1.0,'A'),('K',bench,560,720,0.9,'A')]            # 荷蘭的東西，在高雄的光下
kj=pose([-8,-4],[20,12]); aj=pose([-20,-12],[8,4])
avs=[('K','khh',kc,kj,(470,BY),UN),('A','ams',ac,aj,(1130,BY),UN)]
cv,*_=render2(own,guests,avs,LK,LA,seam='stitch')
cv.save(f'/tmp/td3/ver/B2_{ver}.png')
