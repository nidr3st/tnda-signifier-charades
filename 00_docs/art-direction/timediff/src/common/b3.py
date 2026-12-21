import sys; sys.path.insert(0,'/tmp/td3/src')
from sil import *
ver=sys.argv[1]; pv=sys.argv[2]
PWID,PHGT=1600,1010
BAND=452
poses={'c':CHEER if False else pose([-146,-166],[146,166]),'w':pose([-8,-4],[150,170]),'t':pose([-99,-93],[99,93]),'x':pose([-146,-166],[24,14])}
order=['c','w','t','x']
ktags=['m','n','e','d']; atags=['n','d','e','z']
T=[('08:30','01:30'),('12:30','05:30'),('15:30','08:30'),('19:30','12:30')]
cv=R.paper_real(PWID,PWID and PHGT,'#efe4cc',seed=5,mott=0.05)
# 壁面：每欄用該時刻的背景（上排＝高雄牆，下排＝荷蘭牆）
def bgcrop(city,tag,mul,add,sat=1.0):
    im=Image.open(f'{WORK}/bg_{city}_{tag}.png').convert('RGB').resize((800,450),Image.LANCZOS)
    return grade(im,mul=mul,add=add,sat=sat)
KG={'m':((1.04,0.96,0.88),(8,0,-4)),'n':((1.03,1.03,1.0),(0,0,0)),'e':((1.06,0.93,0.80),(6,0,-6)),'d':((0.80,0.62,0.74),(8,0,10))}
AG={'n':((0.34,0.42,0.68),(0,0,8)),'d':((0.74,0.64,0.86),(14,4,8)),'e':((0.90,0.97,1.08),(-4,2,8)),'z':((1.04,1.05,1.04),(0,2,2))}
COLW=400; Y1=96; Y2=96+BAND+30
for i in range(4):
    kb=bgcrop('khh',ktags[i],*KG[ktags[i]]).crop((200,0,600,450)); ab=bgcrop('ams',atags[i],*AG[atags[i]]).crop((200,0,600,450))
    cv.paste(kb,(i*COLW,Y1)); cv.paste(ab,(i*COLW,Y2))
# 地板線：每排牆下緣
def sl(cv,y,col): sheet(cv,[[(-10,y),(1610,y),(1610,y+18),(-10,y+18)]],col,elev=5,seed=y,shadow=0.8)
sl(cv,Y1+BAND-18,'#fbf0d8'); sl(cv,Y2+BAND-18,'#d9cdbb')
# 紙縫
for i in range(1,4):
    sheet(cv,[[(i*COLW-3,Y1-6),(i*COLW+3,Y1-6),(i*COLW+3,Y1+BAND),(i*COLW-3,Y1+BAND)]],'#fbf3df',elev=4,seed=500+i,shadow=0.6)
    sheet(cv,[[(i*COLW-3,Y2-6),(i*COLW+3,Y2-6),(i*COLW+3,Y2+BAND),(i*COLW-3,Y2+BAND)]],'#fbf3df',elev=4,seed=510+i,shadow=0.6)
ksil=sil_of('khh',kc,poses['c']); 
SCL=1.22
for row,(Y,host,wallcity) in enumerate(((Y1,'K','khh'),(Y2,'A','ams'))):
    for i in range(4):
        pj=poses[order[i]]
        base=sil_of('khh' if host=='K' else 'ams',kc if host=='K' else ac,pj)
        cx=i*COLW+COLW//2; feet=Y+BAND-26
        sil=place_sil(base,cx,feet,SCL,(PWID,PHGT)); bb=sil.getbbox()
        # 窗內：來自甲案四格的「對方那一半」，以人偶為中心裁切
        pan=Image.open(f'/tmp/td3/ver/A3p{i+1}_{pv}.png').convert('RGB')
        # 對方人偶 x（solve_pos 的結果對應 panel 內）：用固定中心裁切 — K 窗看荷蘭半邊、A 窗看高雄半邊
        half=pan.crop((800,0,1600,900)) if host=='K' else pan.crop((0,0,800,900))
        # 以人偶為中心：荷蘭人偶約在半邊 x≈(300..500)，高雄約在 x≈(300..650)，以畫面中央偏左/右裁切
        KXS=[375,655,399,149]; AXS=[299,464,402,157]
        cxx=AXS[i] if host=='K' else KXS[i]
        CWd,CHt=380,500
        crop=Image.new('RGB',(CWd,CHt),(0,0,0)); src=half.crop((cxx-CWd//2,215,cxx+CWd//2,215+CHt)) if (cxx-CWd//2>=0 and cxx+CWd//2<=800) else None
        if src is None:
            tmpc=Image.new('RGB',(1200,900)); tmpc.paste(half,(200,0)); 
            # 邊緣補色：延伸最外一欄
            L=half.crop((0,0,1,900)).resize((200,900)); Rr=half.crop((799,0,800,900)).resize((200,900)); tmpc.paste(L,(0,0)); tmpc.paste(Rr,(1000,0))
            src=tmpc.crop((cxx+200-CWd//2,215,cxx+200+CWd//2,215+CHt))
        crop=src
        bw,bh=bb[2]-bb[0],bb[3]-bb[1]
        sc=max(bw/crop.width,bh/crop.height)*1.02
        crop=crop.resize((int(crop.width*sc),int(crop.height*sc)),Image.LANCZOS)
        inset=Image.new('RGB',(PWID,PHGT),(0,0,0))
        ox=bb[0]+(bw-crop.width)//2; oy=bb[1]+bh-crop.height
        inset.paste(crop,(ox,oy))
        cv=window_cut(cv,inset,sil,seed=20+row*4+i)
# 標題與時間
d=ImageDraw.Draw(cv); f=ImageFont.truetype(FONT_TC,46); s='我的影子裡，是你的那一天'; tw=d.textlength(s,font=f); d.text((800-tw/2,22),s,font=f,fill=(70,48,40))
for i in range(4):
    chip(cv,(i*COLW+14,Y1+10),f'高雄 {T[i][0]}',(47,95,168),size=17)
    chip(cv,(i*COLW+14,Y2+10),f'阿姆斯特丹 {T[i][1]}',(184,79,22),size=17)
frame_out(cv,f'/tmp/td3/ver/B3_{ver}.png',vignette=0.12,grain=0.012)
