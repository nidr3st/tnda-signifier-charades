import sys; sys.path.insert(0,'/tmp/td3/src')
import sk
from sk import *
_old=sk.pools
def noise(h,w,seed,sc=40):
    r=np.random.RandomState(seed); g=r.rand(h//sc+2,w//sc+2).astype(np.float32)
    return np.asarray(Image.fromarray((g*255).astype(np.uint8)).resize((w,h),Image.BICUBIC),np.float32)/255
def halftone(dens,xx,yy,ang,cell,off=(0,0)):
    th=np.deg2rad(ang); u=(xx-off[0])*np.cos(th)+(yy-off[1])*np.sin(th); v=-(xx-off[0])*np.sin(th)+(yy-off[1])*np.cos(th)
    patt=(np.cos(2*np.pi*u/cell)+np.cos(2*np.pi*v/cell))/4+0.5
    return np.clip((dens*1.25-patt)*5+0.5,0,1)   # 密度高→整片實色，邊緣是網點
def pools_ink(cv,p,KC=None,AC=None,cell=10,reg=(5,-4)):
    a=np.asarray(cv,np.float32); h,w=a.shape[:2]
    yy,xx=np.mgrid[0:h,0:w].astype(np.float32)
    def m(cx,rx=330,ry=135): return np.clip(1-(((xx-cx)/rx)**2+((yy-790)/ry)**2),0,1)**0.9
    fib=noise(h,w,3,6)*0.18+noise(h,w,4,60)*0.12
    dK=np.clip(m(660)*p*(0.95-fib),0,1); dA=np.clip(m(940)*p*(0.95-fib),0,1)
    cK=halftone(dK,xx,yy,15,cell); cA=halftone(dA,xx,yy,75,cell,off=reg)   # 套印微偏位
    inkK=np.array([252,132,52],np.float32)/255; inkA=np.array([46,112,214],np.float32)/255
    op=0.72
    mulK=1-cK[...,None]*op*(1-inkK); mulA=1-cA[...,None]*op*(1-inkA)
    out=a*mulK*mulA
    # 墨在紙上的微白邊（墨少處透紙）
    return Image.fromarray(np.clip(out,0,255).astype(np.uint8))
if __name__=='__main__':
    D='/mnt/project-files/proposal-v2/timediff-v3/motion4'; os.makedirs(D,exist_ok=True)
    old=sk.comp(1.3,1.0); old.save('/tmp/td3/ver/D_old.png')
    sk.pools=lambda cv,pp,KC=None,AC=None: pools_ink(cv,pp)
    new=sk.comp(1.3,1.0); new.save('/tmp/td3/ver/D_new.png')
