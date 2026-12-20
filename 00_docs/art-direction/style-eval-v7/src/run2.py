import sys; sys.path.insert(0,'/tmp/w/src')
from styles import *
im=load('/mnt/project-files/collage-style/avatar-kit/style-refs/pier2.jpg',640)
subj=poly_mask(im.size,[(305,335),(318,326),(335,325),(352,330),(368,332),(395,340),(412,350),(420,372),(418,402),(380,404),(300,402),(296,370)])
subj.save('/tmp/w/out/subject_mask.png')
A2(im,KHH,7,None).save('/tmp/w/out/v2_A_nosubj.png')
A2(im,KHH,7,subj).save('/tmp/w/out/v2_A.png')
B2(im,[(255,225,77),(255,138,61),(255,61,154),(42,27,94)],subj).save('/tmp/w/out/v2_B.png')
C2(im).save('/tmp/w/out/v2_C.png'); D2(im).save('/tmp/w/out/v2_D.png')
