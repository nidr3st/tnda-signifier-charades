import sys,time,os,math; sys.path.insert(0,'/tmp/td3/src')
from sil import *
from b2s import world_half
LY=0.85
OUT='/tmp/td3/anim/b'; os.makedirs(OUT,exist_ok=True)
def ease(x): x=max(0,min(1,x)); return x*x*(3-2*x)
base=light_wash(make_base())
CFG={'K':('khh',kc),'A':('ams',ac)}
HOST={'K':dict(off=0,SX=520,host_x=150,guest_x=440,L=(1.45,LY)),'A':dict(off=800,SX=290,host_x=650,guest_x=360,L=(-1.0,LY))}
FEET=888; SC=2.15; HBY=700; GBY=730
def wv(city,w=0.0):
    return pose([-8,-4],[150+w,170+w]) if city=='K' else pose([-150-w,-170-w],[8,4])
# 預渲染：窗內的對方世界（客人在窗內／不在）
ins={}
t=time.time()
for h in 'KA':
    g='A' if h=='K' else 'K'; goff=800 if h=='K' else 0; off=HOST[h]['off']
    gp=pose([-150,-170],[8,4]) if g=='A' else pose([-8,-4],[150,170])
    for inwin in (True,False):
        gw=world_half(g,(goff+HOST[h]['SX'],760) if inwin else None,gp,360)
        im=Image.new('RGB',(W,H),(0,0,0)); im.paste(gw.crop((goff,0,goff+800,900)),(off,0)); ins[(h,inwin)]=im
sils={}
for h in 'KA':
    city,cfg=CFG[h]; s=sil_of(city,cfg,wv(h)); sils[h]=shift_mask(s,HOST[h]['off']+HOST[h]['SX']-800,FEET-640,SC)
print('prep',time.time()-t,flush=True)
def render(fill,inwin,guest_a,f,w):
    """fill 窗填滿度；inwin 窗內是否有客人；guest_a 客人走到街上的透明度（0=不在）；f 影長倍率；w 揮手角"""
    cv=base.copy()
    for h in 'KA':
        cv=window_cut(cv,ins[(h,inwin)],sils[h],fill_level=None if fill>=1 else fill)
    plum=Image.new('L',cv.size,0); ind=Image.new('L',cv.size,0); items=[]
    for h in 'KA':
        city,cfg=CFG[h]; H_=HOST[h]; off=H_['off']
        hl,hp,hm=avatar(cv,city,cfg,wv(h,w*(1 if h=='K' else -1)),(off+H_['host_x'],HBY),UN); items.append((HBY,hl,hp,hm,h,1.0,h))
        if guest_a>0:
            g='A' if h=='K' else 'K'; gc,gcfg=CFG[g]
            slide=(1-guest_a)*60
            gx=off+H_['guest_x']+(slide if h=='K' else -slide)
            gl,gp_,gm=avatar(cv,gc,gcfg,wv(g,-w*(1 if g=='K' else -1)),(gx,GBY),UN); items.append((GBY,gl,gp_,gm,g,guest_a,h))
    for by,lay,pos,m,who,a,host in items:
        L=(HOST[host]['L'][0]*f,LY) if HOST[host]['L'][0]>0 else (HOST[host]['L'][0]*f,LY)
        s=ground_shadow(m,by,*L); off=HOST[host]['off']; s=clip_half(s,off,off+800)
        if a<1: s=s.point(lambda v:int(v*a))
        if who=='K': plum=ImageChops.lighter(plum,s)
        else: ind=ImageChops.lighter(ind,s)
    cv=apply_shadow(cv,plum,(84,40,66),0.8,seed=1); cv=apply_shadow(cv,ind,(36,54,104),0.8,seed=2)
    for by,lay,pos,m,who,a,host in sorted(items,key=lambda t:t[0]):
        if a>=1: paste_avatar(cv,lay,pos)
        else:
            tmp=cv.copy(); paste_avatar(tmp,lay,pos); cv=Image.blend(cv,tmp,a)
    cv=crease(cv); cv=stitches(cv)
    return cv
