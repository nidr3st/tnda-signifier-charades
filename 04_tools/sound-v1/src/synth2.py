"""sound-v1 第三版：牌的力道變體、多時段環境聲（含遠近與左右移動）
用法: python3 synth2.py <wav資料夾>   （會覆蓋 01/02/11/12 系列，其餘沿用 synth.py 的輸出）
"""
import sys, os
out_dir = sys.argv[1]
sys.argv = [sys.argv[0], out_dir, "2"]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import synth as S
from synth import SR, white, pink, bp, lp, hp, adsr, place, reverb, crackle, smooth_rand, t_, norm, make_loop, chirp, babble

R = np.random.default_rng(2024)
S.rng = R  # 讓 synth 內部用同一個亂數源


# ====== 一、牌：力道與細節 ======
def contact_noise(sec, lo, hi, level, grain):
    """紙面摩擦：細沙聲 × 手指推動的不規則起伏"""
    n = int(sec * SR)
    base = bp(white(sec), lo, hi)
    env = smooth_rand(sec, grain) ** 1.5
    return base * env * level


def landing(force, sec=0.4):
    """落桌：低頻身體 + 桌面共鳴 + 短促拍擊，全部隨力道縮放"""
    n = int(sec * SR)
    t = np.arange(n) / SR
    f = force
    body = np.sin(2 * np.pi * (270 + 150 * f) * (1 + 0.4 * np.exp(-t * 40)) * t) * adsr(n, 0.002, 0.02 + 0.03 * f) * (f ** 1.6) * 1.0
    modes = (np.sin(2 * np.pi * 330 * t) * np.exp(-t / 0.05) + 0.6 * np.sin(2 * np.pi * 560 * t) * np.exp(-t / 0.035)) * (f ** 1.8) * 0.25
    slap = lp(white(sec), 1500 + 2500 * f) * adsr(n, 0.0006, 0.006 + 0.01 * f) * (f ** 1.2) * 0.9
    edge = bp(white(sec), 2500, 7000) * adsr(n, 0.0004, 0.004) * (f ** 1.0) * 0.18
    return body + modes + slap + edge


def card_place_v(force=0.5, slide=0.08, seed=0):
    """放牌：指尖一點摩擦（滑到位）→ 落桌 → 紙邊微微彈動"""
    S.rng = np.random.default_rng(500 + seed)
    sec = 0.7
    n = int(sec * SR)
    x = np.zeros(n)
    sl = contact_noise(slide, 900, 4500, 0.35 * (0.5 + force), 22) * np.hanning(int(slide * SR))
    place(x, sl, 0.0)
    at = slide * 0.85
    place(x, landing(force), at)
    # 紙落後的小回彈與沙聲（越用力越多）
    k = crackle(0.22, 60 + 160 * force, decay=0.07, lo=1500, hi=6500) * (0.12 + 0.3 * force)
    place(x, k, at + 0.012)
    x = reverb(x, 0.28, 0.1, 4500)
    return x


def card_flip_v(speed=0.4, seed=0):
    """翻牌：指尖捻起一角（摩擦）→ 紙在空中弧形翻過（輕氣流、邊緣小顫）→ 輕落。
    speed 0.2 很輕柔 .. 0.8 俐落。"""
    S.rng = np.random.default_rng(900 + seed)
    r = np.random.default_rng(900 + seed)
    dur = 0.55 - 0.3 * speed
    sec = dur + 0.5
    n = int(sec * SR)
    x = np.zeros(n)
    # 1 捻起：短而細的摩擦，逐漸增強
    pick = contact_noise(0.09, 1500, 6000, 0.32, 30) * np.linspace(0.2, 1, int(0.09 * SR))
    place(x, pick, 0.0)
    # 2 空中：寬頻低音量氣流，中心頻率由低到高再回，並帶紙邊顫動
    m = int(dur * SR)
    t = np.arange(m) / SR
    lo_v, hi_v = bp(white(dur), 500, 2200), bp(white(dur), 2200, 6500)
    mix = np.clip(np.sin(np.pi * t / dur), 0, 1)
    air = (lo_v * (1 - mix) + hi_v * mix) * np.sin(np.pi * t / dur) ** 1.4 * (0.14 + 0.18 * speed)
    flutter = bp(white(dur), 1800, 5500) * smooth_rand(dur, 38) ** 3 * np.sin(np.pi * t / dur) * (0.12 + 0.1 * speed)
    place(x, air + flutter, 0.05)
    # 3 落下：很輕，離散觸桌
    place(x, landing(0.16 + 0.22 * speed), 0.05 + dur * 0.92)
    place(x, crackle(0.15, 60, decay=0.05, lo=1500, hi=6000) * 0.1, 0.05 + dur * 0.95)
    x = reverb(x, 0.28, 0.1, 4500)
    return x


