import sys; sys.path.insert(0,'/tmp/td3/src')
from layout import *
ver=sys.argv[1]
kj3=pose([-8,-4],[93,86]); aj3=pose([-93,-86],[8,4])
KX3,AX3=690,910
objs=[('K',scooter,70,745,1.0),('K',stool,300,700,0.85),('K',soy_cup,470,665,0.8),('K',parasol,170,640,0.8),
      ('A',lamp,1130,655,0.8),('A',bench,1330,715,0.9),('A',bike,1450,775,0.95),('A',tulip_bucket,1220,740,0.9)]
avs=[('K','khh',kc,kj3,(KX3,BY),UN),('A','ams',ac,aj3,(AX3,BY),UN)]
def poster(cv):
    d=ImageDraw.Draw(cv,'RGBA')
    sheet(cv,[[(430,822),(1170,822),(1170,884),(430,884)]],'#fbf1da',elev=6,seed=301,shadow=0.9)
    f=ImageFont.truetype(FONT_TC,40); s='兩座城市的一天，縫在一起'
    tw=d.textlength(s,font=f); d.text((800-tw/2,830),s,font=f,fill=(70,48,40))
    return cv
cv,sK,sA,_=render(objs,avs,(LKX,LY),(-LAX,LY),mode='joined',stitch_overlap=True,extra=poster)
cv.save(f'/tmp/td3/ver/A3_{ver}.png')
