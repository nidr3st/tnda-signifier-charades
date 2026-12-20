import sys; sys.path.insert(0,'/tmp/w/src')
from styles import *
subj=Image.open('/tmp/w/out/subject_mask.png')
im=load('/mnt/project-files/collage-style/avatar-kit/style-refs/pier2.jpg',640)
bg=A6(im,None,clean=11,minfrac=0.005)
big=im.resize((1280,960),Image.LANCZOS)
ht=D2(big,cell=9).resize(im.size,Image.LANCZOS)   # halftone at 2x then down for finer dots
ht=ImageEnhance.Color(ht).enhance(1.3)
stick(bg,wobble_mask(subj,0.25),ht,border=6,off=(4,7))
bg.save('/tmp/w/out/v7_hybrid.png')
