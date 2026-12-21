import sys; sys.path.insert(0,'/tmp/td3/src')
import sk, ink
from sk import *
from ink import noise, halftone
_N={}
def fib(h,w):
    if 'f' not in _N: _N['f']=noise(h,w,3,6)*0.18+noise(h,w,4,60)*0.12
    return _N['f']
_G={}
def grid(h,w):
    if 'g' not in _G: _G['g']=np.mgrid[0:h,0:w].astype(np.float32)
    return _G['g']
def halo(s,r=34):
    return np.asarray(s.filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(r)),np.float32)/255
def comp_ink(f=1.3,p=1.0,cell=10,reg=(5,-4),op=0.72):
    sK=Image.new('L',sk.base.size,0); sA=Image.new('L',sk.base.size,0)
    LK=(LKX*f,LY); LA=(-LAX*f,LY)
    for side,o,by in sk.items:
        s=ground_shadow(o.mask,by,*(LK if side=='K' else LA))
        if side=='K': sK=ImageChops.lighter(sK,s)
        else: sA=ImageChops.lighter(sA,s)
    for side,lay,pos,mask,by in sk.avs:
        s=ground_shadow(mask,by,*(LK if side=='K' else LA))
        if side=='K': sK=ImageChops.lighter(sK,s)
        else: sA=ImageChops.lighter(sA,s)
    a=np.asarray(sk.base,np.float32); h,w=a.shape[:2]; yy,xx=grid(h,w)
    fb=fib(h,w)
    dK=np.clip(halo(sK)*2.2*p*(1.0-fb),0,1); dA=np.clip(halo(sA)*2.2*p*(1.0-fb),0,1)
    cK=halftone(dK,xx,yy,15,cell); cA=halftone(dA,xx,yy,75,cell,off=reg)
    inkK=np.array([252,132,52],np.float32)/255; inkA=np.array([46,112,214],np.float32)/255
    out=a*(1-cK[...,None]*op*(1-inkK))*(1-cA[...,None]*op*(1-inkA))
    cv=Image.fromarray(np.clip(out,0,255).astype(np.uint8))
    cv=apply_shadow(cv,sK,(80,38,62),0.7,seed=1); cv=apply_shadow(cv,sA,(34,52,100),0.7,seed=2)
    cv=rim_of(sK,cv,amt=0.16); cv=rim_of(sA,cv,amt=0.16)
    order=[(by,'o',(fn,x,by,s)) for (side,fn,x,by,s) in OBJS]+[(by,'a',(lay,pos)) for (side,lay,pos,mask,by) in sk.avs]
    order.sort(key=lambda t:t[0])
    for by,kind,d in order:
        if kind=='o': d[0](cv,d[1],d[2],d[3])
        else: paste_avatar(cv,d[0],d[1])
    return cv
if __name__=='__main__':
    import time; t=time.time(); cv=comp_ink(); print(time.time()-t)
    cv.save('/tmp/td3/ver/E_ink2.png'); cv.crop((200,225,1400,900)).save('/tmp/td3/ver/E_ink2_mid.png')
