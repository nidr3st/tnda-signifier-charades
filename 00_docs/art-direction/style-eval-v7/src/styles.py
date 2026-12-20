import numpy as np
from PIL import Image, ImageFilter, ImageChops, ImageDraw
rng=np.random.default_rng(7)
PAPER=(246,240,226)
def load(p,w=640):
    im=Image.open(p).convert('RGB'); h=int(im.height*w/im.width); return im.resize((w,h),Image.LANCZOS)
def quant(im,k,smooth=5):
    s=im.filter(ImageFilter.MedianFilter(smooth))
    s=s.filter(ImageFilter.GaussianBlur(1.2))
    return s.quantize(k,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE)
def paper_noise(size,amt=6):
    n=rng.normal(0,amt,(size[1],size[0],1)); return n
def wobble_mask(m,amt=2.0):
    # torn edge: displace mask with low-freq noise then threshold
    m=m.convert('L'); a=np.asarray(m,dtype=np.float32)
    h,w=a.shape
    nz=rng.normal(0,1,(h//6+2,w//6+2)).astype(np.float32)
    nz=np.asarray(Image.fromarray(nz).resize((w,h),Image.BICUBIC))
    b=np.asarray(m.filter(ImageFilter.GaussianBlur(2)),dtype=np.float32)+nz*amt*14
    return Image.fromarray(((b>127)*255).astype(np.uint8))
def shadow(mask,off=(3,5),blur=5,op=0.38):
    s=Image.new('L',mask.size,0); s.paste(mask,off); s=s.filter(ImageFilter.GaussianBlur(blur)); return s.point(lambda v:int(v*op))
def stick(base,mask,color,border=4,off=(3,5)):
    """paste a paper piece (mask, solid/array color) with white edge + shadow"""
    big=mask.filter(ImageFilter.MaxFilter(border*2+1))
    sh=shadow(big,off)
    base.paste((0,0,0),(0,0),sh)
    base.paste(PAPER,(0,0),big)
    if isinstance(color,tuple): base.paste(color,(0,0),mask)
    else: base.paste(color,(0,0),mask)
    return base
def regions(q):
    pal=q.getpalette()[:3*len(set(q.getdata()))]; a=np.asarray(q); return pal,a
def A_collage(im,k=8,minarea=60):
    q=quant(im,k); a=np.asarray(q); pal=np.array(q.getpalette()[:3*k]).reshape(-1,3)
    # order layers dark->light by area (large background first)
    idx=list(range(k)); area=[(a==i).sum() for i in idx]; order=[i for _,i in sorted(zip(area,idx),reverse=True)]
    out=Image.new('RGB',im.size,PAPER)
    first=True
    for i in order:
        m=Image.fromarray(((a==i)*255).astype(np.uint8))
        m=m.filter(ImageFilter.MedianFilter(5))
        m=wobble_mask(m,0.6)
        col=tuple(int(c) for c in pal[i])
        # texture inside the piece
        tex=Image.fromarray(np.clip(np.array(col)[None,None,:]+paper_noise(im.size,5),0,255).astype(np.uint8))
        if first: out.paste(tex,(0,0),m.filter(ImageFilter.MaxFilter(5))); first=False
        else: stick(out,m,tex,border=3)
    return out
def B_papercut(im,levels=4,cols=((255,221,102),(244,143,66),(210,64,80),(62,40,90))):
    g=np.asarray(im.convert('L').filter(ImageFilter.GaussianBlur(2.5)),dtype=np.float32)
    # brightest at back, darkest in front (layered cut paper)
    th=np.percentile(g,np.linspace(0,100,levels+1)[1:-1][::-1])
    out=Image.new('RGB',im.size,cols[0]); 
    for L in range(1,levels):
        m=Image.fromarray(((g<th[L-1])*255).astype(np.uint8)).filter(ImageFilter.MedianFilter(7))
        m=wobble_mask(m,0.3)
        sh=shadow(m,(4,6),6,0.45); out.paste((0,0,0),(0,0),sh); out.paste(cols[L],(0,0),m)
    return out
def C_lowpoly(im,cell=22):
    w,h=im.size; a=np.asarray(im,dtype=np.float32)
    gx=np.arange(0,w+cell,cell); gy=np.arange(0,h+cell,cell)
    P=np.array([[ (x+rng.uniform(-.35,.35)*cell*(0<x<w), y+rng.uniform(-.35,.35)*cell*(0<y<h)) for x in gx] for y in gy])
    out=Image.new('RGB',im.size); d=ImageDraw.Draw(out)
    for j in range(len(gy)-1):
        for i in range(len(gx)-1):
            p=[P[j,i],P[j,i+1],P[j+1,i],P[j+1,i+1]]
            for tri in ((p[0],p[1],p[2]),(p[1],p[3],p[2])):
                cx=np.clip(int(sum(t[0] for t in tri)/3),0,w-1); cy=np.clip(int(sum(t[1] for t in tri)/3),0,h-1)
                col=tuple(int(v) for v in a[max(0,cy-3):cy+4,max(0,cx-3):cx+4].reshape(-1,3).mean(0))
                d.polygon([tuple(t) for t in tri],fill=col)
    return out
def D_halftone(im,cell=9,inks=((20,60,140),(235,60,120),(250,200,40))):
    # riso-like: 3 inks as CMY-ish, rotated dot screens on paper
    w,h=im.size; a=np.asarray(im.filter(ImageFilter.GaussianBlur(1)),dtype=np.float32)/255
    out=np.ones((h,w,3),np.float32)*np.array(PAPER)/255
    yy,xx=np.mgrid[0:h,0:w].astype(np.float32)
    chans=[1-a[...,0],1-a[...,1],1-a[...,2]]  # cyan, magenta, yellow amounts
    ink=[(0.10,0.55,0.85),(0.95,0.25,0.55),(1.0,0.85,0.2)]
    for c,ang,col in zip(chans,(15,75,0),ink):
        t=np.deg2rad(ang); u=(xx*np.cos(t)+yy*np.sin(t))/cell; v=(-xx*np.sin(t)+yy*np.cos(t))/cell
        dist=np.sqrt((u-np.round(u))**2+(v-np.round(v))**2)
        r=np.sqrt(np.clip(c,0,1))*0.62
        cov=np.clip((r-dist)*cell*0.8+0.5,0,1)[...,None]
        out=out*(1-cov)+out*np.array(col)*cov  # multiply-style overprint
    return Image.fromarray((np.clip(out,0,1)*255).astype(np.uint8))
def E_flat_illus(im,k=10):
    q=quant(im.filter(ImageFilter.MedianFilter(5)),k,7).convert('RGB')
    e=im.convert('L').filter(ImageFilter.GaussianBlur(1.5)).filter(ImageFilter.FIND_EDGES)
    e=np.asarray(e,dtype=np.float32); m=(e>14)
    a=np.asarray(q).copy(); a[m]=(40,34,50); return Image.fromarray(a)
def F_pixel(im,block=8,k=14):
    w,h=im.size; s=im.resize((w//block,h//block),Image.BOX).quantize(k,dither=Image.Dither.NONE).convert('RGB')
    return s.resize((w//block*block,h//block*block),Image.NEAREST)

# ---------- v2 ----------
from PIL import ImageEnhance
KHH=[(18,199,181),(255,61,154),(255,138,61),(255,225,77),(42,27,94),(20,34,74),(246,240,226),(120,190,235),(255,176,200),(60,60,70),(140,210,180),(240,120,100)]
AMS=[(242,140,40),(47,95,168),(181,65,45),(244,241,234),(43,43,43),(239,228,200),(120,170,210),(200,120,80),(90,120,70),(230,190,90),(150,150,160),(210,80,60)]
def snap(col,pal):
    c=np.array(col,dtype=np.float32); P=np.array(pal,dtype=np.float32)
    # weight luminance a bit to keep light/dark structure
    d=((P-c)**2*np.array([1,1.2,1])).sum(1); return tuple(int(v) for v in P[d.argmin()])
def prep(im,sat=1.5,con=1.15):
    im=ImageEnhance.Color(im).enhance(sat); im=ImageEnhance.Contrast(im).enhance(con)
    for _ in range(2): im=im.filter(ImageFilter.MedianFilter(7))
    return im.filter(ImageFilter.GaussianBlur(1.5))
def poly_mask(size,pts):
    m=Image.new('L',size,0); ImageDraw.Draw(m).polygon(pts,fill=255); return m
def A2(im,pal=KHH,k=7,subject=None,minfrac=0.006,border=3):
    p=prep(im); q=p.quantize(k,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE)
    a=np.asarray(q); cen=np.array(q.getpalette()[:3*k]).reshape(-1,3)
    # merge clusters mapping to same palette colour
    groups={}
    for i in range(k): groups.setdefault(snap(cen[i],pal),[]).append(i)
    N=im.size[0]*im.size[1]
    items=sorted(groups.items(),key=lambda kv:-sum((a==i).sum() for i in kv[1]))
    out=Image.new('RGB',im.size,PAPER)
    for n,(col,ids) in enumerate(items):
        mk=np.isin(a,ids); m=Image.fromarray((mk*255).astype(np.uint8)).filter(ImageFilter.MedianFilter(9))
        if np.asarray(m).sum()/255<minfrac*N: continue
        m=wobble_mask(m,0.5)
        tex=Image.fromarray(np.clip(np.array(col)[None,None,:]+paper_noise(im.size,4),0,255).astype(np.uint8))
        if n==0: out.paste(tex,(0,0),m.filter(ImageFilter.MaxFilter(9)))
        else: stick(out,m,tex,border=border)
    if subject is not None:
        sm=wobble_mask(subject,0.3)
        s=ImageEnhance.Color(im).enhance(1.6).filter(ImageFilter.MedianFilter(3)).quantize(14,dither=Image.Dither.NONE).convert('RGB')
        stick(out,sm,s,border=6,off=(4,7))
    return out
def B2(im,cols,subject=None):
    p=prep(im,1.0,1.3); g=np.asarray(p.convert('L').filter(ImageFilter.GaussianBlur(3)),dtype=np.float32)
    th=np.percentile(g,[70,45,22])
    out=Image.new('RGB',im.size,cols[0])
    for L in range(3):
        m=Image.fromarray(((g<th[L])*255).astype(np.uint8)).filter(ImageFilter.MedianFilter(11))
        m=wobble_mask(m,0.35)
        out.paste((0,0,0),(0,0),shadow(m,(4,6),6,0.42)); out.paste(cols[L+1],(0,0),m)
    if subject is not None:
        stick(out,wobble_mask(subject,0.3),(255,255,255),border=5)
    return out
def C2(im,cell=13,smooth=True):
    if smooth: im=im.filter(ImageFilter.MedianFilter(5))
    return C_lowpoly(ImageEnhance.Color(im).enhance(1.4),cell)
def D2(im,cell=7):
    im=ImageEnhance.Brightness(ImageEnhance.Contrast(im).enhance(0.85)).enhance(1.25)
    return D_halftone(im,cell)

# ---------- v3: direct per-pixel palette assignment ----------
SCENE=[(150,200,235),(246,240,226),(125,125,140),(42,27,94),(18,199,181),(255,61,154),(255,138,61),(255,225,77),(181,65,45),(60,140,90),(43,43,43),(47,95,168),(200,170,130)]
def to_lab(a):
    a=a/255.0; a=np.where(a>0.04045,((a+0.055)/1.055)**2.4,a/12.92)
    M=np.array([[0.4124,0.3576,0.1805],[0.2126,0.7152,0.0722],[0.0193,0.1192,0.9505]])
    xyz=a@M.T/np.array([0.95047,1,1.08883]); f=np.where(xyz>0.008856,np.cbrt(xyz),7.787*xyz+16/116)
    return np.stack([116*f[...,1]-16,500*(f[...,0]-f[...,1]),200*(f[...,1]-f[...,2])],-1)
def palette_map(im,pal,smooth=2):
    p=prep(im,1.5,1.1) if smooth else im
    a=np.asarray(p,dtype=np.float32); L=to_lab(a)
    P=to_lab(np.array(pal,dtype=np.float32)[None])[0]
    d=((L[:,:,None,:]-P[None,None])**2).sum(-1); lab=d.argmin(-1).astype(np.uint8)
    return lab
def A3(im,pal=SCENE,subject=None,minfrac=0.004,border=3,clean=9,wob=0.5):
    lab=palette_map(im,pal); N=lab.size
    cnt=np.bincount(lab.ravel(),minlength=len(pal)); order=np.argsort(-cnt)
    out=Image.new('RGB',im.size,PAPER)
    for n,i in enumerate(order):
        if cnt[i]<minfrac*N: continue
        m=Image.fromarray(((lab==i)*255).astype(np.uint8)).filter(ImageFilter.MedianFilter(clean))
        m=wobble_mask(m,wob)
        tex=Image.fromarray(np.clip(np.array(pal[i])[None,None,:]+paper_noise(im.size,4),0,255).astype(np.uint8))
        if n==0: out.paste(tex,(0,0),m.filter(ImageFilter.MaxFilter(9)))
        else: stick(out,m,tex,border=border)
    if subject is not None:
        sm=wobble_mask(subject,0.25)
        s=ImageEnhance.Color(im).enhance(1.7).quantize(16,dither=Image.Dither.NONE).convert('RGB')
        stick(out,sm,s,border=6,off=(4,7))
    return out
def B3(im,pal=SCENE,subject=None):
    # papercut: only 4 stacked layers, each a pure palette colour; depth by shadow
    lab=palette_map(im,[(150,200,235),(255,225,77),(255,61,154),(42,27,94)])
    cols=[(150,200,235),(255,225,77),(255,61,154),(42,27,94)]
    out=Image.new('RGB',im.size,cols[0])
    for i in (1,2,3):
        m=Image.fromarray(((lab>=i)*255).astype(np.uint8)).filter(ImageFilter.MedianFilter(13))
        m=wobble_mask(m,0.35); out.paste((0,0,0),(0,0),shadow(m,(4,6),6,0.45)); out.paste(cols[i],(0,0),m)
    if subject is not None: stick(out,wobble_mask(subject,0.25),Image.new('RGB',im.size,(255,255,255)),border=5)
    return out

# ---------- v4 ----------
from PIL import ImageOps
SCENE4=[(150,200,235),(246,240,226),(214,214,224),(160,160,175),(42,27,94),(18,199,181),(255,61,154),(255,138,61),(255,225,77),(181,65,45),(60,140,90),(47,95,168),(200,170,130),(30,30,42)]
def A4(im,pal=SCENE4,subject=None,**kw):
    im2=ImageOps.autocontrast(im,cutoff=1.5)
    im2=ImageEnhance.Brightness(im2).enhance(1.12)
    return A3(im2,pal,subject,**kw)

# ---------- v5: lift darks, sky stays blue ----------
SCENE5=[(150,200,235),(246,240,226),(214,214,224),(160,160,175),(42,27,94),(18,199,181),(255,61,154),(255,138,61),(255,225,77),(181,65,45),(60,140,90),(47,95,168),(200,170,130)]
def A5(im,subject=None,**kw):
    a=np.asarray(im,dtype=np.float32)/255; a=a**0.72      # lift shadows
    im2=Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8))
    return A3(im2,SCENE5,subject,**kw)

SCENE6=[(150,200,235),(246,240,226),(220,220,230),(42,27,94),(18,199,181),(255,61,154),(255,138,61),(255,225,77),(181,65,45),(60,140,90),(47,95,168),(200,170,130),(90,80,120)]
def A6(im,subject=None,**kw):
    a=np.asarray(im,dtype=np.float32)/255; a=a**0.85
    im2=Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8))
    return A3(im2,SCENE6,subject,**kw)
