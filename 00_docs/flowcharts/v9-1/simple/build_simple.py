import subprocess,os
PAN='file:///mnt/project-files/flowcharts-v8/source/panels/'
OUT='/home/user/simple/out'; os.makedirs(OUT,exist_ok=True)
CSS='''*{box-sizing:border-box}body{margin:0;width:1600px;height:900px;background:#fff;font-family:"Noto Sans CJK TC","WenQuanYi Zen Hei",sans-serif;position:relative;overflow:hidden}
.t{position:absolute;left:40px;top:24px;font-size:34px;font-weight:bold;border:3px solid #000;padding:6px 18px}
.pg{position:absolute;right:40px;top:30px;font-size:20px;color:#888}
.role{position:absolute;background:#c9d0dd;border:2px solid #8a94a8;font-size:20px;text-align:center;display:flex;align-items:center;justify-content:center;line-height:1.3}
.cmd{position:absolute;background:#fff;border:3px solid #000;font-size:20px;font-weight:bold;text-align:center;display:flex;align-items:center;justify-content:center;line-height:1.3}
.sys{position:absolute;background:#8c9199;color:#fff;font-size:20px;text-align:center;display:flex;align-items:center;justify-content:center;line-height:1.3}
.pend{background:#fffbe9!important;color:#444!important;border:3px dashed #666!important}
.red{background:#fde8e8!important;color:#b02a2a!important;border:3px solid #d94b4b!important}
.ar{position:absolute;font-size:30px;color:#000;line-height:1}
.har{position:absolute;font-size:44px;color:#777;line-height:1}
.lab{position:absolute;font-size:17px;font-weight:bold;color:#555}
.cap{position:absolute;font-size:15px;color:#333;text-align:center;line-height:1.3}
.big{position:absolute;width:300px;height:169px;border:3px solid #222;border-radius:6px;overflow:hidden;background:#fff}
.big>div{position:absolute;left:0;top:0;width:600px;height:338px;transform:scale(.5);transform-origin:0 0;background-size:cover}
.ph{position:absolute;width:112px;height:196px;background:#111;border:3px solid #333;border-radius:12px;overflow:hidden;color:#fff;text-align:center}
.ph .h{height:22px;font-size:12px;line-height:22px;font-weight:bold}
.ph .b{margin:5px 6px;border-radius:6px;padding:4px 2px;font-size:13px;line-height:1.25}
.y{background:#f6d34a;color:#111}.g{background:#555;color:#ddd}.w{background:#fff;color:#111}.n{background:#3d9a4f;color:#fff}.d{border:2px dashed #aaa;color:#ccc}
.chip{position:absolute;border-radius:16px;padding:4px 14px;font-size:24px;white-space:nowrap;background:#fff;border:3px solid #222;line-height:1.3}
.chip.task{background:#161616;color:#fff}.chip.y{background:#f6d34a;border-color:#b8941b;color:#111}.chip.grn{background:#3d9a4f;border-color:#3d9a4f;color:#fff}.chip.r{background:#fde8e8;border-color:#d94b4b;color:#b02a2a}.chip.p{border-style:dashed;border-color:#666;background:#fffbe9}.chip.b{border-color:#2f6fb5}.chip.o{border-color:#e8832a}
.slot{position:absolute;border-radius:10px;border:5px dashed;background:rgba(255,255,255,.88);font-size:26px;display:flex;align-items:center;justify-content:center;color:#777}
.slot.o{border-color:#e8832a}.slot.b{border-color:#2f6fb5}.slot.on{border-style:solid;background:#fff;color:#222;font-weight:bold}
.back{position:absolute;border-radius:8px;border-width:5px;border-style:solid}
.bar1{position:absolute;left:150px;top:62px;width:300px;height:26px;border:4px solid #222;border-radius:14px;background:#fff}
.bar1 i{position:absolute;left:3px;top:3px;height:14px;border-radius:8px;background:#f6d34a}
.foot{position:absolute;left:40px;bottom:14px;font-size:16px;color:#777}
'''
def big(x,y,bg,ov): return f'<div class="big" style="left:{x}px;top:{y}px"><div style="background-image:url({PAN}{bg}.png)">{ov}</div></div>'
def ph(x,y,who,rows):
    col='#2f6fb5' if who=='訪客' else '#e8832a'
    s=f'<div class="ph" style="left:{x}px;top:{y}px"><div class="h" style="background:{col}">{who}</div>'
    for c,t in rows: s+=f'<div class="b {c}">{t}</div>'
    return s+'</div>'
