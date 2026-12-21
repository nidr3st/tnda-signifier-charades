import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from paper import *
KIT = '/mnt/project-files/collage-style/avatar-kit/'
B = '/mnt/project-files/art-v8/boards/'
RED = (220, 38, 38)

def marker(d, xy, n, r=22):
    x, y = xy
    d.ellipse([x - r - 3, y - r - 3, x + r + 3, y + r + 3], fill=(255, 255, 255))
    d.ellipse([x - r, y - r, x + r, y + r], fill=RED)
    d.text((x, y), str(n), font=font(26), fill=(255, 255, 255), anchor='mm')

def legend(items, w, cols=2, row=44):
    rows = (len(items) + cols - 1) // cols
    im = Image.new('RGB', (w, rows * row + 20), (250, 246, 236)); d = ImageDraw.Draw(im)
    for i, t in enumerate(items):
        x = 24 + (i % cols) * (w // cols); y = 12 + (i // cols) * row
        d.ellipse([x, y + 4, x + 30, y + 34], fill=RED); d.text((x + 15, y + 19), str(i + 1), font=font(20), fill=(255, 255, 255), anchor='mm')
        d.text((x + 42, y + 19), t, font=font(23), fill=(40, 30, 50), anchor='lm')
    return im

def a_scene():
    im = Image.open(KIT + 'previews/demo_khh_pose.png').convert('RGB').resize((1600, 900), Image.LANCZOS); d = ImageDraw.Draw(im)
    pts = [(433, 520), (200, 560), (590, 640), (575, 462), (800, 840), (310, 240), (1283, 360), (808, 730)]
    for i, p in enumerate(pts, 1): marker(d, p, i)
    lg = legend(['人偶：頭太小、肢段像貼紙條，4 種花紋擠在一個人身上', '陰影一種大小，沒有高低層次，物件像貼在平面', '店面同寬同高排成一列，窗是空的米色方塊', '招牌字壓在條紋上，看不清', '路面一整塊灰，占畫面 1/4 沒有內容', '太陽與雲是平塗圓，沒有光源與景深', '粉、青、橘、黃、紅同時飽和，沒有焦點色', '機車只剩黑輪加粉塊，認不出是什麼'], 1600, 2)
    out = Image.new('RGB', (1600, 900 + lg.height), (250, 246, 236)); out.paste(im, (0, 0)); out.paste(lg, (0, 900)); out.save(B + '03_診斷_現有場景與人偶.png')

def b_arrival():
    im = Image.open('/mnt/project-files/art-v6/抵達的一刻_拼貼化示意_v2.png').convert('RGB'); W = 2000; im = im.resize((W, int(im.height * W / im.width)), Image.LANCZOS); d = ImageDraw.Draw(im)
    pts = [(1385, 290), (1760, 120), (480, 330), (1630, 440), (1290, 215)]
    for i, p in enumerate(pts, 1): marker(d, p, i)
    lg = legend(['拼貼化只剩幾種髒紫、沙色大塊，色票用太多又太暗', '色塊邊緣是碎屑狀，像壞掉的濾鏡，不像剪紙', '左邊的紙片海報乾淨、右邊的鏡頭又髒又碎，兩種風格', '人偶踩在拼貼上沒有投影，像貼圖浮在上面', '照片裡最亮眼的東西（蝴蝶、傘）也被抹成同一色'], W, 2)
    out = Image.new('RGB', (W, im.height + lg.height), (250, 246, 236)); out.paste(im, (0, 0)); out.paste(lg, (0, im.height)); out.save(B + '04_診斷_抵達的一刻拼貼化.png')
a_scene(); b_arrival()
