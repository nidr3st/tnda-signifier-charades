"""把 v8 部件依 anchors.json 與骨架組成人偶（對照 runtime/avatar.js 的算法），回傳 RGBA 圖層與其左上角偏移。"""
import sys, os, math, json
sys.path.insert(0, os.path.dirname(__file__))
from paper import *
A = json.load(open('/mnt/project-files/collage-style/avatar-kit/anchors.json'))['slots']
S = 2
def D(a, l): return (math.sin(math.radians(a)) * l, math.cos(math.radians(a)) * l)
def add(p, v): return (p[0] + v[0], p[1] + v[1])
def body(o):
    H = (o.get('dx', 0), o.get('bob', 0)); up = D(180 + o.get('lean', 0), 0.30); neck = add(H, up); perp = D(90 + o.get('lean', 0), 1)
    sh = lambda s: add(neck, (perp[0] * 0.12 * s, perp[1] * 0.12 * s)); hip = lambda s: add(H, (0.07 * s, 0))
    head = add(neck, (o.get('headx', 0), -0.12))
    def arm(s, ang): a = sh(s); e = add(a, D(ang[0], 0.17)); w = add(e, D(ang[1], 0.16)); return a, e, w
    def leg(s, g):
        h = hip(s); lf = g[2] if len(g) > 2 else 0; k = add(h, D(g[0], 0.22 * (1 - 0.35 * lf))); n = add(k, D(g[1], 0.22 * (1 - 0.25 * lf))); return h, k, n
    L = arm(-1, o['arms']['L']); R = arm(1, o['arms']['R']); lL = leg(-1, o['legs']['L']); lR = leg(1, o['legs']['R'])
    return dict(head=head, neck=neck, shL=L[0], elL=L[1], wrL=L[2], shR=R[0], elR=R[1], wrR=R[2], hipL=lL[0], knL=lL[1], anL=lL[2], hipR=lR[0], knR=lR[1], anR=lR[2])
POSES = {
 'umb': lambda: body(dict(lean=4, arms=dict(L=[-10, -6], R=[150, 172]), legs=dict(L=[-14, -2, 0], R=[16, 4, 0.4]))),
 'buy': lambda: body(dict(lean=8, arms=dict(L=[-25, -165], R=[104, 128]), legs=dict(L=[-6, -2], R=[6, 2]))),
 'wait': lambda: body(dict(arms=dict(L=[-6, -3], R=[18, 150]), legs=dict(L=[-4, 0, 0], R=[4, 0, 0]))),
 'cheer': lambda: body(dict(lean=-3, arms=dict(L=[-150, -170], R=[150, 170]), legs=dict(L=[-8, -2], R=[8, 2]))),
}
def put(layer, im, a, P, ang, s):
    c, sn = math.cos(ang), math.sin(ang)
    co = (2 * c / s, 2 * sn / s, 2 * (a[0] - (c * P[0] + sn * P[1]) / s), -2 * sn / s, 2 * c / s, 2 * (a[1] + (sn * P[0] - c * P[1]) / s))
    t = im.transform(layer.size, Image.AFFINE, co, resample=Image.BICUBIC)
    layer.alpha_composite(t)
def seg(layer, im, a0, a1, P0, P1):
    dx, dy = P1[0] - P0[0], P1[1] - P0[1]; L = math.hypot(dx, dy) or 1; l0 = math.hypot(a1[0] - a0[0], a1[1] - a0[1]); s = L / l0
    ang = math.atan2(dy, dx) - math.atan2(a1[1] - a0[1], a1[0] - a0[0]); put(layer, im, a0, P0, ang, s)
def figure(root, city, cfg, joints, unit=400, size=(900, 1000), origin=(450, 330), U=1.0, prop_behind=False):
    """joints 單位＝身高；unit＝px。回傳 RGBA 圖層（size），人偶髖部中心在 origin。"""
    J = {k: (origin[0] + v[0] * unit, origin[1] + v[1] * unit) for k, v in joints.items()}
    ld = lambda slot, v: Image.open(f'{root}/parts/{"shared" if slot=="prop" else city}/{slot}_{v}.png').convert('RGBA')
    P = {s: ld(s, cfg.get({'upperarm': 'arm', 'forearm': 'arm', 'thigh': 'leg', 'shin': 'leg'}.get(s, s), 1)) for s in ['head', 'hat', 'torso', 'upperarm', 'forearm', 'hand', 'thigh', 'shin', 'foot']}
    if cfg.get('prop'): P['prop'] = ld('prop', cfg['prop'])
    a = lambda s, k: A[s]['anchors'][k]; mid = lambda p, q: ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
    lay = Image.new('RGBA', size, (0, 0, 0, 0))
    for Sd in 'RL':
        hip, kn, an = J['hip' + Sd], J['kn' + Sd], J['an' + Sd]
        seg(lay, P['shin'], a('shin', 'top'), a('shin', 'ankle'), kn, an); seg(lay, P['thigh'], a('thigh', 'top'), a('thigh', 'knee'), hip, kn); put(lay, P['foot'], a('foot', 'ankle'), an, 0, U)
    if 'prop' in P and prop_behind: put(lay, P['prop'], a('prop', 'grip'), J['wrR'], 0, U)
    sh = mid(J['shL'], J['shR']); hp = mid(J['hipL'], J['hipR'])
    seg(lay, P['torso'], mid(a('torso', 'shoulderL'), a('torso', 'shoulderR')), mid(a('torso', 'hipL'), a('torso', 'hipR')), sh, hp)
    for Sd in 'LR':
        seg(lay, P['upperarm'], a('upperarm', 'top'), a('upperarm', 'bottom'), J['sh' + Sd], J['el' + Sd]); seg(lay, P['forearm'], a('forearm', 'top'), a('forearm', 'wrist'), J['el' + Sd], J['wr' + Sd])
        ang = math.atan2(J['wr' + Sd][1] - J['el' + Sd][1], J['wr' + Sd][0] - J['el' + Sd][0]) - math.pi / 2; put(lay, P['hand'], a('hand', 'wrist'), J['wr' + Sd], ang, U)
    if 'prop' in P and not prop_behind: put(lay, P['prop'], a('prop', 'grip'), J['wrR'], 0, U)
    ha = math.atan2(J['head'][1] - J['neck'][1], J['head'][0] - J['neck'][0]) + math.pi / 2
    HS = cfg.get('headScale', 1.0)
    put(lay, P['head'], a('head', 'center'), J['head'], ha, U * HS); put(lay, P['hat'], a('hat', 'headCenter'), J['head'], ha, U * HS)
    return lay
def cast(canvas, lay, pos, elev=10, strength=0.34, color=(24, 16, 40)):
    """整個人偶的遠投陰影（全身一次，不是每片各自）。"""
    al = lay.split()[3]
    sh = Image.new('L', al.size, 0); sh.paste(al, (int(elev * 0.9), int(elev * 1.5))); sh = sh.filter(ImageFilter.GaussianBlur(elev * 0.9)).point(lambda v: int(v * strength))
    L = Image.merge('RGBA', (Image.new('L', lay.size, color[0]), Image.new('L', lay.size, color[1]), Image.new('L', lay.size, color[2]), sh))
    reg = canvas.crop((*pos, pos[0] + lay.width, pos[1] + lay.height)).convert('RGBA'); reg = Image.alpha_composite(reg, L); reg = Image.alpha_composite(reg, lay)
    canvas.paste(reg.convert('RGB'), pos)
