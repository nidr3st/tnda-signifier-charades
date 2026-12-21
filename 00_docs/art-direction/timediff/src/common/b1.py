import sys; sys.path.insert(0,'/tmp/td3/src')
from render2 import *
from layout import kc, ac, UN
ver=sys.argv[1]
LY=0.85; LK=(1.45,LY); LA=(-1.0,LY); BY=600
own=[('K',scooter,250,745,1.05),('K',soy_cup,95,700,0.85),('A',bike,1420,740,1.0),('A',lamp,1450,640,0.8)]
kj=pose([-8,-4],[20,12]); aj=pose([-20,-12],[8,4])
avs=[('K','khh',kc,kj,(110,BY),UN),('A','ams',ac,aj,(1290,BY),UN)]
guests=[('A',scooter,1060,770,1.05,'K')]
tmp=make_base(); sc=scooter(tmp,250,745,1.05)
sh_sc=clip_half(ground_shadow(sc.mask,745,*LK),0,800)
land=Image.new('L',(W,H),0); g=scooter(tmp.copy(),1060,770,1.05); land=clip_half(ground_shadow(g.mask,770,*LA),800,1600)
def bez(p0,p1,p2,n=60): return [((1-t)**2*p0[0]+2*(1-t)*t*p1[0]+t*t*p2[0],(1-t)**2*p0[1]+2*(1-t)*t*p1[1]+t*t*p2[1]) for t in np.linspace(0,1,n)]
def thread(cv,pts,dash=26,gap=18):
    d=ImageDraw.Draw(cv,'RGBA'); acc=0; on=True; seg=[]
    def flush(seg):
        if len(seg)>1:
            d.line([(x+2,y+3) for x,y in seg],fill=(30,20,30,110),width=6); d.line(seg,fill=(252,244,222,255),width=4)
    for i in range(len(pts)-1):
        x0,y0=pts[i]; x1,y1=pts[i+1]; L=math.hypot(x1-x0,y1-y0); acc+=L
        if on: seg.append((x0,y0))
        if acc>(dash if on else gap):
            if on: seg.append((x1,y1)); flush(seg); seg=[]
            on=not on; acc=0
    return cv
def extra(cv):
    cv=thread(cv,bez((520,812),(800,330),(1090,806)))
    cv,_=fly_piece(cv,sh_sc,8,(470,-285),(84,40,66),elev=22,seed=3)
    cv=outline_dashes(land,cv,dash=11)
    return cv
cv,*_=render2(own,guests,avs,LK,LA,seam='tape',extra=extra,tints=((84,40,66),(36,54,104)))
cv.save(f'/tmp/td3/ver/B1_{ver}.png')
