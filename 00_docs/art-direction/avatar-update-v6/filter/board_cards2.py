import sys; sys.path.insert(0,'/tmp/w'); sys.path.insert(0,'/tmp/w/src')
from cards import *
from PIL import ImageEnhance
fr={n:col(n,480 if n!='tuntex.jpg' else 360) for n in ['pier2.jpg','harbor.jpg','tuntex.jpg']}
def light(im):
    a=np.asarray(ImageEnhance.Color(im).enhance(1.6).convert('RGB'),dtype=np.float32)
    a=(np.round(a/255*7)/7*255)   # 8 階色階，保留形狀
    o=Image.fromarray(np.clip(a,0,255).astype(np.uint8)).filter(ImageFilter.MedianFilter(3))
    n=(rng.normal(0,4,(o.height,o.width,1))).astype(np.float32)
    return Image.fromarray(np.clip(np.asarray(o,dtype=np.float32)+n,0,255).astype(np.uint8))
LT={n:light(fr[n][0]) for n in fr}
BG=(239,228,200)
def put(base,piece,pos,rot=0,border=7,off=(4,7),amt=1.6):
    pad=30; P=Image.new('RGB',(piece.width+2*pad,piece.height+2*pad),BG); P.paste(piece,(pad,pad))
    M=Image.new('L',P.size,0); M.paste(255,(pad,pad,pad+piece.width,pad+piece.height)); M=wobble_mask(M,amt)
    if rot: P=P.rotate(rot,expand=True,resample=Image.BICUBIC,fillcolor=BG); M=M.rotate(rot,expand=True,resample=Image.BICUBIC)
    L=Image.new('RGB',base.size,BG); L.paste(P,pos); LM=Image.new('L',base.size,0); LM.paste(M,pos)
    stick(base,LM,L,border=border,off=off)
def card_a(frame,label,sub):
    W,H=420,470; c=Image.new('RGB',(W,H),PAPER); f=frame.resize((380,270)); c.paste(f,(20,20))
    d=ImageDraw.Draw(c); d.text((24,306),label,font=F(46),fill=(42,27,94)); d.text((26,372),sub,font=F(24),fill=(90,80,120))
    d.rectangle((24,420,396,426),fill=(255,138,61)); return c
def card_b(frame):
    W,H=420,420; c=Image.new('RGB',(W,H),PAPER); f=frame.resize((340,300)); c.paste(f,(40,40))
    d=ImageDraw.Draw(c)
    for x in range(10,W,30):
        for y in (10,H-10): d.ellipse((x-9,y-9,x+9,y+9),fill=BG)
    for y in range(10,H,30):
        for x in (10,W-10): d.ellipse((x-9,y-9,x+9,y+9),fill=BG)
    d.polygon([(190,170),(190,230),(245,200)],fill=PAPER)
    d.ellipse((250,355,340,405),outline=(214,40,40),width=4); d.text((258,367),'07:50',font=F(24),fill=(214,40,40))
    return c
def card_c(frames):
    W,H=1100,300; c=Image.new('RGB',(W,H),(42,27,94)); d=ImageDraw.Draw(c)
    for i,f in enumerate(frames): c.paste(f.resize((320,210)),(30+i*350,45))
    for x in range(10,W,40):
        for y in (12,H-28): d.rounded_rectangle((x,y,x+18,y+16),3,fill=BG)
    return c
b=Image.new('RGB',(1560,1000),BG); d=ImageDraw.Draw(b)
put(b,card_a(LT['pier2.jpg'],'07:50','組員拍的早晨'),(40,60),rot=-3)
put(b,card_b(LT['harbor.jpg']),(520,70),rot=2)
put(b,card_a(LT['tuntex.jpg'].resize((380,270)),'08:12','路口'),(1020,60),rot=3)
d.text((90,600),'抵達時用的完整拼貼化（底片條）',font=F(24),fill=(60,50,40))
put(b,card_c([fr['pier2.jpg'][1],fr['harbor.jpg'][1],fr['tuntex.jpg'][1]]),(80,640),rot=-1)
d.text((1250,610),'原片',font=F(26),fill=(60,50,40))
for i,n in enumerate(['pier2.jpg','harbor.jpg']): put(b,fr[n][0].resize((200,150)),(1220,650+i*160),rot=2-i*3,border=5)
tape(b,160,40); tape(b,640,45,rot=6); tape(b,1130,40)
b.save('/tmp/w/out/cards_v2.png')
