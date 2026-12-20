import sys; sys.path.insert(0,'/tmp/w/src')
from styles import *
subj=Image.open('/tmp/w/out/subject_mask.png')
im=load('/mnt/project-files/collage-style/avatar-kit/style-refs/pier2.jpg',640)
A5(im,subj,clean=11,minfrac=0.005).save('/tmp/w/out/v5_A.png')
h=load('/mnt/project-files/collage-style/avatar-kit/style-refs/harbor.jpg',640)
A5(h,None,clean=11,minfrac=0.005).save('/tmp/w/out/v5_A_harbor.png')