def fmt(m): return '%02d:%02d'%(m//60,m%60)
def chips_t(cv,tK):
    chip(cv,(28,24),'高雄  '+fmt(tK),(47,95,168)); chip(cv,(1600-28-250,24),'阿姆斯特丹  '+fmt((tK-420)%1440),(184,79,22))
def tag(cv,text):
    from PIL import ImageFont
    d=ImageDraw.Draw(cv); f=ImageFont.truetype('/mnt/project-files/art-v8/fonts/NotoSerifTC.ttf',24)
    d.text((24,H-48),text,font=f,fill=(255,250,235),stroke_width=3,stroke_fill=(60,44,40))
def card(cv,cx,cy,sx,y_off,col,mark):
    w=int(110*max(sx,0.04)); h=150; x0,x1=cx-w//2,cx+w//2; y0=cy-h//2+y_off
    sheet(cv,[[(x0,y0),(x1,y0),(x1,y0+h),(x0,y0+h)]],col,elev=6,seed=5,shadow=0.9)
    if sx>0.3:
        d=ImageDraw.Draw(cv); r=int(22*sx); d.ellipse([cx-r,y0+h//2-r,cx+r,y0+h//2+r],fill=mark)
n=0
def save(cv):
    global n
    cv.resize((960,540),Image.LANCZOS).save(f'{OUT}/{n:04d}.jpg',quality=88); n+=1
if __name__=='__main__':
    only=int(sys.argv[1]) if len(sys.argv)>1 else None
    t0=time.time()
    P1=48
    for i in range(P1):
        t=i/(P1-1); fill=ease((t-0.12)/0.88); f=0.35+0.65*ease(t)
        cv=render(fill,True,0,f,0)
        drop=ease(t/0.18)
        card(cv,330,810,1.0,int((1-drop)*-420),(251,240,214),(222,150,60)); card(cv,1270,810,1.0,int((1-drop)*-420),(251,240,214),(120,150,210))
        chips_t(cv,12*60+int(210*ease(t))); tag(cv,'概念示意，非最終美術｜① 放牌：影子窗被對方此刻的街一格一格填滿')
        save(cv)
        if only and n>=only: break
    if only: print(time.time()-t0); sys.exit()
    P2=24
    for i in range(P2):
        t=i/(P2-1); sx=abs(math.cos(t*math.pi))
        cv=render(1,True,0,1.0,10*math.sin(t*math.pi))
        card(cv,330,810,sx,int(-60*math.sin(t*math.pi)),(222,150,60) if t>0.5 else (251,240,214),(251,240,214) if t>0.5 else (222,150,60))
        card(cv,1270,810,sx,int(-60*math.sin(t*math.pi)),(120,150,210) if t>0.5 else (251,240,214),(251,240,214) if t>0.5 else (120,150,210))
        chips_t(cv,15*60+30); tag(cv,'概念示意，非最終美術｜② 翻牌：對方從影子裡開始走出來'); save(cv)
    P3=48
    for i in range(P3):
        t=i/(P3-1); e=ease(t/0.8)
        a=render(1,True,0,1.0,12*math.sin(t*6)); b=render(1,False,e,1.0,12*math.sin(t*6))
        cv=Image.blend(a,b,e)
        chips_t(cv,15*60+30+int(30*t)); tag(cv,'概念示意，非最終美術｜③ 走出影子，站進你的一天（兩邊同時）'); save(cv)
        lastc=cv
    pv=Image.open('/tmp/td3/ver/B3_v2.png').convert('RGB'); pv=pv.resize((1600,int(pv.height*1600/pv.width)),Image.LANCZOS)
    if pv.height>900: pv=pv.crop((0,(pv.height-900)//2,1600,(pv.height-900)//2+900))
    P4=36
    for i in range(P4):
        e=ease(i/(P4-1)/0.35)
        cv=Image.blend(lastc,pv.resize((1600,900)),e); tag(cv,'概念示意，非最終美術｜④ 定格：影子窗海報'); save(cv)
    print('frames',n,time.time()-t0)
