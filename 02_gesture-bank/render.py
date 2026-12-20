import sys; sys.path.insert(0,'/home/user/work')
import math, json, numpy as np
from PIL import Image, ImageDraw, ImageFont
import bank
F=lambda s: ImageFont.truetype('/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc',s)
BONES=[('shL','elL'),('elL','wrL'),('shR','elR'),('elR','wrR'),('hipL','knL'),('knL','anL'),('hipR','knR'),('knR','anR')]
ST={'KHH':dict(bg=(11,16,48),torso=(18,199,181),arm=(255,61,154),leg=(255,138,61),skin=(255,217,184),hair=(255,61,154),line=None,prop=(255,225,77)),
    'AMS':dict(bg=(243,233,210),torso=(242,140,40),arm=(181,65,45),leg=(47,95,168),skin=(247,210,176),hair=(47,95,168),line=(43,43,43),prop=(60,60,60)),
    'N':dict(bg=(30,32,38),torso=(120,125,140),arm=(230,230,230),leg=(170,175,190),skin=(230,230,230),hair=(230,230,230),line=None,prop=(255,225,77))}
def D(a,l): r=math.radians(a); return np.array([math.sin(r)*l,math.cos(r)*l])
def ext(a,b,k): return b+(b-a)*k
def draw_frame(dr,j,ox,oy,s,style,prop=None):
    st=ST[style]; P=lambda p:(ox+p[0]*s,oy+p[1]*s)
    ln=st['line']
    def limb(a,b,w,col):
        if ln: dr.line([P(j[a]),P(j[b])],fill=ln,width=int(w*s/300)+5)
        dr.line([P(j[a]),P(j[b])],fill=col,width=max(2,int(w*s/300)))
    dr.polygon([P(j[k]) for k in ('shL','shR','hipR','hipL')],fill=st['torso'],outline=ln)
    for a,b in (('hipL','knL'),('knL','anL'),('hipR','knR'),('knR','anR')): limb(a,b,25,st['leg'])
    for a,b in (('shL','elL'),('elL','wrL'),('shR','elR'),('elR','wrR')): limb(a,b,21,st['arm'])
    for k in ('wrL','wrR'):
        x,y=P(j[k]); r=0.03*s; dr.ellipse([x-r,y-r,x+r,y+r],fill=(255,255,255),outline=ln)
    x,y=P(j['head']); r=0.075*s; dr.ellipse([x-r,y-r,x+r,y+r],fill=st['skin'],outline=ln)
    dr.pieslice([x-r*1.1,y-r*1.15,x+r*1.1,y+r*1.05],180,360,fill=st['hair'])
    if prop: prop(dr,j,P,s,st)
def pr_umb(dr,j,P,s,st):
    w=np.array(P(j['wrR'])); dr.line([tuple(w),tuple(w-[0,0.22*s])],fill=st['prop'],width=3)
    c=w-[0,0.22*s]; dr.pieslice([c[0]-0.26*s,c[1]-0.16*s,c[0]+0.26*s,c[1]+0.16*s],180,360,fill=(240,90,90) if st['line'] is None else (230,160,40),outline=st['line'])
def pr_fan(dr,j,P,s,st):
    x,y=P(j['wrR']); r=.07*s; dr.ellipse([x-r,y-r*1.5,x+r,y-r*.2],fill=st['prop'])
def pr_bowl(dr,j,P,s,st):
    x,y=P(j['wrL']); r=.06*s; dr.pieslice([x-r,y-r,x+r,y+r],0,180,fill=(250,250,250),outline=st['line'])
    a=np.array(P(j['wrR'])); b=np.array(P(j['elR'])); u=(a-b)/np.linalg.norm(a-b)
    for o in (-3,3): dr.line([tuple(a+[o,0]),tuple(a+u*0.16*s+[o,0])],fill=st['prop'],width=3)
def pr_kf(dr,j,P,s,st):
    a=np.array(P(j['wrR'])); dr.line([tuple(a),tuple(a+[0.1*s,0.02*s])],fill=(210,210,220),width=5); dr.line([tuple(a),tuple(a+[0.1*s,0.02*s])],fill=st['line'] or (255,255,255),width=2)
    b=np.array(P(j['wrL'])); dr.line([tuple(b),tuple(b-[0.1*s,-0.02*s])],fill=(210,210,220),width=4)
def pr_paddle(dr,j,P,s,st):
    a=np.array(P(j['wrL']));b=np.array(P(j['wrR'])); dr.line([tuple(a+(a-b)*.45),tuple(b+(b-a)*.45)],fill=st['prop'],width=4)
def pr_cup(dr,j,P,s,st):
    x,y=P(j['wrR']); w=.04*s; dr.polygon([(x-w,y-w*1.8),(x+w,y-w*1.8),(x+w*.7,y+w*.4),(x-w*.7,y+w*.4)],fill=(250,250,250),outline=st['line'])
def pr_cups(dr,j,P,s,st):
    for k in ('wrL','wrR'):
        x,y=P(j[k]); w=.04*s; dr.rectangle([x-w,y-w*2,x+w,y+w*.2],fill=(250,250,250),outline=st['line'])
