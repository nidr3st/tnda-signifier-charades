import sys, json; sys.path.insert(0,'/tmp/td3/src')
from final import paper_bg, put_card, cap, arrow, OUT
from td import *
META=json.load(open('/tmp/td3/refs/meta.json'))
REF='/tmp/td3/refs'
def wrap(d,text,font,maxw):
    lines=[]; cur=''
    for ch in text:
        if d.textlength(cur+ch,font=font)>maxw: lines.append(cur); cur=ch
        else: cur+=ch
    if cur: lines.append(cur)
    return lines
def text_block(cv,x,y,text,size,maxw,col=(70,48,40),serif=False,lh=1.45):
    d=ImageDraw.Draw(cv); f=ImageFont.truetype(FONT_TC if serif else SANS,size)
    for ln in wrap(d,text,f,maxw): d.text((x,y),ln,font=f,fill=col); y+=int(size*lh)
    return y
def fit(im,w,h):
    im=im.convert('RGB'); s=min(w/im.width,h/im.height); return im.resize((int(im.width*s),int(im.height*s)),Image.LANCZOS)
def refboard(title,items,out,W_=1800):
    rowh=372; cv=paper_bg(W_,110+rowh*len(items)+20,13)
    cap(cv,(W_//2,22),title,40,anchor='ma')
    for r,(head,note,refs,result,rnote) in enumerate(items):
        y0=96+r*rowh
        ey=text_block(cv,36,y0,head,28,300,serif=True,lh=1.3)
        text_block(cv,36,ey+12,note,20,300)
        for i,(mid,why) in enumerate(refs):
            im=fit(Image.open(f'{REF}/met_{mid}.jpg'),262,215); x=350+i*290
            put_card(cv,im,x+(262-im.width)//2,y0+4,pad=6,seed=r*10+i)
            m=META[str(mid)]; t=f"{m['title'][:30]}／{(m['artist'] or '無名氏')[:16]}，{m['date'][:10]}"
            yy=text_block(cv,x,y0+232,t,15,270,col=(90,70,60))
            text_block(cv,x,yy,f"Met {mid}・CC0",14,270,col=(130,110,100))
            text_block(cv,x,yy+20,why,16,270,col=(150,60,30))
        arrow(cv,1228,y0+110,1296,seed=60+r)
        rim=fit(result,470,250)
        put_card(cv,rim,1310+(470-rim.width)//2,y0+4,pad=6,seed=70+r)
        text_block(cv,1310,y0+270,rnote,18,470,col=(150,60,30))
    cv.save(out)
def crop(path,box): return Image.open(path).convert('RGB').crop(box)
I=lambda n: Image.open(f'{OUT}/{n}').convert('RGB')
if __name__=='__main__':
    refboard('甲案參考對照：影子成路・一天四個握手的影子',[
     ('① 影子＝時間（不靠文字）','日晷把「時間」變成影子的方向與長度；觀眾不用讀字也知道時間在走。',
      [(17560,'晷針的影子指向刻度＝時間'),(188853,'影子方向就是時刻'),(14917,'低太陽把柱影拉長：午後長影')],
      I('甲1_鋪陳_影子朝對岸長.png'),'對應：成品的影子由「各城此刻的太陽」算出，高雄午後長、荷蘭早晨短，影子長長朝對岸伸，不需要時間文字。'),
     ('② 紙劇場舞台','紙片站在舞台上、前面留一整塊地面，影子才有地方躺。',
      [(651671,'紙劇場：薄片角色立在地面上'),(401799,'舞台框：前景留空地'),(56534,'浮繪劇場透視：人物站在深度裡')],
      I('甲2_回來的畫面_影子握手.png'),'對應：成品的兩座街景像兩個紙劇場並排，人偶站著，影子貼著地面往對方伸。'),
     ('③ 影子在地上成路、交會','影子躺在地面上連成一條路，兩條交叉的地方是特別的點。',
      [(283123,'路面上的樹影連成一條路'),(834929,'階梯上人與影子一起進畫面'),(14917,'長影斜躺，輪廓仍認得出')],
      Image.open('/tmp/td3/ver/A3p3_v3.png').convert('RGB'),'對應：成品裡兩人的影子手握在接縫上，重疊處剪開成縫線亮紙；一天四格，天色與影長都不同。'),
    ],f'{OUT}/參考對照_甲案.png')
    refboard('乙案參考對照：影子窗・我的影子裡是你的一天',[
     ('① 剪影：只留輪廓就認得出','整個人壓成一個黑色輪廓，姿勢與帽型仍然辨識得出，剛好對應手勢卡。',
      [(812003,'側面剪影，輪廓即肖像'),(812004,'帽型、衣領只靠輪廓'),(285320,'剪影放進相框，成為被看的物件')],
      I('乙3_海報_我的影子裡是你的一天.png').crop((400,90,1200,560)),'對應：成品的影子窗是人偶姿勢的剪影；手勢不同，窗的形狀就不同。'),
     ('② 窗：影子裡看到另一個世界','剪影放在窗前、舞台框圍住另一個場景。',
      [(365328,'剪影坐在窗前'),(401799,'舞台框＝看進另一個空間的窗'),(651671,'紙劇場：框內是另一個景')],
      I('乙1_鋪陳_影子被對方填滿.png').crop((1230,80,1800,700)),'對應：成品的窗內是對方此刻的街與人，窗外是我的街，天色一眼看出時差。'),
     ('③ 皮影：影子是會動的角色','皮影是薄片＋剪出的細節，後面一盞光，影子本身就是角色。',
      [(60989,'皮影人物：薄片＋細剪花紋'),(60990,'輪廓與紋樣一起構成角色'),(760748,'一整張皮影角色剪紙樣')],
      I('乙2_回來的畫面_從影子裡走出來.png').crop((960,60,1830,1010)),'對應：影子窗與人偶都是同一種紙片；對方從影子裡走出來，站到我的街上。'),
    ],f'{OUT}/參考對照_乙案.png')
