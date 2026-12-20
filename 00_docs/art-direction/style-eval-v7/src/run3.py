import sys; sys.path.insert(0,'/tmp/w/src')
from styles import *
im=load('/mnt/project-files/collage-style/avatar-kit/style-refs/pier2.jpg',640)
subj=Image.open('/tmp/w/out/subject_mask.png')
A3(im,SCENE,None).save('/tmp/w/out/v3_A_nosubj.png')
A3(im,SCENE,subj).save('/tmp/w/out/v3_A.png')
B3(im,SCENE,None).save('/tmp/w/out/v3_B.png')
