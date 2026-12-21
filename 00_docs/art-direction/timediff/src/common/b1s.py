import sys; sys.path.insert(0,'/tmp/td3/src')
from sil import *
ver=sys.argv[1]
LY=0.85
SX=560; FEET=888; SC=2.15
wave=pose([-146,-166],[146,166]); wave_a=pose([-146,-166],[146,166])
sil=sil_of('khh',kc,wave); sil=shift_mask(sil,SX-800,FEET-640,SC)
def inset_img(city_tag='e',avatar_on=True, other='A'):
    # 窗內：對方街景（縮小的人偶讓背景看得見）
    ax=800+SX
    base=light_wash(make_base())
    avs=[('A','ams',ac,wave_a,(ax,640),270)] if avatar_on else []
    cvA,*_=render2([],[],avs,(1.45,LY),(-1.0,LY),seam=None,chips=False,base=base)
    ins=Image.new('RGB',(W,H),(0,0,0)); ins.paste(cvA.crop((800,0,1600,900)).transform((800,900),Image.AFFINE,(1,0,0,0,1,0),resample=Image.BICUBIC),(0,0)); return ins
def frame(level,name,inset):
    base=light_wash(make_base()); cv=Image.new('RGB',(W,H)); cv.paste(base.crop((0,0,800,900)),(0,0))
    cv=window_cut(cv,inset,sil,fill_level=level)
    lay,pos,mask=avatar(cv,'khh',kc,wave,(150,700),UN)
    s=clip_half(ground_shadow(mask,700,1.45,LY),0,800); cv=apply_shadow(cv,s,(84,40,66),0.8,seed=1)
    paste_avatar(cv,lay,pos)
    out=cv.crop((0,0,800,900)); out.save(f'/tmp/td3/ver/{name}.png'); return out
if __name__=='__main__':
    ins=inset_img()
    for i,l in enumerate((0.0,0.5,1.0)): frame(l,f'B1_f{i+1}_{ver}',ins)
