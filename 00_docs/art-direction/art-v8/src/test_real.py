import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from paper import *
import paper_real as R
from PIL import Image
def scene(fn):
    cv = Image.new('RGB', (620, 420), (246, 236, 214))
    fn(cv, [cut_poly([(20, 20), (600, 20), (600, 400), (20, 400)], amp=1.2, seed=1)], '#ffc59a', elev=4, seed=1)
    fn(cv, [cut_poly([(60, 150), (340, 150), (340, 380), (60, 380)], amp=1.2, seed=2)], '#12a99b', elev=9, seed=2,
       holes=[rrect_pts(100, 190, 180, 260, 5), rrect_pts(220, 190, 300, 260, 5)])
    fn(cv, [cut_poly([(380, 90), (560, 90), (560, 330), (380, 330)], amp=1.2, seed=3)], '#ff6b8e', elev=14, seed=3)
    fn(cv, [ellipse_pts(470, 120, 60, 60, 60)], '#ffd23f', elev=6, seed=4)
    return cv
a = scene(sheet); b = scene(R.sheet_real)
out = Image.new('RGB', (1240, 420)); out.paste(a, (0, 0)); out.paste(b, (620, 0)); out.save('/mnt/project-files/art-v8/versions/real_v2_compare.png')
# 放大 3x 邊角
z = Image.new('RGB', (1200, 400))
z.paste(a.crop((300, 120, 500, 253)).resize((600, 399), Image.LANCZOS), (0, 0)); z.paste(b.crop((300, 120, 500, 253)).resize((600, 399), Image.LANCZOS), (600, 0))
z.save('/mnt/project-files/art-v8/versions/real_v2_zoom.png')