def pr_racket(dr,j,P,s,st):
    a=np.array(P(j['wrR']));b=np.array(P(j['elR']));u=(a-b)/np.linalg.norm(a-b); c=a+u*0.2*s; dr.line([tuple(a),tuple(c)],fill=st['prop'],width=3); dr.ellipse([c[0]-.05*s,c[1]-.07*s,c[0]+.05*s,c[1]+.07*s],outline=st['prop'],width=3)
def pr_phone(dr,j,P,s,st):
    a=np.array(P(j['wrL']));b=np.array(P(j['wrR'])); m=(a+b)/2; dr.rectangle([m[0]-.03*s,m[1]-.05*s,m[0]+.03*s,m[1]+.05*s],fill=(60,60,70),outline=(255,255,255))
def pr_rod(dr,j,P,s,st):
    a=np.array(P(j['wrR']));b=np.array(P(j['elR']));u=(a-b)/np.linalg.norm(a-b); dr.line([tuple(a),tuple(a+u*.3*s)],fill=st['prop'],width=3)
def pr_ball(dr,j,P,s,st):
    a=np.array(P(j['wrL']));b=np.array(P(j['wrR'])); m=(a+b)/2+[0,-.05*s]; dr.ellipse([m[0]-.05*s,m[1]-.05*s,m[0]+.05*s,m[1]+.05*s],fill=(240,140,40))
def pr_box(dr,j,P,s,st):
    a=np.array(P(j['wrL']));b=np.array(P(j['wrR'])); m=(a+b)/2; dr.rectangle([m[0]-.09*s,m[1]-.05*s,m[0]+.09*s,m[1]+.09*s],fill=(190,150,100),outline=(90,60,30))
def pr_cold(dr,j,P,s,st):
    x,y=P(j['head']); 
    for dx in (-1,1):
        for k in range(2): dr.line([(x+dx*(.11+k*.03)*s,y-.04*s),(x+dx*(.11+k*.03)*s+dx*4,y+.04*s)],fill=(90,170,255),width=2)
def pr_hood(dr,j,P,s,st):
    x,y=P(j['head']); r=.105*s; dr.pieslice([x-r*1.15,y-r*1.2,x+r*1.15,y+r*1.0],160,380,fill=(235,200,40),outline=st['line'])
    for k in range(4): dr.line([(x-.22*s+k*.14*s,y-.28*s),(x-.24*s+k*.14*s,y-.2*s)],fill=(90,160,255),width=2)
PROP={'hood':pr_hood,'umb':pr_umb,'hot':pr_fan,'chop':pr_bowl,'knife':pr_kf,'dragon':pr_paddle,'canoe':pr_paddle,'toastH':pr_cup,'toastL':pr_cup,'shake':pr_cups,'smash':pr_racket,'photo':pr_phone,'fish':pr_rod,'shoot':pr_ball,'carry':pr_box,'cold':pr_cold}
def cell(key,style,u,w=150,h=230,props=True):
    im=Image.new('RGB',(w,h),ST[style]['bg']); dr=ImageDraw.Draw(im)
    name,T,f=bank.M[key]; j=f(u*T)
    draw_frame(dr,j,w/2,h*0.42,150,style,PROP.get(key) if props else None); return im
def row(key,style,label,sub=None,n=5,props=True,w=150,h=230,lab=190):
    im=Image.new('RGB',(lab+n*w,h),ST[style]['bg']); dr=ImageDraw.Draw(im)
    col=(255,255,255) if style!='AMS' else (30,30,30)
    dr.text((10,h/2-40),label,font=F(20),fill=col)
    if sub: dr.text((10,h/2-5),sub,font=F(14),fill=col)
    for i in range(n): im.paste(cell(key,style,i/n,w,h,props),(lab+i*w,0))
    return im
def stack(ims,gap=4,bg=(255,255,255)):
    W=max(i.width for i in ims);H=sum(i.height for i in ims)+gap*(len(ims)-1); o=Image.new('RGB',(W,H),bg);y=0
    for i in ims: o.paste(i,(0,y)); y+=i.height+gap
    return o
def title(text,w):
    im=Image.new('RGB',(w,44),(250,250,250)); ImageDraw.Draw(im).text((10,8),text,font=F(22),fill=(20,20,20)); return im
OUT='/mnt/project-files/gesture-bank/images/'
STY={'hot':'KHH','cold':'AMS','chop':'KHH','knife':'AMS','umb':'KHH','hood':'AMS','dragon':'KHH','canoe':'AMS','toastH':'KHH','toastL':'AMS'}
def pairs(qs,fn,ttl):
    ims=[title(ttl,190+750)]
    for q,(c,a,b,sa,sb) in qs.items():
        ims.append(row(a,'KHH',f'{c}','高雄：'+sa)); ims.append(row(b,'AMS','','阿姆斯特丹：'+sb))
    stack(ims).save(OUT+fn)