def chip(t,x,y,c=''): return f'<div class="chip {c}" style="left:{x}px;top:{y}px">{t}</div>'
def slot(x,w_,side,t='',on=False): return f'<div class="slot {side} {"on" if on else ""}" style="left:{x}px;top:70px;width:{w_}px;height:140px">{t}</div>'
def back(x,side): 
    c='#e8832a' if side=='o' else '#2f6fb5'
    return f'<div class="back" style="left:{x}px;top:80px;width:110px;height:120px;border-color:{c};background:repeating-linear-gradient(45deg,#fff,#fff 8px,{c}44 8px,{c}44 16px)"></div>'
def face(x,side,t):
    c='#e8832a' if side=='o' else '#2f6fb5'
    return f'<div class="back" style="left:{x}px;top:80px;width:110px;height:120px;border-color:{c};background:#fff;display:flex;align-items:center;justify-content:center;font-size:30px;font-weight:bold">{t}</div>'
LIT='<div style="position:absolute;left:130px;top:62px;width:340px;height:156px;border:8px solid #3d9a4f;border-radius:12px"></div>'
BAR=lambda w:f'<div class="bar1"><i style="width:{w}px"></i></div><div class="chip" style="left:30px;top:56px;font-size:20px;padding:2px 8px">距離</div>'
MARK='<div style="position:absolute;left:470px;top:118px;font-size:46px;line-height:1;color:#f6d34a;text-shadow:0 0 3px #222,0 0 3px #222,0 0 3px #222">▼</div>'+chip('會合點',420,80,'y')
def group(x,y,lab,bg,ov,a,b_,cap=''):
    s=f'<div class="lab" style="left:{x}px;top:{y-26}px">{lab}</div>'
    s+=big(x,y,bg,ov)+ph(x+308,y-10,'訪客',a)+ph(x+308+120,y-10,'在地人',b_)
    s+=f'<div class="cap" style="left:{x}px;top:{y+178}px;width:300px">大螢幕</div><div class="cap" style="left:{x+308}px;top:{y+194}px;width:112px">訪客手機</div><div class="cap" style="left:{x+428}px;top:{y+194}px;width:112px">在地人手機</div>'
    return s
def row(y,role,cmd,sysm,before,after,sysc='',cmdc=''):
    s=f'<div class="role" style="left:40px;top:{y}px;width:200px;height:70px">{role}</div><div class="ar" style="left:248px;top:{y+20}px">➜</div>'
    s+=f'<div class="cmd" style="left:290px;top:{y}px;width:360px;height:70px">{cmd}</div><div class="ar" style="left:658px;top:{y+20}px">➜</div>'
    s+=f'<div class="sys {sysc}" style="left:700px;top:{y}px;width:560px;height:70px">{sysm}</div>'
    yy=y+120
    s+=group(40,yy,'前',*before)+'<div class="har" style="left:600px;top:%dpx">⇨</div>'%(yy+60)+group(670,yy,'後',*after)
    return s
def page(n,title,body,name):
    h=f'<!doctype html><meta charset=utf-8><style>{CSS}</style><body><div class="t">{title}</div><div class="pg">{n}/3</div>{body}<div class="foot">灰＝系統　黑框＝按下去的動作　白＝使用者看到的畫面　黃＝可按　綠＝完成　紅＝失敗備案　虛線＝待定　（秒數、字樣都是舉例）</div></body>'
    p=f'{OUT}/{name}.html';open(p,'w').write(h)
    subprocess.run(['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--hide-scrollbars','--window-size=1600,900','--virtual-time-budget=2500',f'--screenshot={OUT}/{name}.png',f'file://{p}'],capture_output=True)
