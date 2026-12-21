from td import *

def make_base(k_mul=(1.06,0.93,0.80), a_mul=(0.90,0.97,1.08)):
    cv = Image.new('RGB', (W, H), (240, 230, 210))
    kb = grade(backdrop('khh'), mul=k_mul, add=(6, 0, -6), sat=1.0)
    ab = grade(backdrop('ams'), mul=a_mul, add=(-4, 2, 8), sat=0.95)
    cv.paste(kb, (0, 0)); cv.paste(ab, (800, 0))
    # 地板
    sheet(cv, [[(0, 452), (800, 452), (800, 905), (0, 905)]], '#ecbf93', elev=0, seed=101, shadow=0.0, pattern=terrazzo, mott=0.05)
    sheet(cv, [[(800, 452), (1600, 452), (1600, 905), (800, 905)]], '#b79384', elev=0, seed=102, shadow=0.0, pattern=herringbone, mott=0.04)
    # 路緣（兩邊各一條較高的紙）
    sheet(cv, [[(-10, 436), (800, 436), (800, 468), (-10, 468)]], '#fbf0d8', elev=6, seed=103, shadow=0.8)
    sheet(cv, [[(800, 436), (1610, 436), (1610, 468), (800, 468)]], '#e6dccb', elev=6, seed=104, shadow=0.8)
    return cv

def light_wash(cv, k_sun=(40, 300), a_sun=(1560, 300)):
    cv = wash(cv, k_sun[0], k_sun[1] + 150, 900, (255, 196, 120), 0.30)
    cv = wash(cv, a_sun[0], a_sun[1] + 150, 800, (214, 224, 255), 0.22)
    return cv

def clip_half(mask, x0, x1):
    m = Image.new('L', mask.size, 0); m.paste(255, (int(x0), 0, int(x1), mask.height)); return ImageChops.multiply(mask, m)

def tape(cv, x=800, w=34, seed=7):
    r = random.Random(seed)
    def jag(y0, y1, side):
        pts = []
        for i in range(0, 8):
            pts.append((x + side * w / 2 + r.uniform(-3, 3), y0 + (y1 - y0) * i / 7))
        return pts
    left = [(x - w / 2 + r.uniform(-1.5, 1.5), y) for y in range(-10, H + 20, 20)]
    right = [(x + w / 2 + r.uniform(-1.5, 1.5), y) for y in range(H + 10, -20, -20)]
    poly = left + right
    sheet(cv, [poly], '#f3e7c8', elev=7, seed=r.randint(1, 99), shadow=0.9, mott=0.03)
    return cv