Q1={'天氣':('受不了這天氣','hot','cold','扇風擦汗','抱臂搓暖'),'吃飯':('吃飯','chop','knife','筷子扒飯','刀叉切食'),'下雨':('下雨了','umb','hood','撐傘走路','拉起雨衣帽')}
Q2={'划船':('划船','dragon','canoe','龍舟齊划','獨木舟交替划'),'乾杯':('乾杯','toastH','toastL','杯子高舉','胸前輕碰')}
pairs(Q1,'bank_A1_weather_meal_rain.png','A 類：同一題，兩城比法不同（天氣、吃飯、下雨）　每列 5 格＝一個動作循環')
pairs(Q2,'bank_A2_boat_toast.png','A 類：同一題，兩城比法不同（划船、乾杯）')
ims=[title('B 類（各城特色題）與通用題　每列 5 格＝一個動作循環',190+750)]
for k,l,s,sub in [('skate','溜冰','AMS','阿姆斯特丹特色'),('shake','搖手搖飲','KHH','高雄特色'),('smash','打羽球','KHH','高雄特色'),('fish','釣魚拋竿','KHH','備用'),('shoot','投籃','N','通用干擾卡'),('swim','自由式游泳','N','通用干擾卡'),('photo','拍照','N','通用干擾卡'),('wave','揮手打招呼','N','通用干擾卡'),('carry','搬箱子','N','通用干擾卡')]:
    ims.append(row(k,s,l,sub))
stack(ims).save(OUT+'bank_B_city_and_generic.png')
ims=[title('被刪掉的對照：正面鏡頭的騎機車／騎單車（原型動作，只有兩手與膝蓋在動）',190+750),row('moto','KHH','騎機車','不加道具',props=False),row('bike','AMS','騎單車','不加道具',props=False)]
stack(ims).save(OUT+'bank_C_cut_riding.png')
# 距離矩陣
r=json.load(open('/home/user/work/res.json')); K=r['keys']; Dm=np.array(r['D']); n=len(K)
cs=34; L=170; im=Image.new('RGB',(L+n*cs+10,L+n*cs+50),(255,255,255)); dr=ImageDraw.Draw(im)
dr.text((8,6),'動作之間的骨架差異（越紅＝越像、越容易被混淆；數字×100）',font=F(16),fill=(0,0,0))
for i,a in enumerate(K):
    dr.text((4,L+i*cs+8+30),bank.M[a][0][:11],font=F(12),fill=(0,0,0))
    t=Image.new('RGBA',(120,20),(255,255,255,0)); ImageDraw.Draw(t).text((0,0),bank.M[a][0][:11],font=F(12),fill=(0,0,0)); t=t.rotate(90,expand=True); im.paste(t,(L+i*cs+8,30),t)
    for j in range(n):
        v=Dm[i][j]; 
        if i==j: col=(235,235,235)
        else:
            q=min(1,max(0,(v-0.02)/0.16)); col=(int(235-0*q),int(80+155*q),int(70+150*q)) if v<0.045 else (int(255-110*q),int(235-20*q),int(210-10*q)) 
            if v<0.045: col=(235,90,80)
            elif v<0.07: col=(250,170,90)
            elif v<0.1: col=(250,230,150)
            else: col=(190,230,190)
        dr.rectangle([L+j*cs,L+i*cs+30,L+(j+1)*cs-1,L+(i+1)*cs+29],fill=col)
        if i!=j: dr.text((L+j*cs+5,L+i*cs+38),str(int(round(v*100))),font=F(11),fill=(0,0,0))
im.save(OUT+'bank_D_confusion_matrix.png')
# 選項卡示範：每題中間格＋三張干擾卡
pk=json.load(open('/home/user/work/picks.json'))
CONC={'受不了這天氣':('hot','KHH'),'吃飯':('chop','KHH'),'下雨了':('umb','KHH'),'划船':('dragon','KHH'),'乾杯':('toastH','KHH'),'搖手搖飲':('shake','KHH'),'溜冰':('skate','AMS'),'打羽球':('smash','KHH'),'投籃':('shoot','N'),'游泳':('swim','N'),'拍照':('photo','N'),'揮手打招呼':('wave','N'),'搬箱子':('carry','N'),'釣魚':('fish','KHH')}
cw,ch=170,250
rows=[title('選項卡的動作形狀（綠框＝正解；實際卡片由美術畫成情境插圖）',4*cw+190)]
for q,v in pk.items():
    im=Image.new('RGB',(190+4*cw,ch),(245,245,245)); dr=ImageDraw.Draw(im)
    dr.text((8,ch/2-30),f'題：{v["concept"]}',font=F(18),fill=(0,0,0)); dr.text((8,ch/2),f'最小差異 {int(v["score"]*100)}',font=F(14),fill=(90,90,90))
    for i,c in enumerate([v['concept']]+v['distractors']):
        key,sty=CONC[c]; ce=cell(key,sty,0.3,cw-8,ch-30); im.paste(ce,(190+i*cw+4,4)); 
        dr.rectangle([190+i*cw+4,4,190+i*cw+cw-5,ch-26],outline=(40,170,80) if i==0 else (150,150,150),width=4 if i==0 else 1)
        dr.text((190+i*cw+8,ch-24),c,font=F(16),fill=(0,0,0))
    rows.append(im)
stack(rows).save(OUT+'bank_E_option_cards.png')
