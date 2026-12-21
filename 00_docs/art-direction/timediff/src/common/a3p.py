import sys; sys.path.insert(0,'/tmp/td3/src')
from layout import *
import numpy as np
ver=sys.argv[1]
def bd(city,tag,mul,add,sat=1.0):
    im=Image.open(f'{WORK}/bg_{city}_{tag}.png').convert('RGB').resize((800,450),Image.LANCZOS)
    return grade(im,mul=mul,add=add,sat=sat)
def base_for(kt,at):
    kcfg=dict(m=('m',(1.04,0.96,0.88),(8,0,-4),(60,330)), n=('n',(1.03,1.03,1.0),(0,0,0),(400,0)), e=('e',(1.06,0.93,0.80),(6,0,-6),(40,300)), d=('d',(0.80,0.62,0.74),(8,0,10),(150,500)))[kt]
    acfg=dict(n=('n',(0.34,0.42,0.68),(0,0,8),(1180,520)), d=('d',(0.74,0.64,0.86),(14,4,8),(1500,450)), e=('e',(0.90,0.97,1.08),(-4,2,8),(1560,300)), z=('z',(1.04,1.05,1.04),(0,2,2),(800,0)))[at]
    cv=Image.new('RGB',(W,H),(240,230,210))
    cv.paste(bd('khh',kcfg[0],kcfg[1],kcfg[2]),(0,0)); cv.paste(bd('ams',acfg[0],acfg[1],acfg[2]),(800,0))
    kfl={'m':'#ecbf93','n':'#efc79f','e':'#ecbf93','d':'#d8a283'}[kt]; afl={'n':'#8a7078','d':'#a58590','e':'#b79384','z':'#bf9b8c'}[at]
    sheet(cv,[[(0,452),(800,452),(800,905),(0,905)]],kfl,elev=0,seed=101,shadow=0.0,pattern=terrazzo,mott=0.05)
    sheet(cv,[[(800,452),(1600,452),(1600,905),(800,905)]],afl,elev=0,seed=102,shadow=0.0,pattern=herringbone,mott=0.04)
    sheet(cv,[[(-10,436),(800,436),(800,468),(-10,468)]],'#fbf0d8',elev=6,seed=103,shadow=0.8)
    sheet(cv,[[(800,436),(1610,436),(1610,468),(800,468)]],'#e6dccb' if at!='n' else '#8f8794',elev=6,seed=104,shadow=0.8)
    kw={'m':((255,205,150),0.30),'n':((255,250,235),0.22),'e':((255,196,120),0.30),'d':((255,150,120),0.28)}[kt]
    aw={'n':((255,214,130),0.0),'d':((255,190,170),0.22),'e':((214,224,255),0.22),'z':((255,255,245),0.2)}[at]
    cv=wash(cv,kcfg[3][0],kcfg[3][1],900,kw[0],kw[1]); cv=wash(cv,acfg[3][0],acfg[3][1],800,aw[0],aw[1])
    if at=='n':  # 街燈的暖光池
        cv=wash(cv,1000,700,320,(255,206,120),0.42)
    return cv
LX={'m':1.55,'n':0.38,'e':1.45,'d':2.3}; LXA={'n':1.0,'d':2.2,'e':1.43,'z':0.40}
SH={'m':(88,44,62),'n':(100,56,64),'e':(80,38,62),'d':(70,34,72)}; SHA={'n':(18,26,62),'d':(54,40,94),'e':(34,52,100),'z':(70,80,120)}
def solve_pos(lk,la):
    tmp=Image.new('RGB',(W,H)); out=[]
    for side,city,j,L in (('K','khh',kj,lk),('A','ams',aj,-la)):
        _,_,m=avatar(tmp,city,kc if side=='K' else ac,j,(500,BY),UN)
        s=ground_shadow(m,BY,L,LY); bb=s.point(lambda v:255 if v>60 else 0).getbbox()
        tip=bb[2] if side=='K' else bb[0]; out.append(tip-500)
    return 800-out[0]+36, 800-out[1]-36   # 稍微重疊

def panel(kt,at,rel,name):
    lk,la=LX[kt],LXA[at]; kx,ax=solve_pos(lk,la); print(kt,at,kx,ax)
    objs=[]
    for side,fn,dx,by,sc in rel: objs.append((side,fn,int((kx if side=='K' else ax)+dx),by,sc))
    avs=[('K','khh',kc,kj,(int(kx),BY),UN),('A','ams',ac,aj,(int(ax),BY),UN)]
    base=base_for(kt,at)
    cv,_,_,_=render(objs,avs,(lk,LY),(-la,LY),mode='joined',stitch_overlap=True,base=base,chips='none',shadow_tints=(SH[kt],SHA[at]))
    cv.save(f'/tmp/td3/ver/{name}.png'); return cv
PAN=[('m','n',[('K',scooter,-290,745,1.0),('K',stool,190,705,0.85),('A',lamp,-170,665,0.85),('A',bike,250,770,0.95)],'08:30','01:30'),
     ('n','d',[('K',soy_cup,-240,705,0.9),('K',parasol,105,650,0.85),('A',tulip_bucket,-190,705,0.95),('A',bench,260,735,0.9)],'12:30','05:30'),
     ('e','e',[('K',scooter,-330,745,1.0),('K',soy_cup,170,690,0.85),('A',lamp,-180,665,0.85),('A',tulip_bucket,230,730,0.9)],'15:30','08:30'),
     ('d','z',[('K',stool,200,725,0.9),('K',parasol,400,660,0.85),('A',bench,230,715,0.9),('A',bike,470,770,0.95)],'19:30','12:30')]
if __name__=='__main__':
    which=[int(x) for x in sys.argv[2:]] or range(4)
    for i in which:
        kt,at,rel,t1,t2=PAN[i]; panel(kt,at,rel,f'A3p{i+1}_{ver}')
