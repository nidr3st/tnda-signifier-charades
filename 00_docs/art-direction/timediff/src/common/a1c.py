import sys; sys.path.insert(0,'/tmp/td3/src')
from layout import *
what=sys.argv[1]
if what=='hero':
    cv,_,_,_=render(OBJS,AVS,(LKX,LY),(-LAX,LY),mode='tape'); cv.save('/tmp/td3/ver/A1_hero_v4.png')
elif what=='join':
    cv,_,_,_=render(OBJS,AVS,(LKX,LY),(-LAX,LY),mode='joined',stitch_overlap=True); cv.save('/tmp/td3/ver/A2_v4.png')
else:
    for i,f in enumerate((0.30,0.62,1.0)):
        cv,_,_,_=render(OBJS,AVS,(LKX*f,LY),(-LAX*f,LY),mode='tape'); cv.save(f'/tmp/td3/ver/A1_s{i+1}_v2.png')