# ====== 二、環境聲工具：距離、左右、移動 ======
class Scene:
    def __init__(self, sec):
        self.sec = sec
        self.n = int(sec * SR)
        self.L = np.zeros(self.n)
        self.R = np.zeros(self.n)

    def bed(self, x, width=0.0, g=1.0):
        """鋪底：width>0 時左右用不同的相位（寬聲場）"""
        x = x * g
        self.L += x
        if width > 0:
            # 左右去相關：用時間反轉的副本，不用延遲（延遲相加成單聲道會產生梳狀濾波、聽起來悶）
            c = max(0.0, 1 - 0.6 * width)
            self.R += c * x + np.sqrt(1 - c * c) * np.flip(x)
        else:
            self.R += x

    def src(self, sig, at, pan0=0.0, pan1=None, dist=0.3, g=1.0):
        """放一個聲源：dist 0 近 .. 1 遠（遠＝較小、較悶、較多混響）；pan 可移動"""
        if pan1 is None:
            pan1 = pan0
        # 遠近在單喇叭下也要明顯：音量、明亮度、乾濕比三者一起拉開
        sig = sig * g / (1 + 9.0 * dist ** 1.3)
        sig = lp(sig, 14000 - 12000 * dist ** 0.6, 2) if dist > 0.05 else sig
        if dist > 0.25:
            sig = reverb(sig, 0.8 + 1.2 * dist, 0.1 + 0.65 * dist, 3000, pre=0.02 * dist)
        i = int(at * SR)
        e = min(self.n, i + len(sig))
        m = e - i
        if m <= 0:
            return
        pan = np.linspace(pan0, pan1, m)
        a = (pan + 1) * np.pi / 4
        self.L[i:e] += sig[:m] * np.cos(a)
        self.R[i:e] += sig[:m] * np.sin(a)

    def stereo_src(self, st, at, g=1.0):
        i = int(at * SR)
        e = min(self.n, i + len(st))
        m = e - i
        self.L[i:e] += st[:m, 0] * g
        self.R[i:e] += st[:m, 1] * g

    def render(self, rms=-30):
        st = np.stack([make_loop(self.L, 2.0), make_loop(self.R, 2.0)], axis=1)
        return st


def cicada(sec, level=1.0):
    n = int(sec * SR)
    t = np.arange(n) / SR
    carrier = bp(white(sec), 3800, 7800, 2)
    am = (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 55 * t))) * 0.6 + 0.4
    swell = smooth_rand(sec, 0.25) ** 1.2
    return carrier * am * swell * level


def crickets(sec, level=1.0):
    """蟋蟀：每隻在不規則的間隔發出 3 到 4 下短促的脈衝串，音高略有抖動，不是持續的單音"""
    n = int(sec * SR)
    out = np.zeros(n)
    for f0 in (4100, 4350, 4600, 4800):
        tt = R.uniform(0, 1.0)
        while tt < sec - 0.5:
            f = f0 * R.uniform(0.98, 1.02)
            for k in range(int(R.integers(3, 5))):
                m = int(0.035 * SR)
                t = np.arange(m) / SR
                p = np.sin(2 * np.pi * f * (1 + 0.01 * np.sin(2 * np.pi * 90 * t)) * t) * np.hanning(m) ** 0.8
                place(out, p * R.uniform(0.6, 1.0), tt + k * 0.055)
            tt += R.uniform(0.8, 2.4)
    return out * level


def tram_bell():
    sec = 1.3
    t = t_(sec)
    x = np.zeros(len(t))
    for k in range(5):
        for f, a in ((1750, 1), (2790, 0.4)):
            x += np.sin(2 * np.pi * f * t) * a * np.exp(-((t - k * 0.2) % 0.2 + 0.001) / 0.03) * ((t >= k * 0.2) & (t < k * 0.2 + 0.2)) * (0.5 if k % 2 else 1.0)
    return x


