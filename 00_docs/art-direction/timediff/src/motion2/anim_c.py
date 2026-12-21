import sys,time,os; sys.path.insert(0,'/tmp/td3/src')
from layout import *
import pickle
t=time.time()
base=light_wash(make_base())
tmp=base.copy(); items=[]
for side,fn,x,by,s in OBJS:
    o=fn(tmp,x,by,s); items.append((side,o,by))
avs=[]
for side,city,cfg,joints,foot,unit in AVS:
    lay,pos,mask=avatar(tmp,city,cfg,joints,foot,unit); avs.append((side,lay,pos,mask,foot[1]))
print('prep',time.time()-t)
t=time.time()
def shadows(f, tape_mode, ga=1.0):
    sK=Image.new('L',base.size,0); sA=Image.new('L',base.size,0)
    LK=(LKX*f,LY); LA=(-LAX*f,LY)
    for side,o,by in items:
        L=LK if side=='K' else LA
        s=ground_shadow(o.mask,by,*L)
        if tape_mode: s=clip_half(s,0,800) if side=='K' else clip_half(s,800,1600)
        if side=='K': sK=ImageChops.lighter(sK,s)
        else: sA=ImageChops.lighter(sA,s)
    for side,lay,pos,mask,by in avs:
        L=LK if side=='K' else LA
        s=ground_shadow(mask,by,*L)
        if tape_mode: s=clip_half(s,0,800) if side=='K' else clip_half(s,800,1600)
        if side=='K': sK=ImageChops.lighter(sK,s)
        else: sA=ImageChops.lighter(sA,s)
    return sK,sA

import math
OUT='/tmp/td3/anim/c'; os.makedirs(OUT,exist_ok=True)
poster=Image.open('/tmp/td3/ver/A3_poster_v2.png').convert('RGB')
def ease(x): x=max(0,min(1,x)); return x*x*(3-2*x)
KC=(255,206,140); AC=(140,180,250)
def comp(f, tape_mode, patch=0.0, pull=0.0):
    sK,sA=shadows(f,tape_mode)
    cv=base.copy()
    if tape_mode: cv=tape(cv)
    cv=apply_shadow(cv,sK,(80,38,62),0.82,seed=1); cv=apply_shadow(cv,sA,(34,52,100),0.82,seed=2)
    cv=rim_of(sK,cv,amt=0.16); cv=rim_of(sA,cv,amt=0.16)
    if patch>0:
        inter=ImageChops.darker(sK,sA)
        m=inter.point(lambda v:255 if v>110 else 0).filter(ImageFilter.MinFilter(9)).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(1.2))
        a=np.asarray(cv,np.float32); mm=np.asarray(m,np.float32)[...,None]/255*patch
        h,w=mm.shape[:2]; xx=np.arange(w,dtype=np.float32)[None,:,None]
        wgt=np.clip((xx-640)/320,0,1)
        kc_=np.array(KC,np.float32); ac_=np.array(AC,np.float32)
        grad=kc_*(1-wgt)+ac_*wgt
        yy=np.arange(h,dtype=np.float32)[:,None,None]
        grad=grad*(0.82+0.25*np.clip((yy-450)/450,0,1))   # 越往前越亮，像光透過來
        base_fl=np.asarray(base,np.float32)
        mix=base_fl*0.35+grad*0.75
        out=a*(1-mm)+np.clip(mix,0,255)*mm
        # 交疊區的光暈（兩色光從兩邊滲出）
        gl=np.asarray(m.filter(ImageFilter.GaussianBlur(14)),np.float32)[...,None]/255*patch
        out=out+(grad-out)*gl*0.22
        # 切口厚度
        off=ImageChops.offset(m,4,5); rim=np.asarray(ImageChops.subtract(m,off),np.float32)[...,None]/255
        out=out*(1-rim*0.25)
        cv=Image.fromarray(np.clip(out,0,255).astype(np.uint8))
        # 交疊邊緣：左半暖白線、右半冷白線
        ed=ImageChops.subtract(m,m.filter(ImageFilter.MinFilter(7)))
        e=np.asarray(ed,np.float32)[...,None]/255*patch
        edc=np.array([255,236,200],np.float32)*(1-wgt)+np.array([214,234,255],np.float32)*wgt
        cv=Image.fromarray(np.clip(np.asarray(cv,np.float32)*(1-e*0.8)+edc*e*0.8,0,255).astype(np.uint8))
    order=[(by,'o',(fn,x,by,s)) for (side,fn,x,by,s) in OBJS]+[(by,'a',(lay,pos)) for (side,lay,pos,mask,by) in avs]
    order.sort(key=lambda t:t[0])
    for by,kind,d in order:
        if kind=='o': d[0](cv,d[1],d[2],d[3])
        else: paste_avatar(cv,d[0],d[1])
    if not tape_mode:
        cv=crease(cv); cv=stitches(cv)
    return cv
