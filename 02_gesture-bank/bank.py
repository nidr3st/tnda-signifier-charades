import numpy as np, json, math
S=lambda x: math.sin(x)
TAU=2*math.pi
def D(a,l): r=math.radians(a); return np.array([math.sin(r)*l, math.cos(r)*l])
def body(lean=0,bob=0,headx=0,dx=0,arms=None,legs=None):
    H=np.array([dx,bob]); neck=H+D(180+lean,0.30)
    perp=D(90+lean,1); sh=lambda s: neck+perp*0.12*s
    hip=lambda s: H+np.array([0.07*s,0])
    head=neck+np.array([headx,-0.12])
    def arm(s,a): p=sh(s); e=p+D(a[0],0.17); w=e+D(a[1],0.16); return p,e,w
    def leg(s,g):
        lf=g[2] if len(g)>2 else 0; h=hip(s); k=h+D(g[0],0.22*(1-0.35*lf)); n=k+D(g[1],0.22*(1-0.25*lf)); return h,k,n
    legs=legs or {'L':[-4,0,0],'R':[4,0,0]}
    L=arm(-1,arms['L']);R=arm(1,arms['R']);lL=leg(-1,legs['L']);lR=leg(1,legs['R'])
    return dict(head=head,neck=neck,shL=L[0],elL=L[1],wrL=L[2],shR=R[0],elR=R[1],wrR=R[2],hipL=lL[0],knL=lL[1],anL=lL[2],hipR=lR[0],knR=lR[1],anR=lR[2])
M={}  # key -> (name, period, f)
def reg(k,name,T,f): M[k]=(name,T,f)
# ---- 原型既有（正面失敗對照）
reg('moto','騎機車(原型)',1.6,lambda t:(lambda w:body(lean=5*S(w),arms={'L':[-62,-100+6*S(w*4)],'R':[62,100-6*S(w*4)]},legs={'L':[-22,-4,.2],'R':[22,4,.2]}))(TAU*t/1.6))
def bikef(t):
    w=TAU*t/1.2;a=(S(w)+1)/2;b=(S(w+math.pi)+1)/2
    return body(bob=.012*S(w*2),arms={'L':[-34,-12],'R':[34,12]},legs={'L':[-8-14*a,-2+12*a,a*1.7],'R':[8+14*b,2-12*b,b*1.7]})
