import sys; sys.path.insert(0,'/tmp/w/src')
from styles import *
subj=Image.open('/tmp/w/out/subject_mask.png')
im=load('/mnt/project-files/collage-style/avatar-kit/style-refs/pier2.jpg',640)
A4(im,SCENE4,subj,clean=11,minfrac=0.005).save('/tmp/w/out/v4_A.png')
# mobile-res: process at 320 wide, upscale 2x
s=load('/mnt/project-files/collage-style/avatar-kit/style-refs/pier2.jpg',320)
sm=subj.resize(s.size)
A4(s,SCENE4,sm,clean=7,minfrac=0.006,border=2).resize((640,480),Image.NEAREST).save('/tmp/w/out/v4_A_320.png')
h=load('/mnt/project-files/collage-style/avatar-kit/style-refs/harbor.jpg',640)
A4(h,SCENE4,None,clean=11,minfrac=0.005).save('/tmp/w/out/v4_A_harbor.png'); h.save('/tmp/w/out/0_harbor.png')
