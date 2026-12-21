import sys, os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, '..', 'boards'); KIT = os.path.join(HERE, '..', 'avatar-kit-v8')
sys.path.insert(0, HERE)
import parts; parts.build_all(KIT)
import scene_khh, scene_ams, cards, arrival
from pose import *
scene_khh.build(f'{B}/05_高雄早晨街景_v8.png'); scene_ams.build(f'{B}/06_阿姆斯特丹運河_v8.png')
cards.board(f'{B}/07_片段卡_v8.png'); arrival.board(f'{B}/08_抵達的一刻四格_v8.png', f'{B}/06_阿姆斯特丹運河_v8.png')
W, H = 1500, 960
cv = paper(W, H, '#efe6d2', 2, mott=0.02)
cfgs = [('khh', dict(head=1, hat=1, torso=1, arm=1, leg=1, hand=1, foot=1, prop=1), 'umb'), ('khh', dict(head=3, hat=2, torso=2, arm=2, leg=2, hand=2, foot=2, prop=2), 'buy'), ('khh', dict(head=2, hat=3, torso=3, arm=3, leg=3, hand=3, foot=3, prop=4), 'wait'),
        ('ams', dict(head=1, hat=1, torso=1, arm=1, leg=1, hand=1, foot=1, prop=3), 'buy'), ('ams', dict(head=2, hat=2, torso=2, arm=2, leg=2, hand=2, foot=2, prop=1), 'umb'), ('ams', dict(head=4, hat=3, torso=4, arm=4, leg=4, hand=3, foot=4, prop=5), 'cheer')]
for i, (city, cfg, pose) in enumerate(cfgs):
    lay = figure(KIT, city, dict(cfg, headScale=1.22), POSES[pose](), unit=330, size=(500, 480), origin=(250, 220), U=0.85)
    cast(cv, lay, ((i % 3) * 500, (i // 3) * 480), elev=8)
cv.save(f'{B}/02_人偶多款組合_v8.png')
