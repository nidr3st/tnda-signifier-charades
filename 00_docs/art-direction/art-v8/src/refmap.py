import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from paper import *
R = '/mnt/project-files/art-v8/refs/'; B = '/mnt/project-files/art-v8/boards/'
def fit(im, box, size):
    c = im.crop(box); w, h = size; r = max(w / c.width, h / c.height); c = c.resize((int(c.width * r + 1), int(c.height * r + 1)), Image.LANCZOS)
    x, y = (c.width - w) // 2, (c.height - h) // 2; return c.crop((x, y, x + w, y + h))
def palette_img(size):
    sw = [('#ffc59a', '天空桃'), ('#ffdcb6', '天空淡'), ('#12a99b', '青'), ('#ff6b8e', '粉'), ('#ffd23f', '黃'), ('#1b2a5a', '墨藍'), ('#a8452f', '磚紅'), ('#2f5fa8', '代爾夫特藍'), ('#e0a82e', '芥黃'), ('#f6efdc', '紙白')]
    im = Image.new('RGB', size, (246, 240, 226)); d = ImageDraw.Draw(im); n = 2; w = size[0] // n; h = size[1] // 5
    for i, (c, nm) in enumerate(sw):
        x, y = (i % n) * w, (i // n) * h * 0 + (i // n) * (size[1] // 5); d.rectangle([x + 6, y + 6, x + w - 6, y + h - 40], fill=hexc(c)); d.text((x + 10, y + h - 30), c + ' ' + nm, font=font(15), fill=(40, 30, 50))
    return im
def make(name, title, refs, prods, note):
    T = (400, 300); gap = 16; ns = len(refs); npd = len(prods)
    W = 40 + ns * (T[0] + gap) + 70 + npd * (T[0] + gap) + 20; H = 70 + T[1] + 80 + 90
    cv = Image.new('RGB', (W, H), (246, 240, 226)); d = ImageDraw.Draw(cv)
    d.text((24, 16), title, font=font(30), fill=(27, 42, 90))
    x = 24
    cache = {}
    for (f, box, cap) in refs:
        im = cache.setdefault(f, Image.open(R + f).convert('RGB')); cv.paste(fit(im, box, T), (x, 70)); d.text((x, 70 + T[1] + 6), cap, font=font(19), fill=(70, 70, 90)); x += T[0] + gap
    d.polygon([(x + 6, 70 + T[1] // 2 - 26), (x + 46, 70 + T[1] // 2), (x + 6, 70 + T[1] // 2 + 26)], fill=(220, 38, 38)); x += 70
    for (f, box, cap) in prods:
        im = palette_img((1000, 750)) if f == 'PALETTE' else Image.open(f).convert('RGB')
        if f == 'PALETTE': box = (0, 0, 1000, 750)
        cv.paste(fit(im, box, T), (x, 70)); d.rectangle([x - 2, 68, x + T[0] + 1, 70 + T[1] + 1], outline=(220, 38, 38), width=3); d.text((x, 70 + T[1] + 6), cap, font=font(19), fill=(180, 30, 30)); x += T[0] + gap
    y = 70 + T[1] + 40
    for i, ln in enumerate(note): d.text((24, y + i * 30), ln, font=font(22), fill=(40, 30, 50))
    cv.save(B + name)
F = '/mnt/project-files/art-v8/boards/'
make('10_參考對應_人偶.png', '人偶：參考 → 我們的人偶', [
    ('games_florence_gorogoa.jpg', (7, 7, 475, 350), 'Florence（遊戲）：單色大塊＋一種花紋'),
    ('games_florence_gorogoa.jpg', (483, 7, 951, 350), 'Florence：人物只用簡單形狀'),
    ('ojala_grid.jpg', (478, 7, 941, 361), 'Eiko Ojala：剪影切層，肢體相疊有高低'),
    ('gildersleeve_grid.jpg', (481, 427, 947, 820), 'Owen Gildersleeve：白色剪影站在層層紙上')],
    [(F + '02_人偶多款組合_v8.png', (60, 0, 460, 300), '高雄人偶：單色肢段＋一件花紋上衣'), (F + '02_人偶多款組合_v8.png', (60, 480, 460, 780), '阿姆斯特丹人偶：條紋與波紋上衣')],
    ['對應：Florence 的「一個主色＋一種花紋」→ 每個人只有上衣有花紋，肢段改單色；Ojala 的層次與陰影 → 部件各自有接觸陰影，整個人再投一次遠影；', 'Gildersleeve 的剪影站在層疊紙上 → 人偶用最乾淨的紙白邊與投影，從場景中跳出；關節鉚釘＝紙偶（手作感，也讓肢段接縫變成設計）。'])
make('11_參考對應_場景.png', '場景：參考 → 我們的場景', [
    ('games_sable_krz_unpacking.jpg', (7, 7, 475, 303), 'Sable：大色塊＋遠淡近濃'),
    ('games_sable_krz_unpacking.jpg', (7, 310, 475, 606), 'Kentucky Route Zero：只用幾個明度分層'),
    ('shibata_grid.jpg', (478, 405, 941, 795), 'Ayumi Shibata：層層鏤空，遠處更亮更淡'),
    ('ojala_grid.jpg', (478, 369, 941, 723), 'Eiko Ojala：同心撕口，視線被引到中心')],
    [(F + '05_高雄早晨街景_v8.png', (0, 0, 1600, 900), '高雄：天空 3 張紙、同心太陽、遠景淡青'), (F + '06_阿姆斯特丹運河_v8.png', (0, 0, 1600, 900), '阿姆斯特丹：遠排淡、近排深、拱橋當前景')],
    ['對應：Sable／KRZ 的「遠淡近濃」→ 遠景用霧化後的青灰，店面混 28% 紙白，人偶保持全飽和；Shibata 的層層疊紙 → 天空、遠景、店面、人行道各是一張紙；', 'Ojala 的同心結構 → 太陽做三層同心圓；窗戶是真的挖洞，露出底下的深色紙，產生內側陰影。'])
make('12_參考對應_色票.png', '色票：參考 → 我們的色票（v8）', [
    ('games_florence_gorogoa.jpg', (7, 7, 475, 350), 'Florence：粉底＋墨藍線，只有 2–3 色'),
    ('games_florence_gorogoa.jpg', (7, 357, 475, 700), 'Florence：青底＋黃，一個重點色'),
    ('matisse_grid.jpg', (7, 7, 475, 397), 'Matisse《Parakeet》：彩色多但每色一個形狀'),
    ('games_sable_krz_unpacking.jpg', (7, 7, 475, 303), 'Sable：天青對沙橘，互補色')],
    [('PALETTE', None, 'v8 色票：每張圖主色家族＋1 重點色'), (F + '06_阿姆斯特丹運河_v8.png', (0, 250, 1000, 700), '阿姆斯特丹：磚紅為主，只留 2 個重點色')],
    ['對應：舊版同時用粉青橘黃紅且飽和度相近 → v8 每個畫面只留一個主色家族（高雄＝桃／青，阿姆斯特丹＝磚紅），其餘退成中性紙色；', '阿姆斯特丹的實景照（參考圖：Commons 上 Fons Heijnsbroek CC0 等）是磚紅、深青綠、灰水——不是糖果色，所以把近排房子限制在磚紅與暗灰，只留芥黃與藍當重點。'])
make('13_參考對應_質感.png', '質感：參考 → 我們的紙面', [
    ('schwitters_amsterdam_grid.jpg', (7, 7, 475, 397), 'Kurt Schwitters（公有領域）：舊紙片疊貼'),
    ('schwitters_amsterdam_grid.jpg', (483, 7, 951, 397), 'Schwitters：矩形紙、邊緣不齊'),
    ('schwitters_amsterdam_grid.jpg', (958, 7, 1211, 397), 'Schwitters：花紋紙當局部'),
    ('ojala_1_texture.jpg', (200, 330, 760, 700), 'Eiko Ojala：紙厚度、軟投影、紙纖維')],
    [(F + '05_高雄早晨街景_v8.png', (40, 380, 500, 720), '高雄：店面、招牌、遮陽篷各是一張紙'), (F + '06_阿姆斯特丹運河_v8.png', (0, 600, 520, 900), '拱橋：磚紋、深色橋緣、內側陰影')],
    ['對應：Schwitters 的「矩形紙、邊緣直中帶不整齊」→ 切口以直線為主、只在轉角抖動（舊版整圈波浪）；Ojala 的軟遠影＋硬接觸影 → 每張紙兩層陰影；', '紙面做大尺度斑駁＋細纖維（斑駁只 2.8%，不髒）；亮緣在左上、暗緣在右下，統一光源。'])
make('14_參考對應_照片轉拼貼.png', '真實照片轉拼貼：參考 → 我們的抵達的一刻', [
    ('gildersleeve_grid.jpg', (7, 7, 473, 400), 'Owen Gildersleeve：照片臉孔變成多層色紙'),
    ('gildersleeve_grid.jpg', (481, 7, 947, 400), 'Gildersleeve：每一層是不同色紙'),
    ('gildersleeve_grid.jpg', (481, 427, 947, 820), 'Gildersleeve：同色系漸層，越深越外'),
    ('ojala_grid.jpg', (478, 369, 941, 723), 'Eiko Ojala：撕開的紙圈露出另一層')],
    [(F + '08_抵達的一刻四格_v8.png', (780, 40, 1480, 480), '② 撕開紙，露出真實鏡頭（照片保留原色）'), (F + '08_抵達的一刻四格_v8.png', (40, 530, 740, 970), '③ 鏡頭變成 5 層色紙（同色系＋兩個重點紙）')],
    ['對應：Gildersleeve 的「照片 → 依明暗切成同色系多層紙、每層加投影」→ 取代舊版 13 色最近色分類（髒、碎）；改為 5 層亮度紙＋飽和度重點紙（蝴蝶、傘保住顏色）；', 'Ojala 的撕口 → 紙圈露出鏡頭；人偶（保留原色貼紙）站在最上層。限制：細節仍會丟，因此 ② 先給原片、再用 0.3–0.5 秒轉成 ③。'])
print('ok')
