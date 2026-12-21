import sys; sys.path.insert(0,'/tmp/td3/src')
from td import *
OUT='/mnt/project-files/proposal-v2/timediff-v3/images'
V='/tmp/td3/ver'
def paper_bg(w,h,seed=5): return R.paper_real(w,h,'#efe4cc',seed=seed,mott=0.05)
def put_card(cv,im,x,y,pad=8,seed=1):
    w,h=im.size
    sheet(cv,[[(x-pad,y-pad),(x+w+pad,y-pad),(x+w+pad,y+h+pad),(x-pad,y+h+pad)]],'#fbf3df',elev=7,seed=seed,shadow=1.0)
    cv.paste(im.convert('RGB'),(x,y))
def cap(cv,xy,text,size=30,col=(70,48,40),anchor='la',serif=True):
    d=ImageDraw.Draw(cv); f=ImageFont.truetype(FONT_TC if serif else SANS,size)
    x,y=xy
    if anchor=='ma': x-=d.textlength(text,font=f)/2
    d.text((x,y),text,font=f,fill=col)
def arrow(cv,x0,y,x1,col='#f0a35a',seed=3):
    # 紙剪的粗箭頭
    h=26; head=44
    poly=[(x0,y-h/2),(x1-head,y-h/2),(x1-head,y-h),(x1,y),(x1-head,y+h),(x1-head,y+h/2),(x0,y+h/2)]
    sheet(cv,[poly],col,elev=5,seed=seed,shadow=0.9)

# 1 甲1 hero
im=Image.open(f'{V}/A1_hero_v4.png'); cv=im.copy(); frame_out(cv,f'{OUT}/甲1_鋪陳_影子朝對岸長.png',vignette=0.18,grain=0.015)
# 甲2
im=Image.open(f'{V}/A2_v4.png'); frame_out(im,f'{OUT}/甲2_回來的畫面_影子握手.png',vignette=0.18,grain=0.015)
# 甲3
im=Image.open(f'{V}/A3_poster_v2.png'); im.save(f'{OUT}/甲3_海報_一天四個影子.png')
# 甲1b 三步
cv=paper_bg(1800,470,7)
cap(cv,(900,22),'影子怎麼先出現：三個瞬間，不用文字也看得懂',38,anchor='ma')
steps=['① 放下一張牌：影子貼在腳邊','② 時間走：影子變長、朝對岸伸','③ 影子頂到接縫：停住，等翻牌']
for i in range(3):
    fr=Image.open(f'{V}/A1_s{i+1}_v2.png').convert('RGB').crop((150,240,1450,900)).resize((540,274*1+0 if False else 274),Image.LANCZOS) if False else Image.open(f'{V}/A1_s{i+1}_v2.png').convert('RGB').crop((150,260,1450,900)).resize((546,269),Image.LANCZOS)
    x=40+i*600; y=100; put_card(cv,fr,x,y,seed=10+i)
    cap(cv,(x,y+300),steps[i],26,serif=True)
    if i<2: arrow(cv,x+560,y+135,x+640,seed=20+i)
frame_out(cv,f'{OUT}/甲1b_鋪陳三步.png',vignette=0.0,grain=0.01)
# 乙1 三格
cv=paper_bg(1800,820,9)
cap(cv,(900,20),'影子先出現，再被對方的那一天填滿（鋪陳）',38,anchor='ma')
st=['① 只有我的影子：深色剪影','② 對方出現：影子從腳往上被填','③ 填滿：影子裡是你的街、你在揮手']
for i in range(3):
    fr=Image.open(f'{V}/B1_f{i+1}_v5.png').convert('RGB').resize((520,585),Image.LANCZOS)
    x=44+i*600; y=96; put_card(cv,fr,x,y,seed=30+i)
    cap(cv,(x,y+612),st[i],26)
    if i<2: arrow(cv,x+536,y+300,x+596,seed=40+i)
frame_out(cv,f'{OUT}/乙1_鋪陳_影子被對方填滿.png',vignette=0.0,grain=0.01)
# 乙2 兩支手機
cv=paper_bg(1860,1120,11)
cap(cv,(930,18),'回來的畫面：從影子裡走出來，站在我的街上',38,anchor='ma')
for i,(n,label,col) in enumerate((('B2_K','高雄那支手機',(47,95,168)),('B2_A','阿姆斯特丹那支手機',(184,79,22)))):
    pane=Image.open(f'{V}/{n}_v5.png').convert('RGB')
    x=60+i*930; y=100
    # 手機外殼
    bz=26
    sheet(cv,[P.rrect_pts(x-bz,y-bz,x+800+bz,y+900+bz,58,8)],'#2a2a33',elev=9,seed=50+i,shadow=1.0)
    m=P.mask_from(pane.size,[P.rrect_pts(0,0,800,900,36,8)])
    cv.paste(pane,(x,y),m)
    chip(cv,(x+260,y+912+bz-20),label,col,size=26)
frame_out(cv,f'{OUT}/乙2_回來的畫面_從影子裡走出來.png',vignette=0.0,grain=0.01)
im=Image.open(f'{V}/B3_v2.png'); im.save(f'{OUT}/乙3_海報_我的影子裡是你的一天.png')
print('ok')
