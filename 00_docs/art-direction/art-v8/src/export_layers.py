"""把場景每張紙記錄成 RGBA 圖層（遮罩＋紙面色）供 Blender 疊層打光。"""
import sys, os, json; sys.path.insert(0, os.path.dirname(__file__))
import paper as P, paper_real as R
from PIL import Image
OUT = '/tmp/layers'; os.makedirs(OUT, exist_ok=True)
rec = []
def rec_place(canvas, mask, fill, elev=6, origin=(0, 0), seed=1, **kw):
    i = len(rec); f = fill.convert('RGB'); m = mask
    bb = m.getbbox()
    if not bb: return canvas
    im = Image.merge('RGBA', (*f.crop(bb).split(), m.crop(bb)))
    fn = f'{OUT}/l{i:04d}.png'; im.save(fn)
    rec.append(dict(file=fn, x=origin[0] + bb[0], y=origin[1] + bb[1], w=bb[2] - bb[0], h=bb[3] - bb[1], elev=elev))
    return canvas
R.place_real = rec_place
import scene_khh as S
S.sheet = R.sheet_real
S.ROOT = '/mnt/project-files/art-v8/avatar-kit-v9'
# figure/cast 直接畫在畫布上：另存「人偶層」再疊
def paper_wrap(w, h, c, seed=1, mott=0.028, fiber=0.03):
    im = R.paper_real(w, h, c, seed, mott)
    if (w, h) == (1600, 900): im.save(OUT + '/base.png')
    return im
S.paper = paper_wrap
from PIL import ImageDraw
def text_rec(canvas, xy, s, size, color='#1b2a5a', anchor='la'):
    i = len(rec)
    im = Image.new('RGBA', (1600, 900), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text(xy, s, font=P.font(size), fill=P.hexc(color) if isinstance(color, str) else color, anchor=anchor)
    bb = im.getbbox()
    if not bb: return
    fn = f'{OUT}/l{i:04d}.png'; im.crop(bb).save(fn)
    rec.append(dict(file=fn, x=bb[0], y=bb[1], w=bb[2] - bb[0], h=bb[3] - bb[1], elev=0.6, text=True))
S.textline = text_rec
S.build('/tmp/layers_flat.png', avatar=False)
json.dump(rec, open(OUT + '/layers.json', 'w'))
print(len(rec), 'layers')
