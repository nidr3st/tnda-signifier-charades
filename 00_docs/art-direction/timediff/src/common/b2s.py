import sys; sys.path.insert(0,'/tmp/td3/src')
from sil import *
LY=0.85
CHEER=pose([-146,-166],[146,166])
def world_half(city, avatar_pos=None, pose_=None, unit=330, base_tags=None):
    """回傳 1600x900 的完整畫面，其中 city 那半有（或沒有）該城人偶。"""
    base=light_wash(make_base())
    avs=[]
    if avatar_pos is not None:
        avs=[('K','khh',kc,pose_,avatar_pos,unit)] if city=='K' else [('A','ams',ac,pose_,avatar_pos,unit)]
    cv,*_=render2([],[],avs,(1.45,LY),(-1.0,LY),seam=None,chips=False,base=base)
    return cv
def host_pane(host, SX, FEET, SC, host_x, host_by, guest_x, guest_by, guest_in_window, level=1.0, name='x', stepout=True):
    off=0 if host=='K' else 800; goff=800 if host=='K' else 0
    guest='A' if host=='K' else 'K'
    # 窗內：客人世界（人偶只在還沒走出來時才在窗內）
    gx_in=SX   # 窗內人偶位置（pane 座標）
    gp=pose([-150,-170],[8,4]) if guest=='A' else pose([-8,-4],[150,170])
    gw=world_half(guest,(goff+gx_in,760) if guest_in_window else None,gp,360)
    inset=Image.new('RGB',(W,H),(0,0,0)); inset.paste(gw.crop((goff,0,goff+800,900)),(off,0))
    # 主人世界
    base=light_wash(make_base()); cv=base.copy()
    WV_K=pose([-8,-4],[150,170]); WV_A=pose([-150,-170],[8,4])
    sil=sil_of('khh' if host=='K' else 'ams',kc if host=='K' else ac,WV_K if host=='K' else WV_A)
    sil=shift_mask(sil,off+SX-800,FEET-640,SC)
    cv=window_cut(cv,inset,sil,fill_level=None if level>=1 else level)
    L=(1.45,LY) if host=='K' else (-1.0,LY)
    hj=WV_K if host=='K' else WV_A
    gj=WV_A if host=='K' else WV_K
    items=[]
    hl,hp,hm=avatar(cv,'khh' if host=='K' else 'ams',kc if host=='K' else ac,hj,(off+host_x,host_by),UN); items.append((host_by,hl,hp,hm,host))
    if stepout:
        gl,gp_,gm=avatar(cv,'ams' if host=='K' else 'khh',ac if host=='K' else kc,gj,(off+guest_x,guest_by),UN); items.append((guest_by,gl,gp_,gm,guest))
    plum=Image.new('L',cv.size,0); ind=Image.new('L',cv.size,0)
    for by,lay,pos,m,who in items:
        s=ground_shadow(m,by,*L); s=clip_half(s,off,off+800)
        if who=='K': plum=ImageChops.lighter(plum,s)
        else: ind=ImageChops.lighter(ind,s)
    cv=apply_shadow(cv,plum,(84,40,66),0.8,seed=1); cv=apply_shadow(cv,ind,(36,54,104),0.8,seed=2)
    for by,lay,pos,m,who in sorted(items,key=lambda t:t[0]): paste_avatar(cv,lay,pos)
    out=cv.crop((off,0,off+800,900)); out.save(f'/tmp/td3/ver/{name}.png'); return out
if __name__=='__main__':
    ver=sys.argv[1]
    # B1 三格（鋪陳）：窗外只有主人；窗由下往上被對方的世界填滿
    for i,l in enumerate((0.0,0.5,1.0)):
        host_pane('K',540,888,2.15,150,700,0,0,True,level=l,name=f'B1_f{i+1}_{ver}',stepout=False)
    # B2：回來的畫面（客人從影子窗走出來握手）
    host_pane('K',520,888,2.15,150,700,440,730,False,name=f'B2_K_{ver}')
    host_pane('A',290,888,2.15,650,700,360,730,False,name=f'B2_A_{ver}')
