"""產生 00_docs/overview-images/overview-1page.png（一頁流程與技術架構圖）。
用法：python3 04_tools/overview/make_overview_png.py <輸出.png>
只用 Pillow；字型用系統的文泉驛正黑（找不到就改 FONT 路徑）。圖形全部程式自繪，無外部素材。"""
import sys, math
from PIL import Image, ImageDraw, ImageFont

FONT = '/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc'
S = 2                      # 超取樣倍率
W, H = 1080, 2080
BLUE, ORANGE = (47, 95, 168), (184, 79, 22)
INK, PAPER, CARD = (43, 38, 33), (246, 240, 229), (255, 252, 246)
GREEN, GREY, RED = (62, 125, 90), (140, 132, 120), (176, 58, 46)

img = Image.new('RGB', (W * S, H * S), PAPER)
d = ImageDraw.Draw(img)
_f = {}
def F(n):
    if n not in _f: _f[n] = ImageFont.truetype(FONT, n * S)
    return _f[n]
def P(*a): return [v * S for v in a]

def shadow_card(x0, y0, x1, y1, r=22, fill=CARD, edge=(214, 204, 186)):
    d.rounded_rectangle(P(x0 + 4, y0 + 6, x1 + 4, y1 + 6), r * S, fill=(222, 213, 196))
    d.rounded_rectangle(P(x0, y0, x1, y1), r * S, fill=fill, outline=edge, width=2 * S)

def text(x, y, s, n=24, fill=INK, anchor='la'):
    d.text((x * S, y * S), s, font=F(n), fill=fill, anchor=anchor)

