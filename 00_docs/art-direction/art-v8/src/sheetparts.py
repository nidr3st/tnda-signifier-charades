import sys,os; sys.path.insert(0,os.path.dirname(__file__))
from paper import *
def sheetparts(root,city,out,bg='#efe6d2'):
    slots=[('head',5),('hat',4),('torso',5),('upperarm',4),('forearm',4),('hand',4),('thigh',4),('shin',4),('foot',4)]
    rows=[];W=1250;y=10;cv=Image.new('RGB',(W,2000),hexc(bg))
    for s,n in slots:
        x=10;hmax=0
        for v in range(1,n+1):
            im=Image.open(f'{root}/parts/{city}/{s}_{v}.png'); im=im.resize((im.width//2*1,im.height//2*1),Image.LANCZOS) if False else im
            cv.paste(im,(x,y),im); x+=im.width+8; hmax=max(hmax,im.height)
        y+=hmax+6
    cv.crop((0,0,W,y+10)).save(out)
sheetparts(sys.argv[1],sys.argv[2],sys.argv[3])
