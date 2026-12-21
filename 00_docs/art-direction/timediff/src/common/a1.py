import sys; sys.path.insert(0,'/tmp/td3/src')
from stage import *
ver = sys.argv[1] if len(sys.argv)>1 else 'v1'
cv = make_base()
cv = light_wash(cv)
# --- 物件 ---
objsK=[]; objsA=[]
# 先收集遮罩：用暫時畫布畫物件取得遮罩，再依序正式貼（先影後物）
def build_objects(cv):
    res=[]
    res.append(('K', scooter(cv, 80, 800, 1.15), 800))
    res.append(('K', soy_cup(cv, 345, 650, 0.95), 650))
    res.append(('K', parasol(cv, 640, 700, 0.9), 700))
    res.append(('A', lamp(cv, 905, 672, 0.9), 672))
    res.append(('A', bike(cv, 1250, 806, 1.05), 806))
    res.append(('A', tulip_bucket(cv, 1470, 690, 1.0), 690))
    return res
tmp = cv.copy()
tmpobjs = build_objects(tmp)
# 人偶
kc = dict(head=1, hat=1, torso=1, arm=1, leg=1, hand=1, foot=1, prop=0)
ac = dict(head=1, hat=1, torso=1, arm=1, leg=1, hand=1, foot=1, prop=0)
kj = pose([-8,-4],[20,12]); aj = pose([-20,-12],[8,4])
kl, kpos, kmask = avatar(tmp, 'khh', kc, kj, (500, 760), unit=300)
al_, apos, amask = avatar(tmp, 'ams', ac, aj, (1090, 740), unit=300)
# --- 影子 ---
LK=(2.0,0.62); LA=(-1.5,0.62)
shadow_layer_K = Image.new('L', cv.size, 0); shadow_layer_A = Image.new('L', cv.size, 0)
for side,o,by in tmpobjs:
    L = LK if side=='K' else LA
    s = ground_shadow(o.mask, by, L[0], L[1])
    if side=='K': shadow_layer_K = ImageChops.lighter(shadow_layer_K, clip_half(s, 0, 800))
    else: shadow_layer_A = ImageChops.lighter(shadow_layer_A, clip_half(s, 800, 1600))
sk = ground_shadow(kmask, 760, *LK); sa = ground_shadow(amask, 740, *LA)
shadow_layer_K = ImageChops.lighter(shadow_layer_K, clip_half(sk,0,800)); shadow_layer_A = ImageChops.lighter(shadow_layer_A, clip_half(sa,800,1600))
cv = apply_shadow(cv, shadow_layer_K, (80, 38, 62), 0.80, seed=1)
cv = apply_shadow(cv, shadow_layer_A, (34, 52, 100), 0.80, seed=2)
cv = rim_of(shadow_layer_K, cv, amt=0.18); cv = rim_of(shadow_layer_A, cv, amt=0.18)
# --- 正式貼物件（依 by 排序）---
res = build_objects(cv)
paste_avatar(cv, kl, kpos); paste_avatar(cv, al_, apos)
cv = tape(cv)
chip(cv, (28, 24), '高雄  15:30', (47, 95, 168))
chip(cv, (1600-28-230, 24), '阿姆斯特丹  08:30', (184, 79, 22))
frame_out(cv, f'/tmp/td3/ver/A1_{ver}.png')
