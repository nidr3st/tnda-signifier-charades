import sys; sys.path.insert(0,'/tmp/td3/src')
from td import *
ver=sys.argv[1]; pv=sys.argv[2]
PW,PH=760,428
cv=R.paper_real(1600,1010,'#efe4cc',seed=5,mott=0.05)
T=[('08:30','01:30'),('12:30','05:30'),('15:30','08:30'),('19:30','12:30')]
pos=[(34,112),(806,112),(34,560),(806,560)]
for i,(x,y) in enumerate(pos):
    im=Image.open(f'/tmp/td3/ver/A3p{i+1}_{pv}.png').convert('RGB').resize((PW,PH),Image.LANCZOS)
    m=P.mask_from((PW,PH),[[(0,0),(PW,0),(PW,PH),(0,PH)]])
    sheet(cv,[[(x-8,y-8),(x+PW+8,y-8),(x+PW+8,y+PH+8),(x-8,y+PH+8)]],'#fbf3df',elev=7,seed=400+i,shadow=1.0)
    cv.paste(im,(x,y))
    chip(cv,(x+10,y+8),f'高雄 {T[i][0]}',(47,95,168),size=17)
    f=ImageFont.truetype(SANS,17); s=f'阿姆斯特丹 {T[i][1]}'; d=ImageDraw.Draw(cv); tw=d.textlength(s,font=f)
    chip(cv,(x+PW-tw-42,y+8),s,(184,79,22),size=17)
d=ImageDraw.Draw(cv); f=ImageFont.truetype(FONT_TC,50); s='兩座城市的一天，影子縫在一起'; tw=d.textlength(s,font=f)
d.text((800-tw/2,28),s,font=f,fill=(70,48,40))
frame_out(cv,f'/tmp/td3/ver/A3_poster_{ver}.png',vignette=0.12,grain=0.012)
