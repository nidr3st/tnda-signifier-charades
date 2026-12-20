import sys; sys.path.insert(0,'/tmp/w'); sys.path.insert(0,'/tmp/w/src')
from cards import *
from PIL import ImageEnhance
exec(open('/tmp/w/board_cards2.py').read().split("b=Image.new")[0].split("from cards import *")[1].replace("from PIL import ImageEnhance",""))
BG=(239,228,200)
pier=load(R+'pier2.jpg',640); pc=A6(pier,None,clean=11,minfrac=0.005)
PW,PH=520,390
raw=pier.resize((PW,PH)); col_=pc.resize((PW,PH))
poster=Image.open('/mnt/project-files/collage-style/avatar-kit/previews/scene_ams_composite.png').convert('RGB').resize((PW,PH))
# ② 撕開：海報中間撕出一個洞，洞裡是拼貼化鏡頭
hole=Image.new('L',(PW,PH),0); dd=ImageDraw.Draw(hole); dd.polygon([(120,70),(400,50),(440,200),(380,330),(140,340),(90,200)],fill=255); import random,math
random.seed(4)
pts=[]
base_pts=[(120,70),(400,50),(440,200),(380,330),(140,340),(90,200)]
for i in range(len(base_pts)):
    a_,b_=base_pts[i],base_pts[(i+1)%len(base_pts)]
    for k in range(8):
        t=k/8; pts.append((a_[0]+(b_[0]-a_[0])*t+random.uniform(-5,5),a_[1]+(b_[1]-a_[1])*t+random.uniform(-5,5)))
hole=Image.new('L',(PW,PH),0); ImageDraw.Draw(hole).polygon(pts,fill=255)
p2=poster.copy(); p2=Image.composite(col_,p2,hole)
base=Image.new('RGB',(PW,PH),BG); base.paste(p2); bigh=hole.filter(ImageFilter.MaxFilter(15))
edge=Image.new('RGB',(PW,PH),PAPER); e=ImageChops.subtract(bigh,hole); base.paste(edge,(0,0),e)
sh=shadow(hole.filter(ImageFilter.MaxFilter(3)),(3,6)); 
p2=base
# ④ 化身同框
av=Image.open('/tmp/kit2/avatars.png').convert('RGBA'); a=av.crop((60,0,420,520)); a=a.crop(a.getbbox()); a=a.resize((int(a.width*0.85),int(a.height*0.85)),Image.LANCZOS)
p4=col_.copy().convert('RGBA'); m=a.split()[3]; mm=m.filter(ImageFilter.MaxFilter(13)); 
L=Image.new('RGBA',p4.size,(0,0,0,0)); pos=(250,PH-a.height-6)
shd=Image.new('L',p4.size,0); shd.paste(mm,(pos[0]+4,pos[1]+7)); shd=shd.filter(ImageFilter.GaussianBlur(5)).point(lambda v:int(v*.38))
p4.paste((0,0,0),(0,0),shd); w=Image.new('L',p4.size,0); w.paste(mm,pos); p4.paste(PAPER,(0,0),w); p4.alpha_composite(a,pos); p4=p4.convert('RGB')
pan=[poster,p2,None,p4]
W=4*PW+5*60; H=PH+270
b=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(b)
caps=['① 一天補滿，海報拼好','② 紙片撕開，露出即時鏡頭','③ 鏡頭先拼貼化（右）','④ 化身走進去，同框']
for i,c in enumerate(caps): d.text((60+i*(PW+60),40),c,font=F(32),fill=(42,27,94))
def pasteS(img,x,y,rot=0): 
    m=Image.new('L',img.size,255); put(b,img,(x,y),rot=rot,border=7)
put(b,poster,(60,120),rot=-1); put(b,p2,(60+(PW+60),120),rot=1)
# ③ 左原片右拼貼
half=PW//2-6
put(b,raw.crop((0,0,half,PH)).resize((half,PH)),(60+2*(PW+60)-10,120),rot=-2,border=5)
put(b,col_.crop((half,0,PW,PH)),(60+2*(PW+60)+half+10,120),rot=2,border=5)
put(b,p4,(60+3*(PW+60),120),rot=-1)
for i in range(3): d.polygon([(60+i*(PW+60)+PW+14,330),(60+i*(PW+60)+PW+14,370),(60+i*(PW+60)+PW+46,350)],fill=(90,80,120))
d.text((60,PH+200),'示意：用高雄駁二測試照代替阿姆斯特丹即時鏡頭；人物是造型庫新頭部。授權未確認，僅供內部示意。',font=F(24),fill=(90,80,120))
b.save('/tmp/w/out/arrival_v2.png'); print(b.size)