def boat_engine(sec=6.0):
    n = int(sec * SR)
    t = np.arange(n) / SR
    f = 24 + 2 * np.sin(2 * np.pi * 0.4 * t)
    ph = np.cumsum(f) / SR
    x = sum(np.sin(2 * np.pi * h * ph) * a for h, a in ((1, 1), (2, 0.9), (3, 0.5), (5, 0.25)))
    x = np.tanh(x * 1.5)
    x = lp(x, 400) + lp(white(sec), 700) * 0.05
    return x * np.sin(np.pi * t / sec) ** 1.2


def cobble_steps(sec=4.0, tempo=0.55):
    n = int(sec * SR)
    out = np.zeros(n)
    k = 0
    tt = 0.0
    while tt < sec - 0.1:
        c = bp(white(0.06), 800, 4000) * adsr(int(0.06 * SR), 0.0004, 0.008) + np.sin(2 * np.pi * 180 * t_(0.06)) * adsr(int(0.06 * SR), 0.001, 0.012) * 0.3
        place(out, c * (0.8 if k % 2 else 1.0), tt)
        tt += tempo * R.uniform(0.92, 1.08)
        k += 1
    return out


def bike_pass(sec=3.2):
    n = int(sec * SR)
    out = np.zeros(n)
    tk = lp(white(sec), 1200) * 0.012 * np.sin(np.pi * np.linspace(0, 1, n))
    for tt in np.arange(0, sec, 0.07):
        c = lp(white(0.01), 3500) * adsr(int(0.01 * SR), 0.0004, 0.003)
        place(out, c, tt)
    out = lp(out, 2500) * 0.16 * np.sin(np.pi * np.linspace(0, 1, n))
    return out + tk


def horn(f0, dur=2.2):
    t = t_(dur)
    h = (np.sin(2 * np.pi * f0 * t) + 0.7 * np.sin(2 * np.pi * f0 * 1.26 * t) + 0.3 * np.sin(2 * np.pi * f0 * 2 * t))
    h *= np.minimum(t / 0.3, 1) * np.minimum((dur - t) / 0.7, 1)
    return lp(h, 800) * 0.35


def sparrows(sc, times, dist=0.4):
    for at in times:
        pn = R.uniform(-0.8, 0.8)
        for k in range(int(R.integers(3, 7))):
            c = chirp(R.uniform(3200, 4800), R.uniform(2500, 5200), R.uniform(0.04, 0.09), 0.02) * 0.07
            sc.src(c, at + k * R.uniform(0.1, 0.22), pn, pn + R.uniform(-0.1, 0.1), dist * R.uniform(0.7, 1.3))


def scooters(sc, specs):
    for at, p0, p1, fb, dist in specs:
        s = S.scooter_pass(3.8, p0, p1, fb)
        mono = s.sum(axis=1)
        sc.src(mono * 1.6, at, p0, p1, dist)


# ====== 三、八個環境場景 ======
def khh_morning(sec=20):  # 早：早餐店人聲、機車多、麻雀
    sc = Scene(sec)
    sc.bed(lp(pink(sec), 450) * 0.25, 0.5)
    sc.bed(babble(sec, 300, 2000) * 0.2, 1.0)
    sparrows(sc, (0.8, 4.5, 7.4, 12.2, 17.5))
    scooters(sc, ((2.0, -0.9, 0.9, 62, 0.15), (7.0, 0.9, -0.9, 71, 0.3), (11.5, -0.6, 0.8, 58, 0.5), (15.5, 0.8, -0.7, 66, 0.2)))
    # 遠處餐具與鐵板
    for at in (3.3, 9.1, 14.4):
        c = bp(white(0.05), 2500, 8000) * adsr(int(0.05 * SR), 0.0003, 0.012)
        sc.src(c * 0.5, at, R.uniform(-0.7, 0.7), dist=0.5)
    return sc.render()


