from world import *

def host_clip(side, m):
    return clip_half(m, 0, 800) if side == 'K' else clip_half(m, 800, 1600)

def render2(own, guests, avs, LK, LA, seam='stitch', base=None, strength=0.82, tints=((80, 38, 62), (34, 52, 100)), guest_strength=None, extra_pre=None, extra=None, chips=True, own_shadows=True, avatar_guest_shadow=True):
    """own: [(side, fn, x, by, s)] 真的站著的物件；guests: [(host_side, fn, x, by, s, owner_side)] 只留影子的訪客。
    avs: [(side, city, cfg, joints, foot, unit)]；avatar 會在『對方街上』留下影子（avatar_guest_shadow）。"""
    if base is None: base = light_wash(make_base())
    tmp = base.copy(); own_items = []; guest_items = []
    for side, fn, x, by, s in own: own_items.append((side, fn(tmp, x, by, s), by))
    for host, fn, x, by, s, owner in guests: guest_items.append((host, fn(tmp, x, by, s), by, owner))
    avs_items = []
    for side, city, cfg, joints, foot, unit in avs:
        lay, pos, mask = avatar(tmp, city, cfg, joints, foot, unit); avs_items.append((side, lay, pos, mask, foot[1], foot, city, cfg, joints, unit))
    cv = base
    if seam == 'tape': cv = tape(cv)
    L = {'K': LK, 'A': LA}
    plum = Image.new('L', cv.size, 0); indigo = Image.new('L', cv.size, 0)
    def add(owner, m):
        nonlocal plum, indigo
        if owner == 'K': plum = ImageChops.lighter(plum, m)
        else: indigo = ImageChops.lighter(indigo, m)
    if own_shadows:
        for side, o, by in own_items: add(side, host_clip(side, ground_shadow(o.mask, by, *L[side])))
        for side, lay, pos, mask, by, *_ in avs_items: add(side, host_clip(side, ground_shadow(mask, by, *L[side])))
    for host, o, by, owner in guest_items: add(owner, host_clip(host, ground_shadow(o.mask, by, *L[host])))
    cv = apply_shadow(cv, plum, tints[0], strength, seed=1)
    cv = apply_shadow(cv, indigo, tints[1], strength, seed=2)
    cv = rim_of(plum, cv, amt=0.16); cv = rim_of(indigo, cv, amt=0.16)
    if extra_pre: cv = extra_pre(cv)
    order = [(by, 'o', (fn, x, by, s)) for (side, fn, x, by, s) in own] + [(a[4], 'a', (a[1], a[2])) for a in avs_items]
    order.sort(key=lambda t: t[0])
    for by, kind, d in order:
        if kind == 'o': d[0](cv, d[1], d[2], d[3])
        else: paste_avatar(cv, d[0], d[1])
    if seam == 'stitch': cv = crease(cv); cv = stitches(cv)
    if extra: cv = extra(cv)
    if chips:
        chip(cv, (28, 24), '高雄  15:30', (47, 95, 168)); chip(cv, (1600 - 28 - 230, 24), '阿姆斯特丹  08:30', (184, 79, 22))
    return cv, plum, indigo, avs_items, own_items, guest_items

def ghost_blend(cv, gimg, mask, alpha=0.55, white=0.45):
    a = np.asarray(cv, np.float32); g = np.asarray(gimg.convert('RGB'), np.float32)
    g = g * (1 - white) + np.array([255, 250, 238], np.float32) * white
    m = np.asarray(mask.filter(ImageFilter.GaussianBlur(0.6)), np.float32)[..., None] / 255 * alpha
    return Image.fromarray(np.clip(a * (1 - m) + g * m, 0, 255).astype(np.uint8))

def fly_piece(cv, shadow_mask, angle, shift, color, elev=16, seed=1, scale=1.0, center=None):
    bb = shadow_mask.getbbox(); cx, cy = center or ((bb[0] + bb[2]) / 2, (bb[1] + bb[3]) / 2)
    m = shadow_mask.point(lambda v: 255 if v > 110 else 0)
    if scale != 1.0:
        w, h = m.size; m = m.transform((w, h), Image.AFFINE, (1 / scale, 0, cx - cx / scale, 0, 1 / scale, cy - cy / scale), resample=Image.BICUBIC)
    m = m.rotate(angle, center=(cx, cy), resample=Image.BICUBIC, translate=shift)
    fill = Image.new('RGB', m.size, color)
    fill = R.paper_real(m.size[0], m.size[1], color, seed=seed, mott=0.04)
    R.place_real(cv, m, fill, elev=elev, seed=seed, shadow=1.0)
    return cv, m
