import sys,math; sys.path.insert(0,'/tmp/td3/src')
import sk, ink
from sk import *
OUT='/tmp/td3/anim/e'; os.makedirs(OUT,exist_ok=True)
def ease(x): x=max(0,min(1,x)); return x*x*(3-2*x)
BA=(0,0,1600,900); BB=(200,225,1400,900); BC=(300,268,1300,830)
def lerp(a,b,t): return tuple(a[i]+(b[i]-a[i])*t for i in range(4))
def cam(t):
    if t<2.5: return BA
    if t<5: return lerp(BA,BB,ease((t-2.5)/2.5))
    if t<8: return BB
    if t<9.5: return lerp(BB,BC,ease((t-8)/1.5))
    if t<10.5: return BC
    return lerp(BC,BA,ease((t-10.5)/1.5))
def fmt(m): return '%02d:%02d'%(m//60,m%60)
F=ImageFont.truetype('/mnt/project-files/art-v8/fonts/NotoSerifTC.ttf',26)
def tagtxt(t):
    if t<2.5: return '① 全景：兩座城市同一個空間，影子開始伸長'
    if t<5: return '② 推近到中景：兩色墨開始印出來'
    if t<8: return '③ 中景：影子重疊，墨疊出第三色'
    if t<9.5: return '④ 推近：貼近重疊的光'
    if t<10.5: return '④ 近取：兩層網點疊印'
    return '⑤ 拉回全景：回到同一個空間'
cache={}
def get(key,f,p,KCc,ACc):
    if key not in cache:
        sk.pools=lambda cv,pp,KC=None,AC=None: ink.pools_ink(cv,pp)
        cache[key]=sk.comp(f,p)
    return cache[key]
FPS=12; N=144
for n in range(N):
    fn=f'{OUT}/{n:04d}.jpg'
    if os.path.exists(fn): continue
    t=n/FPS
    if t<5:
        f=0.15+1.15*ease(t/5); p=0.8*ease((t-1)/4); key=('r',n); KCc=(255,206,140); ACc=(140,180,250)
    else:
        k=n%12; f=1.3+0.04*math.sin(k/12*2*math.pi); p=1.0; key=('s',k)
        d=min(1,(t-5)/6); KCc=(255,206-int(40*d),140-int(40*d)); ACc=(110+int(60*d),150+int(50*d),235)
        key=('s',k)
    cv=get(key,f,p,KCc,ACc)
    if len(cache)>40: 
        for kk in list(cache)[:10]: cache.pop(kk)
    b=cam(t); im=cv.crop(tuple(int(round(v)) for v in b)).resize((1600,900),Image.LANCZOS)
    tK=12*60+int(240*min(1,t/9))
    chip(im,(28,24),'高雄  '+fmt(tK),(47,95,168)); chip(im,(1600-28-250,24),'阿姆斯特丹  '+fmt((tK-420)%1440),(184,79,22))
    d=ImageDraw.Draw(im); d.text((24,846),'概念示意，非最終美術｜'+tagtxt(t),font=F,fill=(255,250,235),stroke_width=3,stroke_fill=(60,44,40))
    im.resize((960,540),Image.LANCZOS).save(fn,quality=88)
print('done',len(os.listdir(OUT)))