reg('bike','騎單車(原型)',1.2,bikef)
# ---- 天氣
reg('hot','熱：扇風擦汗',1.5,lambda t:(lambda w:body(arms={'L':[-18,-8],'R':[105,195+32*S(w*4)]}))(TAU*t/1.5))
reg('cold','冷：抱臂搓暖',1.2,lambda t:(lambda w:body(bob=.008*S(w*8),lean=2*S(w*8),arms={'L':[-25,128+10*S(w*4)],'R':[25,-128-10*S(w*4)]}))(TAU*t/1.2))
# ---- 用餐
reg('chop','筷子扒飯',2.0,lambda t:(lambda w:body(lean=4+3*S(w),arms={'L':[-22,158],'R':[28,135+38*S(w)]}))(TAU*t/2.0))
reg('knife','刀叉切食',1.4,lambda t:(lambda w:body(lean=3,arms={'L':[-18,95],'R':[18+8*S(w),-95+14*S(w*2)]}))(TAU*t/1.4))
# ---- 下雨
reg('umb','撐傘走路',1.4,lambda t:(lambda w:body(lean=4*S(w),bob=.01*abs(S(w)),arms={'L':[-10+6*S(w),-6],'R':[150,172]},legs={'L':[-3,0,max(0,S(w))],'R':[3,0,max(0,-S(w))]}))(TAU*t/1.4))
reg('hood','拉雨衣帽騎車',1.6,lambda t:(lambda w:body(bob=.008*S(w*2),arms={'L':[-85,-160+14*S(w)],'R':[85,160-14*S(w)]}))(TAU*t/1.6))
# ---- 划船
reg('dragon','龍舟齊划',1.0,lambda t:(lambda u:body(lean=-10+16*u,arms={'L':[20+55*u,40+85*u],'R':[60+40*u,105+70*u]}))((S(TAU*t)+1)/2))
reg('canoe','獨木舟左右划',1.6,lambda t:(lambda w:body(lean=6*S(w),arms={'L':[-35-20*max(0,S(w)),-70-60*max(0,S(w))],'R':[35+20*max(0,-S(w)),70+60*max(0,-S(w))]}))(TAU*t/1.6))
# ---- 乾杯
reg('toastH','乾杯：杯舉高',1.6,lambda t:(lambda w:body(arms={'L':[-12,-6],'R':[112,192+8*S(w*3)]}))(TAU*t/1.6))
reg('toastL','Proost：胸前輕碰',1.6,lambda t:(lambda w:body(arms={'L':[-12,-6],'R':[22+6*S(w),-98+10*S(w)]}))(TAU*t/1.6))
# ---- 城市特色
reg('skate','溜冰擺臂',1.6,lambda t:(lambda w:body(lean=7*S(w),arms={'L':[-12+42*S(w),-2+30*S(w)],'R':[12+42*S(w),2+30*S(w)]},legs={'L':[-14*max(0,-S(w)),0,0],'R':[14*max(0,S(w)),0,0]}))(TAU*t/1.6))
reg('shake','搖手搖飲',0.8,lambda t:(lambda w:body(arms={'L':[-48,-160+16*S(w)],'R':[48,160-16*S(w)]}))(TAU*t/0.8))
reg('smash','羽球殺球',1.2,lambda t:(lambda u:body(lean=-6+14*u,arms={'L':[-150,-172],'R':[150-20*u,200-95*u]}))((S(TAU*t/1.2)+1)/2))
# ---- 通用干擾
reg('shoot','投籃',1.4,lambda t:(lambda w:(lambda u:body(bob=-.02*u,arms={'L':[-140-20*u,-170-5*u],'R':[140+20*u,170+5*u]}))((S(w)+1)/2))(TAU*t/1.4))
reg('swim','自由式游泳',1.4,lambda t:body(lean=0,arms={'L':[360*t/1.4+180,360*t/1.4+180],'R':[360*t/1.4,360*t/1.4]}))
reg('photo','拍照',1.8,lambda t:(lambda w:body(arms={'L':[-60,-148],'R':[60,148]}))(TAU*t/1.8))
reg('wave','揮手打招呼',1.2,lambda t:(lambda w:body(arms={'L':[-12,-6],'R':[100,185+25*S(w*3)]}))(TAU*t/1.2))
reg('carry','搬箱子',1.8,lambda t:(lambda w:body(lean=-6+2*S(w),arms={'L':[-12,115],'R':[12,-115]},legs={'L':[-4,0,max(0,S(w))*.5],'R':[4,0,max(0,-S(w))*.5]}))(TAU*t/1.8))
reg('fish','釣魚拋竿',2.0,lambda t:(lambda u:body(lean=-5+10*u,arms={'L':[-30,40],'R':[110-60*u,170-120*u]}))((S(TAU*t/2)+1)/2))
# --- 第二輪：把幅度太小的動作加大
reg('hot','熱：扇風擦汗',1.5,lambda t:(lambda w:body(lean=-3*S(w/2),arms={'L':[-18+30*max(0,S(w/2)),-8+170*max(0,S(w/2))],'R':[105,190+48*S(w*4)]}))(TAU*t/1.5))
reg('toastH','乾杯：杯子高舉',1.6,lambda t:(lambda u:body(bob=-.015*u,arms={'L':[-12,-6],'R':[60+55*u,110+85*u]}))((S(TAU*t/1.6)+1)/2))
reg('toastL','Proost：胸前輕碰',1.6,lambda t:(lambda u:body(arms={'L':[-12,-6],'R':[20+4*u,-95+30*u]}))((S(TAU*t/1.6)+1)/2))
reg('photo','拍照：舉手機到眼前',2.0,lambda t:(lambda u:body(lean=-3*u,arms={'L':[-25-30*u,-100-55*u],'R':[25+30*u,100+55*u]}))((S(TAU*t/2.0)+1)/2))
reg('wave','揮手打招呼',1.2,lambda t:(lambda w:body(arms={'L':[-12,-6],'R':[105,190+45*S(w*3)]}))(TAU*t/1.2))
reg('shake','搖手搖飲',0.8,lambda t:(lambda w:body(arms={'L':[-48,-165+30*S(w)],'R':[48,165-30*S(w)]}))(TAU*t/0.8))
# --- 第三輪：依自評修正（看圖後）
reg('knife','刀叉切食',1.4,lambda t:(lambda w:body(lean=3,arms={'L':[-30,62],'R':[30+8*S(w),-62+16*S(w*2)]}))(TAU*t/1.4))
reg('hood','拉雨衣帽',1.6,lambda t:(lambda u:body(bob=.006*S(TAU*t/.8),arms={'L':[-60-20*u,-150-20*u],'R':[60+20*u,150+20*u]}))((S(TAU*t/1.6)+1)/2))
reg('canoe','獨木舟左右划',1.6,lambda t:(lambda w:body(lean=8*S(w),arms={'L':[-30-25*max(0,S(w)),-60-55*max(0,S(w))],'R':[30+25*max(0,-S(w)),60+55*max(0,-S(w))]}))(TAU*t/1.6))
KEYS=list(M)
def sample(k,n=30,shift=0.0,scale=1.0,noise=0,rng=None):
    name,T,f=M[k]; fr=[]
    for i in range(n):
        t=(i/n+shift)*T; j=f(t); fr.append(j)
    return fr
ARMJ=['head','shL','elL','wrL','shR','elR','wrR','anL','anR','kn' ]
USE=['head','elL','wrL','elR','wrR','knL','knR','anL','anR']
def vec(fr): return np.array([[j[k] for k in USE] for j in fr])  # n x J x 2
def dist(a,b,n=30):
    A=vec(sample(a,n));B=vec(sample(b,n)); best=1e9
    for s in range(n):
        d=np.linalg.norm(A-np.roll(B,s,axis=0),axis=2).mean()
        best=min(best,d)
    return best
def energy(k):
    V=vec(sample(k)); arm=V[:,[1,2,3,4]].std(axis=0).sum(); leg=V[:,[5,6,7,8]].std(axis=0).sum(); return arm,leg,float(np.ptp(V[:,[2,4],1],axis=0).max())