def line(x0, y0, x1, y1, fill=INK, w=4, dash=None):
    if not dash:
        d.line(P(x0, y0, x1, y1), fill=fill, width=w * S); return
    L = math.hypot(x1 - x0, y1 - y0); n = int(L // (dash * 2))
    for i in range(n + 1):
        a = i * dash * 2 / L; b = min(1, (i * 2 + 1) * dash / L)
        d.line(P(x0 + (x1 - x0) * a, y0 + (y1 - y0) * a, x0 + (x1 - x0) * b, y0 + (y1 - y0) * b), fill=fill, width=w * S)

def arrow(x0, y0, x1, y1, fill=INK, w=5, dash=None):
    line(x0, y0, x1, y1, fill, w, dash)
    a = math.atan2(y1 - y0, x1 - x0); k = 16
    d.polygon(P(x1, y1, x1 - k * math.cos(a - .45), y1 - k * math.sin(a - .45),
                x1 - k * math.cos(a + .45), y1 - k * math.sin(a + .45)), fill=fill)

def phone(cx, y, col, label):
    d.rounded_rectangle(P(cx - 62, y, cx + 62, y + 170), 18 * S, fill=(60, 56, 52))
    d.rounded_rectangle(P(cx - 54, y + 12, cx + 54, y + 158), 10 * S, fill=col)
    # 人偶（簡化）
    d.ellipse(P(cx - 14, y + 44, cx + 14, y + 72), fill=CARD)
    d.rounded_rectangle(P(cx - 18, y + 76, cx + 18, y + 128), 8 * S, fill=CARD)
    text(cx, y + 186, label, 24, col, 'ma')

def pill(x0, y0, x1, y1, col, s, n=22, tc=(255, 255, 255)):
    d.rounded_rectangle(P(x0, y0, x1, y1), (y1 - y0) / 2 * S, fill=col)
    text((x0 + x1) / 2, (y0 + y1) / 2, s, n, tc, 'mm')

# ── 標題 ──
text(540, 40, 'SIGNIFIER City to City', 46, INK, 'ma')
text(540, 100, '高雄 × 阿姆斯特丹　流程與技術架構（一頁版）', 26, GREY, 'ma')
pill(300, 146, 540, 190, BLUE, '1/13　壓力測試', 24)
pill(556, 146, 796, 190, ORANGE, '1/14　評圖', 24)

# ── A 技術架構 ──
shadow_card(30, 220, 1050, 900)
text(60, 240, 'A　兩地怎麼連在一起', 32, INK)
# 網站
d.rounded_rectangle(P(340, 296, 740, 352), 14 * S, fill=(232, 238, 228), outline=GREEN, width=2 * S)
text(540, 324, '網站放 GitHub Pages（免費、https）', 21, GREEN, 'mm')
# 總機
line(190, 520, 450, 450, GREY, 3, 9); line(890, 520, 630, 450, GREY, 3, 9)
d.ellipse(P(430, 392, 650, 462), fill=(238, 232, 218), outline=GREY, width=2 * S)
text(540, 427, '總機＝PeerJS', 24, INK, 'mm')
text(540, 474, '像電話總機：只牽線，接通就退場．免費', 18, GREY, 'ma')
# 手機
phone(190, 520, BLUE, '高雄組員')
phone(890, 520, ORANGE, '阿姆斯特丹組員')
# 大螢幕
d.rounded_rectangle(P(440, 540, 640, 650), 12 * S, fill=(60, 56, 52))
d.rectangle(P(450, 550, 630, 640), fill=(226, 218, 200))
text(540, 595, '大螢幕＝房主', 21, INK, 'mm')
text(540, 662, '遊戲狀態唯一權威', 18, GREY, 'ma')
# 牽線虛線
text(250, 452, '① 牽線', 20, GREY)
for (x0,x1,t1,t2) in [(40,320,'NAT＝大樓門房','擋住外面的人，所以要打洞'),(760,1040,'STUN＝問外部門牌','免費公用，幫直連找到門')]:
    d.rounded_rectangle(P(x0,292,x1,356),12*S,fill=(238,232,218),outline=GREY,width=2*S)
    text((x0+x1)/2,314,t1,19,INK,'mm'); text((x0+x1)/2,338,t2,16,GREY,'mm')
# 直連
arrow(255, 590, 435, 590, GREEN, 7); arrow(825, 590, 645, 590, GREEN, 7)
text(345, 548, '② WebRTC 直連', 20, GREEN, 'ma'); text(735, 548, '② WebRTC 直連', 20, GREEN, 'ma')
text(345, 612, '像直接通話', 17, GREEN, 'ma'); text(735, 612, '像直接通話', 17, GREEN, 'ma')
text(345, 634, '不用額度', 17, GREEN, 'ma'); text(735, 634, '不用額度', 17, GREEN, 'ma')
# TURN
line(190, 725, 190, 770, ORANGE, 3, 8); line(890, 725, 890, 770, ORANGE, 3, 8)
d.rounded_rectangle(P(310, 756, 770, 826), 16 * S, fill=(250, 236, 220), outline=ORANGE, width=2 * S)
line(190, 770, 310, 790, ORANGE, 3, 8); line(890, 770, 770, 790, ORANGE, 3, 8)
text(540, 778, '③ TURN 轉接員（如 Metered）直連不通才用', 21, ORANGE, 'mm')
text(540, 808, '像轉接員幫兩邊轉話．唯一有額度：免費約 500 MB／月', 17, ORANGE, 'mm')
# 預錄
d.rounded_rectangle(P(310, 840, 770, 884), 14 * S, fill=(240, 224, 222), outline=RED, width=2 * S)
text(540, 862, '④ 還是不通 → 大螢幕播預錄（標紅，最後保底）', 20, RED, 'mm')
text(540, 700, '傳的只有小東西：牌 id・狀態・骨架 28 個數字，不傳人像', 18, GREY, 'ma')

# ── B 一天流程 ──
shadow_card(30, 930, 1050, 1250)
text(60, 950, 'B　一天四段，然後換邊', 32, INK)
xs = [150, 330, 510, 690]
names = ['早晨', '中午', '傍晚', '第四段']
cols = [(240, 205, 120), (246, 226, 150), (232, 150, 100), (80, 90, 150)]
for i, (x, nm, c) in enumerate(zip(xs, names, cols)):
    d.ellipse(P(x - 54, 1020, x + 54, 1128), fill=c, outline=INK, width=3 * S)
    text(x, 1074, nm, 26, INK if i < 3 else (255, 255, 255), 'mm')
    if i < 3: arrow(x + 58, 1074, xs[i + 1] - 58, 1074, INK, 5)
text(690, 1140, '半夜或清晨（待定）', 17, GREY, 'ma')
arrow(750, 1074, 812, 1074, INK, 5)
# 抵達的一刻
d.rounded_rectangle(P(818, 1010, 1030, 1138), 14 * S, fill=(236, 230, 216), outline=INK, width=3 * S)
d.polygon(P(818, 1010, 880, 1010, 850, 1050, 818, 1040), fill=PAPER)
text(924, 1060, '抵達的一刻', 26, INK, 'mm')
text(924, 1100, '對岸鏡頭先拼貼化', 18, GREY, 'mm')
# 換邊
arrow(924, 1142, 924, 1186, INK, 5)
pill(540, 1190, 1030, 1238, INK, '換邊 → 另一人走對方的一天 → 兩張海報', 20, (255, 255, 255))
text(60, 1160, '角色：訪客（去對方城市）／在地人', 19, GREY)
text(60, 1190, '兩人各一半，缺一不可', 19, GREY)
text(60, 1218, '不評比　不排名　不判對錯', 19, GREEN)

# ── C 一段七拍 ──
shadow_card(30, 1280, 1050, 1760)
text(60, 1300, 'C　每一段怎麼玩', 32, INK)
steps = [('放牌', '各選 1 張\n背朝上'), ('翻牌', '兩邊都放\n才一起翻'), ('同框 10 秒', '手指拖曳\n移動人偶'),
         ('遞接', '長按伸手\n拖物件給對方'), ('定格', '貼進海報\n帶著物件')]
bx = [60 + i * 192 for i in range(5)]
for i, ((t, sub), x) in enumerate(zip(steps, bx)):
    col = BLUE if i % 2 == 0 else ORANGE
    d.rounded_rectangle(P(x, 1370, x + 170, 1580), 16 * S, fill=(252, 247, 238), outline=col, width=3 * S)
    d.ellipse(P(x + 10, 1380, x + 50, 1420), fill=col)
    text(x + 30, 1400, str(i + 1), 24, (255, 255, 255), 'mm')
    text(x + 85, 1446, t, 25, INK, 'mm')
    for j, ln in enumerate(sub.split('\n')): text(x + 85, 1490 + j * 28, ln, 18, GREY, 'mm')
    # 小圖示
    cx, cy = x + 85, 1553
    if i == 0:
        d.rounded_rectangle(P(cx - 14, cy - 14, cx + 14, cy + 14), 4 * S, fill=col)
    elif i == 1:
        d.rounded_rectangle(P(cx - 26, cy - 14, cx - 2, cy + 14), 4 * S, fill=BLUE); d.rounded_rectangle(P(cx + 2, cy - 14, cx + 26, cy + 14), 4 * S, fill=ORANGE)
    elif i == 2:
        d.ellipse(P(cx - 30, cy - 10, cx - 12, cy + 8), fill=BLUE); d.ellipse(P(cx + 12, cy - 10, cx + 30, cy + 8), fill=ORANGE)
        arrow(cx - 8, cy, cx - 2, cy, INK, 3)
    elif i == 3:
        d.ellipse(P(cx - 34, cy - 10, cx - 16, cy + 8), fill=BLUE); d.ellipse(P(cx + 16, cy - 10, cx + 34, cy + 8), fill=ORANGE)
        d.rounded_rectangle(P(cx - 7, cy - 8, cx + 7, cy + 6), 3 * S, fill=(120, 80, 50))
    else:
        d.rectangle(P(cx - 22, cy - 14, cx + 22, cy + 14), fill=CARD, outline=INK, width=2 * S)
        d.ellipse(P(cx - 6, cy - 6, cx + 6, cy + 6), fill=GREEN)
    if i < 4: arrow(x + 172, 1475, x + 190, 1475, INK, 3)
text(540, 1612, '沒有標準答案　不配對　每張牌都標「某某組員的選擇」', 21, INK, 'ma')
text(540, 1650, '提示靠畫面與聲音（人偶轉頭、邊緣光、環境聲），不靠震動（iPhone 網頁沒有）', 19, GREY, 'ma')
text(540, 1684, '備案：拖不動 → 改點目的地人偶自己走　　斷線 → 系統預錄代走', 19, GREY, 'ma')
text(540, 1718, '用到：手指拖曳（主）・傾斜（選配）・Web Audio 聲音・MediaPipe 骨架（選配）', 19, GREY, 'ma')

# ── D 狀態 ──
shadow_card(30, 1790, 1050, 2040)
text(60, 1808, 'D　現在做到哪', 32, INK)
pill(60, 1862, 200, 1904, GREEN, '已定', 22); text(214, 1883, '一天四段・缺一不可的牌・同框 10 秒・手指拖曳・不評比', 20, INK, 'lm')
pill(60, 1916, 200, 1958, ORANGE, '待定', 22); text(214, 1937, '兩地時差的主視覺・牌的內容（組員寫）・第四段・美術主線 2.5D', 20, INK, 'lm')
pill(60, 1970, 200, 2012, RED, '沒測', 22); text(214, 1991, '真的跨國連線・真 TURN・Android・真人鏡頭・人類試玩', 20, INK, 'lm')

out = sys.argv[1]
img.resize((W, H), Image.LANCZOS).save(out)
print('saved', out)