def khh_noon(sec=20):  # 午：蟬、悶熱、冷氣低頻、遠處車流
    sc = Scene(sec)
    sc.bed(lp(pink(sec), 300) * 0.3, 0.5)
    sc.bed(bp(pink(sec), 500, 3000) * 0.07 * (0.6 + 0.4 * smooth_rand(sec, 0.1)), 1.5)  # 遠車流
    cic = cicada(sec) * 0.11
    sc.src(cic, 0, -0.7, -0.4, 0.45)
    sc.src(cicada(sec) * 0.1, 0, 0.8, 0.6, 0.6)
    scooters(sc, ((4.0, -0.8, 0.8, 60, 0.45), (13.0, 0.8, -0.8, 68, 0.6)))
    sc.src(bp(pink(sec), 100, 200) * 0.25, 0, 0.0, 0.0, 0.1)  # 冷氣室外機低鳴
    for at in (8.2,):
        sc.src(horn(120) * 0.6, at, -0.3, 0.3, 0.85)
    return sc.render()


def khh_evening(sec=20):  # 傍晚：港邊、船、海風、下班車流
    sc = Scene(sec)
    sc.bed(lp(pink(sec), 380) * 0.22, 0.8)
    sc.bed(bp(pink(sec), 150, 1200) * 0.07 * (0.4 + 0.6 * smooth_rand(sec, 0.2)), 2.0)  # 風浪
    sc.src(horn(116) * 1.0, 3.0, -0.6, -0.2, 0.7)
    sc.src(horn(98) * 1.0, 13.5, 0.7, 0.4, 0.8)
    sc.src(boat_engine(7.0), 6.5, 0.9, -0.9, 0.55, 1.2)
    scooters(sc, ((1.5, -0.9, 0.9, 64, 0.3), (9.8, 0.8, -0.8, 72, 0.25), (16.0, -0.7, 0.7, 60, 0.4)))
    sparrows(sc, (5.0, 17.5), 0.7)
    sc.bed(babble(sec, 300, 1800) * 0.06, 1.0)
    return sc.render()


def khh_night(sec=20):  # 半夜／清晨：安靜、蟲鳴、偶爾一台機車
    sc = Scene(sec)
    sc.bed(lp(pink(sec), 250) * 0.15, 0.3)
    sc.src(crickets(sec) * 0.35, 0, -0.8, -0.6, 0.4)
    sc.src(crickets(sec) * 0.3, 0, 0.7, 0.8, 0.5)
    sc.src(S.scooter_pass(3.8, -0.9, 0.9, 61).sum(axis=1) * 1.2, 8.0, -0.9, 0.9, 0.7)
    sc.src(horn(110) * 0.7, 15.0, 0.5, 0.3, 0.95)
    sc.src(bp(pink(sec), 100, 180) * 0.2, 0, 0.1, 0.1, 0.2)  # 冰箱／變壓器低鳴
    return sc.render()


def ams_morning(sec=20):  # 早：運河、腳踏車通勤、教堂鐘
    sc = Scene(sec)
    w = S.water_lap(sec)
    sc.bed(w * 0.8, 2.0)
    sc.bed(lp(pink(sec), 600) * 0.05, 1.0)
    notes = [(2.5, 392), (4.2, 494), (6.0, 587), (8.0, 392)]
    for at, f in notes:
        sc.src(lp(S.carillon_bell(f), 4500) * 0.7, at, 0.5, 0.5, 0.8)
    for at, p0, p1 in ((5.0, -0.9, 0.9), (10.5, 0.9, -0.8), (15.0, -0.7, 0.9), (18.0, 0.8, -0.8)):
        sc.src(bike_pass(3.2), at, p0, p1, R.uniform(0.2, 0.45))
    sc.src(S.bike_bell() * 0.5, 10.2, -0.4, -0.4, 0.4)
    for at in (3.0, 12.0):
        for k, (a, b2, d) in enumerate(((1900, 1500, 0.35), (1700, 1250, 0.5))):
            sc.src(chirp(a, b2, d, 0.03) * 0.1, at + k * 0.5, -0.3, 0.6, 0.55)
    return sc.render()


def ams_noon(sec=20):  # 午：市集、電車、遠處人聲
    sc = Scene(sec)
    sc.bed(babble(sec, 250, 2200) * 0.26, 1.5)
    sc.bed(lp(pink(sec), 500) * 0.12, 1.0)
    sc.src(tram_bell() * 0.7, 4.5, -0.9, -0.2, 0.5)
    sc.src(tram_bell() * 0.7, 14.0, 0.9, 0.2, 0.55)
    sc.src(lp(pink(5.0), 350) * 0.3 * np.sin(np.pi * np.linspace(0, 1, 5 * SR)), 4.0, -0.9, 0.9, 0.5)  # 電車駛過低頻
    for at, p0, p1 in ((8.0, 0.8, -0.8), (17.0, -0.8, 0.8)):
        sc.src(bike_pass(3.2), at, p0, p1, 0.35)
    for at in (11.0,):
        sc.src(S.bike_bell() * 0.5, at, 0.3, 0.3, 0.5)
    sc.src(lp(S.carillon_bell(440), 4500) * 0.6, 12.0, 0.6, 0.6, 0.85)
    return sc.render()


