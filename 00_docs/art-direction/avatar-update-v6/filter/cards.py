import sys; sys.path.insert(0,'/tmp/w/src')
from styles import *
from PIL import ImageFont
R='/mnt/project-files/collage-style/avatar-kit/style-refs/'
F=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc',s)
def col(path,w): 
    im=load(R+path,w); return im, A6(im,None,clean=9,minfrac=0.006)
def rect_mask(size,box,amt=2.0):
    m=Image.new('L',size,0); ImageDraw.Draw(m).rectangle(box,fill=255); return wobble_mask(m,amt)
def tape(base,x,y,w=90,h=28,rot=-8):
    t=Image.new('RGBA',(w,h),(255,226,120,185)); d=ImageDraw.Draw(t)
    t=t.rotate(rot,expand=True,resample=Image.BICUBIC); base.paste(t,(x,y),t)
def card(frame,label,W=380,H=420,kind='a',seed=1):
    S=(W+60,H+60); base=Image.new('RGBA',S,(0,0,0,0)); 
    c=Image.new('RGB',S,(0,0,0)); 
    return None
def board(items,bg=(239,228,200),W=1500,H=560,out='x.png',title=None):
    b=Image.new('RGB',(W,H),bg); return b
