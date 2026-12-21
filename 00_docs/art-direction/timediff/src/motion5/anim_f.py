import sys,math; sys.path.insert(0,'/tmp/td3/src')
from ink2 import *
OUT='/tmp/td3/anim/f'; os.makedirs(OUT,exist_ok=True)
def ease(x): x=max(0,min(1,x)); return x*x*(3-2*x)
BB=(200,225,1400,900)
def fmt(m): return '%02d:%02d'%(m//60,m%60)
F=ImageFont.truetype('/mnt/project-files/art-v8/fonts/NotoSerifTC.ttf',26)
def tagtxt(t):
    if t<3: return '① 放牌：影子開始伸長'
    if t<6: return '② 影子靠近，兩色墨沿影子印出'
    if t<10: return '③ 影子重疊處疊出第三色'
    return '④ 定格（鏡頭固定不動）'
cache={}
for n in range(144):
    fn=f'{OUT}/{n:04d}.jpg'
    if os.path.exists(fn): continue
    t=n/12
    if t<5: key=('r',n); f=0.15+1.15*ease(t/5); p=ease(t/3.5)
    else: k=n%12; key=('s',k); f=1.3+0.04*math.sin(k/12*2*math.pi); p=1.0
    if key not in cache: cache[key]=comp_ink(f,p)
    im=cache[key].crop(BB).resize((1600,900),Image.LANCZOS)
    tK=12*60+int(240*min(1,t/9))
    chip(im,(28,24),'高雄  '+fmt(tK),(47,95,168)); chip(im,(1600-28-250,24),'阿姆斯特丹  '+fmt((tK-420)%1440),(184,79,22))
    ImageDraw.Draw(im).text((24,846),'概念示意，非最終美術｜'+tagtxt(t),font=F,fill=(255,250,235),stroke_width=3,stroke_fill=(60,44,40))
    im.resize((960,540),Image.LANCZOS).save(fn,quality=88)
print('done',len(os.listdir(OUT)))