def ams_evening(sec=20):  # 傍晚：河岸露天座、教堂鐘、海鷗
    sc = Scene(sec)
    sc.bed(S.water_lap(sec) * 0.5, 2.0)
    sc.bed(babble(sec, 300, 1700) * 0.12, 1.2)
    seq = [(1.0, 523), (2.4, 659), (3.8, 784), (5.2, 659), (6.6, 523), (9.4, 587), (10.8, 698), (12.2, 880)]
    for at, f in seq:
        sc.src(lp(S.carillon_bell(f), 5000) * 0.8, at, -0.5, -0.5, 0.65)
    for at in (3.0, 8.0, 15.5, 17.0):
        for k in range(3):
            sc.src(chirp(2100 + R.uniform(-100, 100), 1600, R.uniform(0.25, 0.5), 0.03) * 0.1, at + k * 0.55, 0.6, -0.3, R.uniform(0.35, 0.7))
    sc.src(boat_engine(8.0) * 0.5, 9.0, 0.9, -0.9, 0.6)
    for at, p0, p1 in ((14.0, -0.9, 0.8),):
        sc.src(bike_pass(3.2), at, p0, p1, 0.4)
    return sc.render()


def ams_night(sec=20):  # 夜：近乎安靜、水聲、鞋底踩石板、遠處鐘
    sc = Scene(sec)
    sc.bed(S.water_lap(sec) * 0.6, 2.0)
    sc.bed(lp(pink(sec), 400) * 0.04, 1.0)
    sc.src(cobble_steps(4.0, 0.58), 3.0, -0.9, 0.9, 0.35)
    sc.src(cobble_steps(3.0, 0.5), 13.0, 0.9, -0.5, 0.45)
    sc.src(lp(S.carillon_bell(392), 3500) * 0.7, 9.0, 0.5, 0.5, 0.95)
    sc.src(bike_pass(3.2), 16.0, 0.8, -0.8, 0.6)
    sc.src(chirp(1900, 1400, 0.4, 0.03) * 0.08, 6.0, -0.6, -0.2, 0.8)
    return sc.render()


def save_st(name, x, rms=-30):
    S.save(out_dir, name, x, -8, rms)


if __name__ == "__main__":
    for f in os.listdir(out_dir):
        if f.startswith(("01_", "02_", "11_", "12_")):
            os.remove(os.path.join(out_dir, f))
    S.rng = np.random.default_rng(11)
    cards = [("01a_place_soft_1", card_place_v(0.18, 0.10, 1), -15), ("01a_place_soft_2", card_place_v(0.26, 0.07, 2), -13),
             ("01b_place_medium_1", card_place_v(0.5, 0.06, 3), -9), ("01b_place_medium_2", card_place_v(0.58, 0.05, 4), -8),
             ("01c_place_firm_1", card_place_v(0.85, 0.03, 5), -4),
             ("02a_flip_gentle_1", card_flip_v(0.22, 1), -16), ("02a_flip_gentle_2", card_flip_v(0.3, 2), -14),
             ("02b_flip_quick_1", card_flip_v(0.6, 3), -11), ("02b_flip_quick_2", card_flip_v(0.7, 4), -9)]
    for name, x, pk in cards:
        S.save(out_dir, name, x, pk)
    amb = [("11a_khh_morning_loop", khh_morning), ("11b_khh_noon_loop", khh_noon), ("11c_khh_evening_loop", khh_evening), ("11d_khh_night_loop", khh_night),
           ("12a_ams_morning_loop", ams_morning), ("12b_ams_noon_loop", ams_noon), ("12c_ams_evening_loop", ams_evening), ("12d_ams_night_loop", ams_night)]
    for name, fn in amb:
        S.rng = np.random.default_rng(abs(hash(name)) % 1000)
        save_st(name, fn())
    print("done")