def card(cv,cx,cy,sx,y_off,col,mark):
    w=int(110*max(sx,0.04)); h=150
    x0,x1=cx-w//2,cx+w//2; y0=cy-h//2+y_off
    sheet(cv,[[(x0,y0),(x1,y0),(x1,y0+h),(x0,y0+h)]],col,elev=6,seed=5,shadow=0.9)
    if sx>0.3:
        d=ImageDraw.Draw(cv); r=int(22*sx); d.ellipse([cx-r,y0+h//2-r,cx+r,y0+h//2+r],fill=mark)
def fmt(m): return '%02d:%02d'%(m//60,m%60)
def chips_t(cv,tK):
    chip(cv,(28,24),'高雄  '+fmt(tK),(47,95,168)); chip(cv,(1600-28-250,24),'阿姆斯特丹  '+fmt((tK-420)%1440),(184,79,22))
def tag(cv,text):
    from PIL import ImageFont
    d=ImageDraw.Draw(cv); f=ImageFont.truetype('/mnt/project-files/art-v8/fonts/NotoSerifTC.ttf',24)
    d.text((24,H-48),text,font=f,fill=(255,250,235),stroke_width=3,stroke_fill=(60,44,40))
FPS=12; frames=[]
def zoom(cv,z):
    if z<=1.0001: return cv
    w,h=cv.size; cw,ch=w/z,h/z; x0=(w-cw)/2; y0=(h-ch)*0.6
    return cv.crop((int(x0),int(y0),int(x0+cw),int(y0+ch))).resize((w,h),Image.LANCZOS)
n=0
def save(cv):
    global n
    cv.resize((960,540),Image.LANCZOS).save(f'{OUT}/{n:04d}.jpg',quality=88); n+=1
# P1 放牌＋影子變長 (0-4s)
P1=30
for i in range(P1):
    if os.path.exists(f'{OUT}/{n:04d}.jpg'):
        n+=1; continue
    t=i/(P1-1); f=0.12+0.88*ease((t-0.12)/0.88)
    cv=comp(f,True)
    drop=ease(t/0.18)
    card(cv,420,800,1.0,int((1-drop)*-420),(251,240,214),(222,150,60))
    card(cv,1180,800,1.0,int((1-drop)*-420),(251,240,214),(120,150,210))
    chips_t(cv,12*60+int(210*ease((t-0.1)/0.9))); tag(cv,'概念示意，非最終美術｜① 放牌，影子隨時間變長')
    save(zoom(cv,1+0.02*t))
# P2 翻牌，膠帶換縫線，影子越過接縫 (4-6s)
P2=18
fa=comp(1.0,True); 
for i in range(P2):
    if os.path.exists(f'{OUT}/{n:04d}.jpg'):
        n+=1; continue
    t=i/(P2-1); e=ease(t)
    fb=comp(1.0,False,patch=e)
    cv=Image.blend(fa,fb,e)
    sx=abs(math.cos(t*math.pi)); face=(t>0.5)
    col=(120,150,210) if face else (251,240,214)
    card(cv,420,800,sx,int(-60*math.sin(t*math.pi)),(222,150,60) if t>0.5 else (251,240,214),(251,240,214) if t>0.5 else (222,150,60))
    card(cv,1180,800,sx,int(-60*math.sin(t*math.pi)),(120,150,210) if t>0.5 else (251,240,214),(251,240,214) if t>0.5 else (120,150,210))
    chips_t(cv,15*60+30); tag(cv,'概念示意，非最終美術｜② 翻牌：影子越過接縫，重疊處亮起')
    save(zoom(cv,1.02+0.01*t))
# P3 握手，影子微微搖動 (6-9s)
P3=60
for i in range(P3):
    if os.path.exists(f'{OUT}/{n:04d}.jpg'):
        n+=1; continue
    t=i/(P3-1); f=1.0+0.035*math.sin(t*2*math.pi*1.5)
    KC=(255,206-int(40*t),140-int(40*t)); AC=(110+int(60*t),150+int(50*t),235)
    cv=comp(f,False,patch=1.0)
    chips_t(cv,15*60+30+int(30*t)); tag(cv,'概念示意，非最終美術｜③ 影子重疊處，同時有兩座城市的天色')
    save(zoom(cv,1.03+0.02*t)); last=cv
# P4 定格
KC=(255,166,100); AC=(170,200,235)
last=comp(1.0+0.035*math.sin(1*2*math.pi*1.5),False,patch=1.0); chips_t(last,15*60+60)
for i in range(30):
    cv=last.copy(); tag(cv,'概念示意，非最終美術｜④ 定格：交疊區＝兩個時間的光混在一起'); save(cv)
print('frames',n)
