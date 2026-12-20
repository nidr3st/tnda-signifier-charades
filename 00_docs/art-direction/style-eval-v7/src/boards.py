from PIL import Image, ImageDraw, ImageFont
F=lambda s: ImageFont.truetype('/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc',s)
O='/tmp/w/out/'; D='/mnt/project-files/art-style-v7/images/'
def tile(path,w=480):
    im=Image.open(path).convert('RGB'); return im.resize((w,int(im.height*w/im.width)))
def board(items,cols,title,fn,w=480,pad=14,cap=26,bg=(236,228,208),th=44):
    ts=[(tile(p,w),c) for p,c in items]; h=max(t.height for t,_ in ts)
    rows=(len(ts)+cols-1)//cols
    W=cols*(w+pad)+pad; H=th+rows*(h+cap+pad)+pad
    S=Image.new('RGB',(W,H),bg); d=ImageDraw.Draw(S); d.text((pad,8),title,font=F(26),fill=(40,30,30))
    for i,(t,c) in enumerate(ts):
        x=pad+(i%cols)*(w+pad); y=th+(i//cols)*(h+cap+pad)
        S.paste(t,(x,y)); d.text((x,y+h+3),c,font=F(18),fill=(40,30,30))
    S.save(D+fn)
board([(O+'0_orig.png','原圖（高雄駁二，測試照）'),(O+'v6_A.png','A 紙片拼貼（v6）'),(O+'v3_B.png','B 剪紙分層'),(O+'v2_C.png','C 低多邊形'),
       (O+'v2_D.png','D 半色調點陣'),(O+'v1_E.png','E 色塊＋描邊插畫'),(O+'v1_F.png','F 像素')],4,'同一張照片 × 六種風格','1_六風格同圖對照.png',w=440)
board([(O+'v1_A.png','v1 聚類上色：碎、邊線雜'),(O+'v2_A.png','v2 加主體貼紙：天空變奶油、太黑'),(O+'v3_A.png','v3 直接套專案色票：白牆變灰'),
       (O+'v4_A.png','v4 自動對比：天空又變奶油'),(O+'v5_A.png','v5 提亮：整片灰'),(O+'v6_A.png','v6 現行：暖、可讀')],3,'風格 A 的六版修正','2_A六版修正.png',w=440)
board([(O+'0_orig.png','① 原圖'),(O+'subject_mask.png','② 人像遮罩（手畫，代替 MediaPipe）'),(O+'v6_A_harbor.png','③ 另一張（港口貨輪）也能讀'),(O+'v6_A.png','④ 色票分層＋白邊＋陰影＋人像貼紙')],2,'風格 A 的處理流程與第二張測試','3_A流程與第二張.png',w=520)
