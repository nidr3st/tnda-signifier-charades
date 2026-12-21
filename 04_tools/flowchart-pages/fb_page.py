# 備援頁產生器（流程圖 v9.2 補頁 23、24）。用法：python3 fb_page.py 輸出資料夾
import sys
from PIL import Image, ImageDraw, ImageFont
F = '/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc'
f = lambda s: ImageFont.truetype(F, s)
def page(out, title, no, trig, steps, before, after, cards, foot):
    W, H = 1600, 990
    im = Image.new('RGB', (W, H), 'white'); d = ImageDraw.Draw(im)
    def box(xy, fill, outline, text, fnt=20, fc='black'):
        d.rectangle(xy, fill=fill, outline=outline, width=2)
        ls = text.split('\n'); y = (xy[1] + xy[3]) / 2 - len(ls) * fnt * .65
        for l in ls:
            d.text(((xy[0] + xy[2]) / 2 - d.textlength(l, font=f(fnt)) / 2, y), l, font=f(fnt), fill=fc); y += fnt * 1.3
    d.rectangle((40, 26, 1000, 96), outline='black', width=3); d.text((56, 44), title, font=f(32), fill='black')
    d.text((1400, 40), no, font=f(26), fill='#777'); d.text((1040, 72), trig, font=f(20), fill='#555')
    x = 40
    for i, (t, fill, fc) in enumerate(steps):
        box((x, 125, x + 270, 225), fill, '#333', t, 19, fc)
        if i < len(steps) - 1:
            d.line((x + 272, 175, x + 298, 175), fill='black', width=3); d.polygon([(x + 298, 167), (x + 312, 175), (x + 298, 183)], fill='black')
        x += 312
    def screen(x, head, rows, label):
        d.rectangle((x, 270, x + 700, 790), fill='#2b2b33', outline='#555', width=3)
        d.rectangle((x, 270, x + 700, 312), fill='#2f6db5'); d.text((x + 14, 278), head, font=f(20), fill='white')
        y = 330
        for t, fill, fc in rows:
            ls = t.split('\n'); h = 24 + len(ls) * 28
            d.rectangle((x + 16, y, x + 684, y + h), fill=fill)
            for k, l in enumerate(ls): d.text((x + 28, y + 12 + k * 28), l, font=f(21), fill=fc)
            y += h + 14
        d.text((x + 350 - d.textlength(label, font=f(22)) / 2, 802), label, font=f(22), fill='black')
    screen(40, '大螢幕（切換前）', before, '前')
    d.line((760, 530, 810, 530), fill='black', width=4); d.polygon([(810, 520), (832, 530), (810, 540)], fill='black')
    screen(850, '大螢幕（切換後）', after, '後')
    cx = 40
    for h, t in cards:
        d.rectangle((cx, 850, cx + 500, 950), outline='#333', width=2); d.text((cx + 12, 856), h, font=f(18), fill='#666')
        for i in range(0, len(t), 24): d.text((cx + 12, 884 + (i // 24) * 24), t[i:i + 24], font=f(19), fill='black')
        cx += 520
    d.text((40, 962), foot, font=f(16), fill='#777')
    im.save(out, quality=80)
G = '#e3ecdd'; Y = '#f2d34a'; P = '#f6f0e2'; S = '#c9d3e0'
out = sys.argv[1]
page(out + '/23-F4草案-任務時鐘到.webp', 'F4 備援路徑（草案）：任務時鐘到點', '23/24', '觸發：時刻到該段終點（例 08:30）仍未會合',
     [('系統\n(時鐘走到終點)', S, 'black'), ('同框階段自然\n結束，不出現\n「沒趕上」', '#8a8f98', 'white'), ('這一格定格貼上海報\n日光與影子照時間\n往下一段推進', '#8a8f98', 'white'), ('已做的保留，\n沒做完的不扣分\n等主持按下一段', Y, 'black')],
     [('時刻 08:29　任務：08:30 前買到早餐', P, 'black'), ('高雄的人偶在左，阿姆斯特丹的人偶在右\n還沒靠近到會合範圍', P, 'black'), ('同框倒數仍在走（10 秒內）', '#fff', '#555')],
     [('時刻 08:30　這一格定格，貼上海報', G, 'black'), ('兩個人偶停在各自位置\n光色微微轉向中午，影子拉短', P, 'black'), ('底部：等主持按「下一段」（不顯示失敗字樣）', '#fff', '#555')],
     [('預設狀態', '同框 10 秒走完即定格；時鐘只顯示時刻，不倒數、不扣分。'), ('怎麼回去', '不需回復；主持按「下一段」進入下一段，已做的標記照帶。'), ('待定', '草案，待時差定案後再校；「晚到」字樣暫不動。')],
     '版本 v9.2 補頁（草案）· 依劇本第 3、7 節 · 範例值只是說明，不是定案')
page(out + '/24-F8判斷不到帶著.webp', 'F8 備援路徑（草案）：判斷不到「帶著」', '24/24', '觸發：定格時判斷不到有沒有接住物件',
     [('系統\n(定格判斷)', S, 'black'), ('判斷不到時\n不給「帶著」標籤', '#8a8f98', 'white'), ('只記「會合與否」\n海報照常貼上', '#8a8f98', 'white'), ('下一段牌堆\n不多加牌，直接開始', Y, 'black')],
     [('定格：兩人靠近了', P, 'black'), ('訪客手上的物件：咖啡？（無法確定）', '#fbeaea', '#a33'), ('等主持按「下一段」', '#fff', '#555')],
     [('定格：兩人靠近了', G, 'black'), ('不顯示「帶著」標籤\n只留會合標記', P, 'black'), ('下一段：牌堆維持每人 3 張', '#fff', '#555')],
     [('預設狀態', '沒有標籤就沒有額外牌，不猜、不補、不提示出錯。'), ('怎麼回去', '不需回復；下一段若判斷得到，照常加牌。'), ('待定', '判斷方式（骨架粗判或手動選）仍未定。')],
     '版本 v9.2 補頁（草案）· 依劇本第 7 節「判斷不到帶著」· 範例值只是說明，不是定案')