T=chip('08:19',20,12)
# ---------- page 1
b1_before=('a_idle',T+slot(130,150,'o','空半格')+slot(300,150,'b','空半格'),[('g','等對方放牌'),('w','手牌 3 張')],[('w','手牌 3 張'),('y','放進我的半格')])
b1_after=('a_place',T+back(160,'o')+slot(300,150,'b','空半格'),[('d','對方已放<br>（只看到牌背）'),('y','放進我的半格')],[('g','牌背朝上<br>等訪客放')])
b1=row(110,'在地人','按「放進我的半格」','牌背朝上放進自己那半格；對方只看到「已放」',b1_before,b1_after)
b2_before=b1_after
b2_after=('a_walk',chip('08:24',20,12)+face(160,'o','咖啡')+face(310,'b','機車')+LIT,[('n','兩張翻開'),('y','要走到一起！')],[('n','兩張翻開'),('y','要走到一起！')])
b1+=row(500,'訪客','按「放進我的半格」','兩張牌並排翻開、亮框，接著出現「要走到一起」',b2_before,b2_after)
page(1,'① 放牌：兩邊都放，格才亮',b1,'1-放牌')
# ---------- page 2
goal_ph=[('y','<b>要走到一起！</b><br>在咖啡亭前碰面'),('g','距離：遠')]
p2a_before=b2_after
p2a_after=('a_idle',chip('08:24',20,12)+chip('要走到一起！',150,12,'task')+BAR(280)+MARK+chip('10 秒後開始',200,282,'y'),goal_ph,goal_ph)
r1=row(110,'兩位組員','（自動）翻牌後進入','開演前先顯示目標：會合點、距離條、「走到一起」',p2a_before,p2a_after)
near=[('y','快到了！<br>剩 4 秒'),('g','距離：近')]
p2b_before=('a_walk',chip('08:24',20,12)+chip('剩 4 秒',480,12,'task')+BAR(90)+MARK,near,near)
p2b_after=('a_meet',chip('08:29',20,12)+chip('10 秒到：定格',200,12,'grn'),[('n','定格！')],[('n','定格！')])
r1+=row(500,'兩位組員','站在鏡頭前，走向會合點（10 秒）','兩個化身同框走進場景；距離條縮短；10 秒到自動定格',p2b_before,p2b_after)
page(2,'② 同框演 10 秒：先知道要會合',r1,'2-同框10秒')
# ---------- page 3
hold=[('n','定格！貼進早晨'),('w','帶著：咖啡'),('d','中午：多一張牌')]
poster=''.join(f'<div style="position:absolute;left:{40+i*130}px;top:70px;width:116px;height:110px;border:5px {"solid #3d9a4f" if i==0 else "dashed #aaa"};border-radius:8px;background:{"#f6e6b8" if i==0 else "#eee"};font-size:20px;text-align:center;padding-top:60px">{n}</div>' for i,n in enumerate(['早晨','中午','傍晚','半夜']))
p3a_before=('a_meet',chip('08:29',20,12)+chip('10 秒到：定格',200,12,'grn')+chip('手停在咖啡旁',400,100,'p'),[('n','定格！')],[('n','定格！')])
p3a_after=('empty',chip('會合了，早晨完成',150,10,'grn')+poster+chip('帶著：咖啡',30,236,'b')+chip('中午的牌：多一張',270,236,'p'),hold,hold)
r3=row(110,'系統（10 秒到）','（自動，不用按）','貼進海報；畫面下方「帶著：咖啡」；下一段牌堆多一張',p3a_before,p3a_after)
nh=[('n','定格！貼進早晨'),('w','這次沒帶東西'),('g','中午：照常')]
p3b_before=('a_meet',chip('08:29',20,12)+chip('10 秒到：定格',200,12,'grn')+chip('判斷不到「帶著」',180,282,'r'),[('n','定格！')],[('n','定格！')])
p3b_after=('empty',chip('會合了，早晨完成',150,10,'grn')+poster+chip('這次沒有帶著',30,236,'p')+chip('中午：照常',330,236,'b'),nh,nh)
r3+=row(500,'系統（備案）','判斷不到「帶著」','不給標籤；只看有沒有會合；下一段照常',p3b_before,p3b_after,sysc='red')
page(3,'③ 定格貼海報、帶著進下一段',r3,'3-帶著')
