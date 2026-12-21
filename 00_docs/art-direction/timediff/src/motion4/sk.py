import sys,time,os; sys.path.insert(0,'/tmp/td3/src')
from layout import *
from PIL import ImageFont
def ss(x): x=np.clip(x,0,1); return x*x*(3-2*x)
def make_cont(k_mul=(1.06,0.93,0.80),a_mul=(0.90,0.97,1.08)):
    kb=grade(backdrop('khh'),mul=k_mul,add=(6,0,-6),sat=1.0); ab=grade(backdrop('ams'),mul=a_mul,add=(-4,2,8),sat=0.95)
    kl=Image.new('RGB',(1600,450)); kl.paste(kb,(0,0)); kl.paste(kb.transpose(Image.FLIP_LEFT_RIGHT),(800,0))
    al=Image.new('RGB',(1600,450)); al.paste(ab,(800,0)); al.paste(ab.transpose(Image.FLIP_LEFT_RIGHT),(0,0))
    x=np.arange(1600,dtype=np.float32)[None,:,None]
    w=ss((x-600)/400); hz=np.exp(-((x-800)/150)**2)*0.85
    fog=np.array([238,214,204],np.float32)
    K=np.asarray(kl,np.float32); A=np.asarray(al,np.float32)
    K=K*(1-hz)+fog*hz; A=A*(1-hz)+fog*hz
    sky=(K*(1-w)+A*w)
    def floor(city):
        cv=Image.new('RGB',(1600,900),(240,230,210)); 
        if city=='K':
            sheet(cv,[[(0,452),(1600,452),(1600,905),(0,905)]],'#ecbf93',elev=0,seed=101,shadow=0.0,pattern=terrazzo,mott=0.05)
            sheet(cv,[[(-10,436),(1610,436),(1610,468),(-10,468)]],'#fbf0d8',elev=6,seed=103,shadow=0.8)
        else:
            sheet(cv,[[(0,452),(1600,452),(1600,905),(0,905)]],'#b79384',elev=0,seed=102,shadow=0.0,pattern=herringbone,mott=0.04)
            sheet(cv,[[(0,436),(1600,436),(1600,468),(0,468)]],'#e6dccb',elev=6,seed=104,shadow=0.8)
        return np.asarray(cv,np.float32)
    FK=floor('K'); FA=floor('A')
    wf=ss((x-560)/480)
    fl=FK*(1-wf)+FA*wf
    out=fl.copy(); out[:450]=sky
    # 地平線上方到 y450 為天；450-468 路緣取地板層
    return Image.fromarray(np.clip(out,0,255).astype(np.uint8))
def light_wash_c(cv):
    cv=wash(cv,40,450,900,(255,196,120),0.30); cv=wash(cv,1560,450,800,(214,224,255),0.22); return cv
base=light_wash_c(make_cont())
tmp=base.copy(); items=[]
for side,fn,x,by,s in OBJS: items.append((side,fn(tmp,x,by,s),by))
avs=[]
for side,city,cfg,joints,foot,unit in AVS:
    lay,pos,mask=avatar(tmp,city,cfg,joints,foot,unit); avs.append((side,lay,pos,mask,foot[1]))
def pools(cv,p,KC=(255,206,140),AC=(140,180,250)):
    a=np.asarray(cv,np.float32); h,w=a.shape[:2]
    yy,xx=np.mgrid[0:h,0:w].astype(np.float32)
    def m(cx): return np.clip(1-(((xx-cx)/330)**2+((yy-790)/130)**2),0,1)**0.8
    mK=m(660)[...,None]; mA=m(940)[...,None]
    kc_=np.array(KC,np.float32); ac_=np.array(AC,np.float32)
    a=a+(kc_-a)*mK*0.42*p; a=a+(ac_-a)*mA*0.42*p
    lm=np.sqrt(mK*mA)
    wg=np.clip((xx[...,None]-640)/320,0,1)
    grad=np.clip((kc_*(1-wg)+ac_*wg)*1.1,0,255)
    a=a*(1-lm*0.75*p)+grad*lm*0.75*p
    return Image.fromarray(np.clip(a,0,255).astype(np.uint8))
def comp(f=1.3,pool=1.0):
    sK=Image.new('L',base.size,0); sA=Image.new('L',base.size,0)
    LK=(LKX*f,LY); LA=(-LAX*f,LY)
    for side,o,by in items:
        s=ground_shadow(o.mask,by,*(LK if side=='K' else LA))
        if side=='K': sK=ImageChops.lighter(sK,s)
        else: sA=ImageChops.lighter(sA,s)
    for side,lay,pos,mask,by in avs:
        s=ground_shadow(mask,by,*(LK if side=='K' else LA))
        if side=='K': sK=ImageChops.lighter(sK,s)
        else: sA=ImageChops.lighter(sA,s)
    cv=pools(base.copy(),pool)
    cv=apply_shadow(cv,sK,(80,38,62),0.82,seed=1); cv=apply_shadow(cv,sA,(34,52,100),0.82,seed=2)
    cv=rim_of(sK,cv,amt=0.16); cv=rim_of(sA,cv,amt=0.16)
    order=[(by,'o',(fn,x,by,s)) for (side,fn,x,by,s) in OBJS]+[(by,'a',(lay,pos)) for (side,lay,pos,mask,by) in avs]
    order.sort(key=lambda t:t[0])
    for by,kind,d in order:
        if kind=='o': d[0](cv,d[1],d[2],d[3])
        else: paste_avatar(cv,d[0],d[1])
    return cv
if __name__=='__main__':
    cv=comp(); cv.save('/tmp/td3/ver/C_cont_full.png'); print(cv.size)
