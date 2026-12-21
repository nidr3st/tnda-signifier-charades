"""紙雕拼貼音效 小樣合成器 (sound-v1)
只用 numpy/scipy，全部自製合成，沒有任何外部素材，無授權問題。
用法: python3 synth.py <輸出資料夾> [版本號 1|2]
"""
import sys, os
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt, sosfiltfilt, fftconvolve

SR = 44100
rng = np.random.default_rng(7)
VER = int(sys.argv[2]) if len(sys.argv) > 2 else 2


# ---------- 基本工具 ----------
def t_(sec):
    return np.arange(int(sec * SR)) / SR


def white(sec):
    return rng.standard_normal(int(sec * SR))


def pink(sec):
    n = int(sec * SR)
    X = np.fft.rfft(rng.standard_normal(n))
    f = np.fft.rfftfreq(n, 1 / SR)
    f[0] = f[1]
    X /= np.sqrt(f)
    x = np.fft.irfft(X, n)
    return x / np.max(np.abs(x))


def bp(x, lo, hi, order=2):
    hi = min(hi, SR / 2 - 100)
    sos = butter(order, [lo, hi], btype="band", fs=SR, output="sos")
    return sosfiltfilt(sos, x)


def lp(x, fc, order=2):
    sos = butter(order, min(fc, SR / 2 - 100), btype="low", fs=SR, output="sos")
    return sosfiltfilt(sos, x)


def hp(x, fc, order=2):
    sos = butter(order, fc, btype="high", fs=SR, output="sos")
    return sosfiltfilt(sos, x)


def adsr(n, a, d, floor=0.0):
    """快起、指數衰減 的包絡，a/d 單位秒"""
    t = np.arange(n) / SR
    up = np.minimum(t / max(a, 1e-4), 1.0)
    return up * (floor + (1 - floor) * np.exp(-t / max(d, 1e-4)))


def smooth_rand(sec, rate_hz):
    """慢速隨機曲線 0..1"""
    n = int(sec * SR)
    k = max(int(sec * rate_hz) + 2, 4)
    pts = rng.random(k)
    x = np.interp(np.linspace(0, k - 1, n), np.arange(k), pts)
    return x


def place(buf, x, at):
    i = int(at * SR)
    if i >= len(buf):
        return
    e = min(len(buf), i + len(x))
    buf[i:e] += x[: e - i]


def reverb(x, rt60=1.2, wet=0.25, damp=3500, pre=0.012):
    n = int((rt60 + 0.3) * SR)
    ir = white((rt60 + 0.3)) * np.exp(-6.9 * np.arange(n) / (rt60 * SR))
    ir = lp(ir, damp, 2)
    ir[: int(pre * SR)] = 0
    ir /= np.sqrt(np.sum(ir ** 2))
    y = fftconvolve(x, ir)[: len(x) + n]
    out = np.zeros(len(y))
    out[: len(x)] += x * (1 - wet)
    out += y * wet
    return out


def fade_edges(x, ms=8):
    n = int(ms / 1000 * SR)
    x = x.copy()
    x[:n] *= np.linspace(0, 1, n)
    x[-n:] *= np.linspace(1, 0, n)
    return x


def make_loop(x, xf=1.5):
    """尾巴交叉淡入開頭，做無縫循環"""
    n = int(xf * SR)
    body = x[: len(x) - n].copy()
    tail = x[len(x) - n :]
    w = np.linspace(0, 1, n) ** 0.5
    body[:n] = body[:n] * w + tail * (1 - w) ** 1  # 近似等功率
    return body


def to_stereo(x, pan=0.0):
    """pan -1 左 .. 1 右"""
    a = (pan + 1) * np.pi / 4
    return np.stack([x * np.cos(a), x * np.sin(a)], axis=1)


PHONE = os.environ.get("SOUND_PHONE", "1") == "1"   # 手機喇叭調音：預設開


def phone_voice(x, amt=1.0):
    """手機喇叭低於約 300 Hz 幾乎發不出聲。做法：
    1) 切掉 200 Hz 以下（喇叭放不出來的部分，留著只會吃掉音量）
    2) 取 260 Hz 以下的低頻，經飽和產生它的諧波（330 Hz 以上），讓耳朵靠『虛擬音高』仍感覺到低沉
    """
    chans = [x] if x.ndim == 1 else [x[:, 0], x[:, 1]]
    out = []
    for c in chans:
        low = lp(c, 260, 2)
        pk = np.max(np.abs(low)) + 1e-9
        harm = hp(np.tanh(5 * low / pk), 330, 2)
        harm *= (np.sqrt(np.mean(low ** 2)) / (np.sqrt(np.mean(harm ** 2)) + 1e-9)) * 0.7 * amt
        out.append(hp(c, 200, 2) + harm)
    return out[0] if x.ndim == 1 else np.stack(out, axis=1)


def band_rms(x):
    m = x if x.ndim == 1 else x.mean(axis=1)
    return np.sqrt(np.mean(hp(m, 300, 2) ** 2)) if PHONE else np.sqrt(np.mean(x ** 2))


def norm(x, peak_db=-3.0, rms_db=None, voiced=False):
    if PHONE and not voiced:
        x = phone_voice(x)
    x = x - np.mean(x, axis=0)
    p = np.max(np.abs(x))
    x = x / p * 10 ** (peak_db / 20)
    if rms_db is not None:
        r = band_rms(x)
        g = 10 ** (rms_db / 20) / r
        if np.max(np.abs(x)) * g > 10 ** (-1.0 / 20):
            g = 10 ** (-1.0 / 20) / np.max(np.abs(x))
        x = x * g
    return x


# ---------- 紙 ----------
def crackle(sec, density, decay=None, lo=1500, hi=9000, level=1.0):
    """紙纖維脆響：隨機小爆點 + 細沙沙"""
    n = int(sec * SR)
    out = np.zeros(n)
    count = int(density * sec)
    times = rng.random(count) * sec
    if decay:
        keep = rng.random(count) < np.exp(-times / decay)
        times = times[keep]
    for tt in times:
        L = int(rng.uniform(0.0006, 0.004) * SR)
        c = white(L / SR + 1e-6)[:L] * np.hanning(L)
        amp = rng.uniform(0.2, 1.0) ** 2
        i = int(tt * SR)
        e = min(n, i + L)
        out[i:e] += c[: e - i] * amp
    out = bp(out, lo, hi)
    return out / (np.max(np.abs(out)) + 1e-9) * level


def paper_rustle(sec=0.7):
    n = int(sec * SR)
    hiss = bp(white(sec), 2500, 9000) * smooth_rand(sec, 14) ** 2
    hiss *= np.hanning(n) ** 0.7
    cr = crackle(sec, 260 if VER >= 2 else 140, decay=sec * 0.7, lo=1200, hi=8000)
    body = bp(white(sec), 400, 1400) * smooth_rand(sec, 9) ** 2 * np.hanning(n) * 0.35
    x = hiss * 0.35 + cr * 0.9 + body
    return fade_edges(x)


def card_place():
    """牌放到桌面：軟拍 + 紙落下的小餘響"""
    sec = 0.55
    n = int(sec * SR)
    x = np.zeros(n)
    thud = np.sin(2 * np.pi * (150 * np.exp(-t_(sec) * 22) + 60) * t_(sec)) * adsr(n, 0.002, 0.05)
    slap = lp(white(sec), 2200) * adsr(n, 0.001, 0.018)
    tick = bp(white(sec), 3000, 8000) * adsr(n, 0.0005, 0.006) * 0.4
    x += thud * 0.8 + slap * 0.9 + tick
    flutter = crackle(0.25, 180, decay=0.08, lo=1500, hi=7000) * 0.35
    place(x, flutter, 0.03)
    x = reverb(x, 0.35, 0.18, 4000)
    return fade_edges(x)


def card_flip():
    """翻牌：揮過的氣流 + 落下輕響"""
    sec = 0.5
    n = int(sec * SR)
    sw = white(sec)
    # 氣流：中心頻率掃過
    parts = []
    L = 2048
    out = np.zeros(n)
    for i in range(0, n - L, L // 2):
        p = i / n
        fc = 1800 + 3800 * np.sin(np.pi * min(p / 0.6, 1)) ** 0.8
        seg = bp(sw[i : i + L], fc * 0.6, fc * 1.5, 2) if False else sw[i : i + L]
        out[i : i + L] += seg * np.hanning(L)
    # 用兩個固定濾波版本交叉淡化近似掃頻
    lo_v = bp(sw, 900, 2200)
    hi_v = bp(sw, 3000, 6500 if VER >= 2 else 8500)
    t = t_(sec)
    mix = np.clip((t - 0.05) / 0.22, 0, 1)
    air = lo_v * (1 - mix) + hi_v * mix
    air *= np.sin(np.pi * np.clip(t / 0.3, 0, 1)) ** 2 * (t < 0.3)
    land = place_clip(card_place_small(), n, 0.30)
    x = air * 0.55 + land
    x = reverb(x, 0.3, 0.15, 4000)
    return fade_edges(x)


def card_place_small():
    sec = 0.25
    n = int(sec * SR)
    thud = np.sin(2 * np.pi * 120 * t_(sec)) * adsr(n, 0.002, 0.035)
    slap = lp(white(sec), 2500) * adsr(n, 0.001, 0.012)
    return thud * 0.5 + slap * 0.5 + crackle(0.12, 120, decay=0.05) * 0.2 * np.pad(np.ones(int(0.12 * SR)), (0, n - int(0.12 * SR)))[:n] if False else (thud * 0.5 + slap * 0.5)


def place_clip(x, n, at):
    out = np.zeros(n)
    place(out, x, at)
    return out


def scissors():
    """剪紙：兩次刀刃咬合 + 紙纖維撕開"""
    sec = 0.9
    n = int(sec * SR)
    out = np.zeros(n)
    for at, ln in ((0.02, 0.17), (0.24, 0.15)):
        m = int(ln * SR)
        shear = bp(white(ln), 3500, 10000) * np.sin(np.pi * np.linspace(0, 1, m)) ** 1.5
        t = t_(ln)
        ring = sum(np.sin(2 * np.pi * f * t) * a for f, a in ((4100, 1), (6300, 0.6), (8700, 0.35)))
        ring *= adsr(m, 0.0004, 0.03) * (0.10 if VER >= 2 else 0.25)
        scrape = bp(white(ln), 700, 2500) * np.sin(np.pi * np.linspace(0, 1, m)) * 0.4
        place(out, shear * 0.7 + ring + scrape, at)
    tear = crackle(0.35, 420, decay=0.25, lo=1500, hi=9000) * np.hanning(int(0.35 * SR)) ** 0.5
    place(out, tear * 0.55, 0.36)
    out = reverb(out, 0.35, 0.12, 5000)
    return fade_edges(out)


# ---------- 紙線 ----------
def rope(sec, tension0, tension1=None, seed=0):
    """麻線摩擦：stick-slip 脈衝 + 共鳴 + 微弱弦音。tension 0..1"""
    r = np.random.default_rng(100 + seed)
    n = int(sec * SR)
    if tension1 is None:
        tension1 = tension0
    tens = np.linspace(tension0, tension1, n)
    # 脈衝串（stick-slip），速率隨張力升高
    rate = 14 + 70 * tens
    phase = np.cumsum(rate / SR + r.normal(0, 0.003, n))
    saw = (phase % 1.0)
    pulse = np.maximum(0, 1 - saw * 6) ** 2  # 尖脈衝
    grit = r.standard_normal(n)
    if VER >= 2:
        sos_l = butter(2, [250, 1500], btype="band", fs=SR, output="sos")
        sos_h = butter(2, [600, 3200], btype="band", fs=SR, output="sos")
    else:
        sos_l = butter(2, [900, 3800], btype="band", fs=SR, output="sos")
        sos_h = butter(2, [1800, 7000], btype="band", fs=SR, output="sos")
    low = sosfilt(sos_l, grit)
    high = sosfilt(sos_h, grit)
    cross = tens
    tex = low * (1 - cross) + high * cross
    body = tex * ((0.08 + 0.92 * pulse) if VER >= 2 else (0.25 + 0.75 * pulse))
    # 緊繃弦音：張力越大越明顯
    t = np.arange(n) / SR
    f0 = 190 + 260 * tens
    ph = 2 * np.pi * np.cumsum(f0) / SR
    string = (np.sin(ph) + 0.4 * np.sin(2 * ph) + 0.2 * np.sin(3 * ph)) * (tens ** 2.2) * (0.22 if VER >= 2 else 0.12)
    string *= 0.6 + 0.4 * np.interp(np.linspace(0, 1, n), np.linspace(0, 1, 40), r.random(40))
    am = 0.55 + 0.45 * np.interp(np.linspace(0, 1, n), np.linspace(0, 1, int(sec * 8) + 2), r.random(int(sec * 8) + 2))
    x = (body * 0.7 * am + string)
    if VER >= 2:
        x = lp(x, 1800 + 2200 * float(np.mean(tens)), 3)
    return x


def rope_loop(tension, sec=4.0):
    x = rope(sec, tension)
    return make_loop(x, 0.8)


def knot_tie():
    """打結：麻線繞→拉緊→悶響→膠帶撕開→壓平"""
    n = int(2.4 * SR)
    out = np.zeros(n)
    place(out, rope(0.55, 0.2, 0.45, 1) * np.hanning(int(0.55 * SR)) ** 0.5 * 0.9, 0.0)
    place(out, rope(0.5, 0.5, 1.0, 2) * np.hanning(int(0.5 * SR)) ** 0.3 * 1.1, 0.5)
    t = t_(0.3)
    thup = (np.sin(2 * np.pi * 85 * t) + 0.3 * np.sin(2 * np.pi * 170 * t)) * adsr(len(t), 0.003, 0.07)
    thup += lp(white(0.3), 900) * adsr(len(t), 0.001, 0.03) * 0.5
    place(out, thup * 0.9, 1.02)
    # 膠帶：高速 stick-slip，漸弱、頻率下降
    m = int(0.55 * SR)
    tp = np.cumsum((260 - 130 * np.linspace(0, 1, m)) / SR)
    tape = np.maximum(0, 1 - (tp % 1) * 4) ** 1.5
    tape = (white(0.55) * (0.2 + tape))
    tape = bp(tape, 1200, 8500 if VER < 2 else 5500) * np.linspace(1, 0.15, m) * adsr(m, 0.01, 0.5)
    place(out, tape * 0.8, 1.12)
    for at in (1.78, 1.92):
        pat = lp(white(0.12), 1600) * adsr(int(0.12 * SR), 0.001, 0.02)
        pat += np.sin(2 * np.pi * 110 * t_(0.12)) * adsr(int(0.12 * SR), 0.002, 0.03) * 0.6
        place(out, pat * 0.6, at)
    out = reverb(out, 0.4, 0.14, 4500)
    return fade_edges(out)


# ---------- 木質音（會合、定格） ----------
def mallet(freq, sec=1.6, bright=1.0, level=1.0):
    """木琴/卡林巴式：非整數泛音，短促明亮部分 + 長尾基音"""
    t = t_(sec)
    n = len(t)
    parts = [(1.0, 1.0, 1.1), (4.0, 0.35 * bright, 0.28), (9.8, 0.12 * bright, 0.08)] if VER < 2 else [(1.0, 1.0, 1.0), (3.93, 0.22 * bright, 0.16), (9.2, 0.04 * bright, 0.03)]
    x = np.zeros(n)
    for ratio, amp, dec in parts:
        x += np.sin(2 * np.pi * freq * ratio * t + rng.random() * 6) * amp * np.exp(-t / dec)
    click = bp(white(sec), 1500, 6000) * adsr(n, 0.0003, 0.004) * 0.25 * bright
    out = (x + click) * level
    out[-int(0.08 * SR):] *= np.linspace(1, 0, int(0.08 * SR))
    return out


def meet_chime():
    """會合：兩個溫暖的木質音（D5→A5），不像通知鈴"""
    n = int(3.0 * SR)
    out = np.zeros(n)
    place(out, mallet(587.33, 2.2) * 0.8, 0.0)
    place(out, mallet(880.0, 2.2) * 0.7, 0.16)
    place(out, mallet(293.66, 2.4, 0.4) * 0.35, 0.0)  # 低八度墊底
    out = reverb(out, 1.6, 0.3, 4200, pre=0.02)
    return fade_edges(out, 20)


def freeze_frame():
    """定格：快門般的雙響 + 低沉的『屏息』+ 環境被抽走的氣流"""
    n = int(2.6 * SR)
    out = np.zeros(n)
    for at in (0.0, 0.085):
        k = bp(white(0.05), 1800, 6500) * adsr(int(0.05 * SR), 0.0003, 0.008)
        k += np.sin(2 * np.pi * 150 * t_(0.05)) * adsr(int(0.05 * SR), 0.001, 0.015) * 0.7
        place(out, k * 0.8, at)
    # 吸氣：噪音往下掃
    m = int(0.9 * SR)
    t = np.arange(m) / SR
    hi_v = bp(white(0.9), 2500, 7000)
    lo_v = bp(white(0.9), 300, 1100)
    mix = np.clip(t / 0.7, 0, 1)
    inhale = (hi_v * (1 - mix) + lo_v * mix) * np.sin(np.pi * np.clip(t / 0.9, 0, 1)) * 0.5
    place(out, inhale, 0.18)
    # 低沉共鳴 pad
    pad = (np.sin(2 * np.pi * 98 * t_(2.2)) + 0.5 * np.sin(2 * np.pi * 147 * t_(2.2))) * adsr(int(2.2 * SR), 0.25, 0.9) * 0.28
    place(out, pad, 0.2)
    out = reverb(out, 1.3, 0.35, 3000, pre=0.015)
    return fade_edges(out, 20)


# ---------- 環境 ----------
def scooter_pass(sec=4.0, pan0=-0.9, pan1=0.9, f_base=62):
    """機車經過：引擎低頻脈動 + 都卜勒 + 左右移動（回傳立體聲）"""
    n = int(sec * SR)
    t = np.arange(n) / SR
    pos = np.linspace(-1, 1, n)
    dist = np.sqrt(0.18 + pos ** 2)
    amp = 0.18 / dist
    dop = 1 + 0.07 * (-pos / dist) * 1.6  # 靠近時音高高、遠離時低
    f = f_base * dop * (1 + 0.04 * np.sin(2 * np.pi * 0.7 * t))
    ph = np.cumsum(f) / SR
    eng = np.zeros(n)
    for h, a in ((1, 1), (2, 0.8), (3, 0.6), (4, 0.35), (6, 0.22)):
        eng += np.sin(2 * np.pi * h * ph) * a
    eng *= 0.6 + 0.4 * np.sin(2 * np.pi * (f * 0.5) * t / 1) ** 2  # 二行程脈衝感
    eng = np.tanh(eng * 1.6)
    eng = lp(eng, 1800) + bp(white(sec), 800, 3000) * 0.08
    x = eng * amp * np.hanning(n) ** 0.5
    pan = np.linspace(pan0, pan1, n)
    L = x * np.cos((pan + 1) * np.pi / 4)
    R = x * np.sin((pan + 1) * np.pi / 4)
    return np.stack([L, R], axis=1)


def chirp(f0, f1, dur, vib=0, harm=True):
    t = t_(dur)
    n = len(t)
    f = np.linspace(f0, f1, n) * (1 + vib * np.sin(2 * np.pi * 28 * t))
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.sin(ph) + (0.3 * np.sin(2 * ph) if harm else 0)
    return x * np.sin(np.pi * np.linspace(0, 1, n)) ** 1.5


def babble(sec, lo=250, hi=1800):
    """市場人聲底（無字）：粉紅噪音過濾 + 多重慢速調幅，像遠處多人說話"""
    x = pink(sec)
    out = np.zeros(len(x))
    for i in range(6):
        b = bp(x, lo * (1 + 0.3 * i), hi * (0.5 + 0.12 * i))
        out += b * (smooth_rand(sec, 3.5 + i) ** 2)
    return out / np.max(np.abs(out))


def ambient_khh(sec=20.0):
    n = int(sec * SR)
    L = np.zeros(n)
    R = np.zeros(n)
    bed = lp(pink(sec), 500)
    bed = bed / np.max(np.abs(bed)) * 0.25
    mk = babble(sec) * 0.22
    for ch in (L, R):
        pass
    L += bed + mk
    R += bed * 0.95 + np.roll(mk, 1500)
    # 機車經過
    for at, p0, p1, fb in ((2.0, -0.9, 0.9, 62), (9.5, 0.9, -0.9, 71), (15.0, -0.7, 0.8, 58)):
        s = scooter_pass(3.8, p0, p1, fb)
        i = int(at * SR)
        e = min(n, i + len(s))
        L[i:e] += s[: e - i, 0]
        R[i:e] += s[: e - i, 1]
    # 遠處港口汽笛
    for at in (6.0,):
        d = 2.0
        t = t_(d)
        horn = (np.sin(2 * np.pi * 116 * t) + 0.7 * np.sin(2 * np.pi * 146 * t) + 0.3 * np.sin(2 * np.pi * 232 * t))
        horn *= np.minimum(t / 0.25, 1) * np.minimum((d - t) / 0.6, 1)
        horn = lp(horn, 700) * 0.1
        horn = reverb(horn, 2.0, 0.55, 1800)
        i = int(at * SR)
        e = min(n, i + len(horn))
        L[i:e] += horn[: e - i] * 0.8
        R[i:e] += horn[: e - i] * 1.0
    # 麻雀
    for at in (0.8, 4.5, 7.4, 12.2, 17.5):
        for k in range(rng.integers(3, 6)):
            c = chirp(rng.uniform(3200, 4800), rng.uniform(2500, 5200), rng.uniform(0.04, 0.09), 0.02) * 0.04
            c = reverb(c, 0.6, 0.2, 6000)
            i = int((at + k * rng.uniform(0.1, 0.22)) * SR)
            e = min(n, i + len(c))
            g = rng.uniform(0.6, 1.0)
            pn = rng.uniform(-0.6, 0.6)
            L[i:e] += c[: e - i] * g * np.cos((pn + 1) * np.pi / 4)
            R[i:e] += c[: e - i] * g * np.sin((pn + 1) * np.pi / 4)
    st = np.stack([L, R], axis=1)
    return np.stack([make_loop(st[:, 0], 2.0), make_loop(st[:, 1], 2.0)], axis=1)


def bike_bell(freq=2480):
    sec = 1.8
    t = t_(sec)
    x = np.zeros(len(t))
    for ratio, a, d, det in ((1, 1, 0.55, 0), (2.54, 0.5, 0.28, 3), (4.1, 0.25, 0.12, -2), (1, 0.7, 0.5, 6.5), (6.3, 0.1 if VER < 2 else 0.03, 0.06, 0)):
        x += np.sin(2 * np.pi * (freq * ratio + det) * t) * a * np.exp(-t / d)
    x *= np.minimum(t / 0.0008, 1)
    return x


def carillon_bell(freq, sec=4.5):
    t = t_(sec)
    x = np.zeros(len(t))
    for ratio, a, d in ((0.5, 0.5, 2.8), (1.0, 1.0, 2.2), (1.19, 0.6, 1.6), (1.5, 0.4, 1.3), (2.0, 0.45, 1.0), (2.51, 0.3, 0.6), (3.0, 0.2, 0.5), (4.2, 0.12, 0.3)):
        x += np.sin(2 * np.pi * freq * ratio * t + rng.random()) * a * np.exp(-t / d)
    x *= np.minimum(t / 0.002, 1)
    x += bp(white(sec), 2000, 6000) * adsr(len(t), 0.0003, 0.012) * 0.15
    return x


def water_lap(sec):
    n = int(sec * SR)
    base = bp(pink(sec), 150, 1100) * (0.5 + 0.5 * smooth_rand(sec, 0.35))
    slosh = bp(white(sec), 900, 3200) * smooth_rand(sec, 0.6) ** 3
    bub = np.zeros(n)
    for _ in range(int(sec * 5)):
        f0 = rng.uniform(500, 1400)
        d = rng.uniform(0.03, 0.07)
        b = chirp(f0, f0 * rng.uniform(1.3, 2.0), d, 0, False) * 0.05
        place(bub, b, rng.uniform(0, sec - 0.1))
    return base * 0.5 + slosh * 0.12 + bub


def ambient_ams(sec=20.0):
    n = int(sec * SR)
    L = np.zeros(n)
    R = np.zeros(n)
    w = water_lap(sec)
    wnd = lp(pink(sec), 600) * 0.06
    L += w + wnd
    R += np.roll(w, 2200) + wnd
    # 教堂鐘（遠處、慢旋律）
    notes = [(2.5, 392), (4.2, 494), (6.0, 587), (8.0, 392), (13.2, 440), (15.0, 587)]
    for at, f in notes:
        b = reverb(carillon_bell(f), 2.8, 0.55, 2500) * 0.1
        b = lp(b, 3500)
        i = int(at * SR)
        e = min(n, i + len(b))
        L[i:e] += b[: e - i] * 0.9
        R[i:e] += b[: e - i] * 0.8
    # 腳踏車鈴 + 輪胎細響
    for at, pn in ((10.2, -0.4), (18.0, 0.6)):
        b = bike_bell() * 0.1
        b = reverb(b, 0.8, 0.2, 5000)
        i = int(at * SR)
        e = min(n, i + len(b))
        L[i:e] += b[: e - i] * np.cos((pn + 1) * np.pi / 4)
        R[i:e] += b[: e - i] * np.sin((pn + 1) * np.pi / 4)
    for at, p0, p1 in ((5.0, -0.8, 0.8), (14.0, 0.8, -0.8)):
        m = int(3.2 * SR)
        tk = np.zeros(m)
        for k in np.arange(0, 3.2, 0.065):
            c = lp(white(0.01), 3000) * adsr(int(0.01 * SR), 0.0005, 0.003)
            place(tk, c, k)
        tk = lp(tk, 2500) * 0.18 * np.hanning(m) + lp(white(3.2), 1200) * 0.03 * np.hanning(m)
        pan = np.linspace(p0, p1, m)
        i = int(at * SR)
        e = min(n, i + m)
        L[i:e] += (tk * np.cos((pan + 1) * np.pi / 4))[: e - i]
        R[i:e] += (tk * np.sin((pan + 1) * np.pi / 4))[: e - i]
    # 海鷗
    for at in (3.0, 11.5):
        for k, (a, b2, d) in enumerate(((1900, 1500, 0.35), (1700, 1250, 0.5))):
            g = chirp(a, b2, d, 0.03) * 0.045
            g = lp(g, 5000)
            g = reverb(g, 1.0, 0.3, 4500)
            i = int((at + k * 0.5) * SR)
            e = min(n, i + len(g))
            L[i:e] += g[: e - i] * 0.8
            R[i:e] += g[: e - i] * 0.6
    st = np.stack([L, R], axis=1)
    return np.stack([make_loop(st[:, 0], 2.0), make_loop(st[:, 1], 2.0)], axis=1)


def trim(x, thr=-60):
    m = np.abs(x if x.ndim == 1 else x.max(axis=1))
    idx = np.where(m > m.max() * 10 ** (thr / 20))[0]
    return x[: idx[-1] + int(0.05 * SR)] if len(idx) else x


def paper_step(variant=0):
    """紙偶走一步：硬紙片輕點桌面 + 一點紙纖維沙聲"""
    sec = 0.3
    n = int(sec * SR)
    f = 330 + 50 * variant
    tap = np.sin(2 * np.pi * f * t_(sec) * (1 + 0.3 * np.exp(-t_(sec) * 40))) * adsr(n, 0.001, 0.025)
    sh = lp(white(sec), 3000) * adsr(n, 0.001, 0.012)
    cr = np.zeros(n)
    place(cr, crackle(0.08, 160, decay=0.04, lo=1500, hi=6000) * 0.35, 0.012)
    return reverb(tap * 0.7 + sh * 0.6 + cr, 0.25, 0.12, 4000)


def cue_can_place():
    """可以放牌：桌面上輕敲兩下紙板（邀請，不是警告）"""
    n = int(0.9 * SR)
    out = np.zeros(n)
    for at, f in ((0.0, 330), (0.17, 392)):
        m = int(0.25 * SR)
        t = np.arange(m) / SR
        tk = (np.sin(2 * np.pi * f * t) * np.exp(-t / 0.05) + 0.3 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t / 0.02))
        tk += lp(white(0.25), 2500) * adsr(m, 0.0005, 0.01) * 0.6
        place(out, tk * 0.7, at)
    return reverb(out, 0.5, 0.2, 4000)


def cue_partner_placed():
    """對方放牌了：紙從遠處滑過來『啪』一聲壓在桌上（單聲道，程式再依方向 pan）"""
    sec = 0.8
    n = int(sec * SR)
    t = np.arange(n) / SR
    slide = bp(white(sec), 700, 3500) * np.sin(np.pi * np.clip(t / 0.35, 0, 1)) ** 2 * (t < 0.35) * 0.5
    out = slide
    land = lp(white(0.3), 1800) * adsr(int(0.3 * SR), 0.001, 0.02) + np.sin(2 * np.pi * 130 * t_(0.3)) * adsr(int(0.3 * SR), 0.002, 0.04) * 0.6
    place(out, land * 0.9, 0.34)
    return reverb(out, 0.4, 0.2, 3800)


def cue_countdown():
    """剩 3 秒：三下木質滴答，音高微升（不是電子嗶聲）"""
    n = int(3.2 * SR)
    out = np.zeros(n)
    for k, f in enumerate((520, 560, 620)):
        m = int(0.3 * SR)
        t = np.arange(m) / SR
        tk = (np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * f * 3.9 * t) * np.exp(-t / 0.02)) * np.exp(-t / 0.07)
        tk += bp(white(0.3), 1500, 5000) * adsr(m, 0.0003, 0.004) * 0.35
        place(out, tk * (0.6 + 0.2 * k), k * 1.0)
    return reverb(out, 0.5, 0.15, 4200)


def cue_disconnect():
    """斷線：聲音像被蓋上一層紗（低通往下掃），尾端一個很輕的低沉落音。不綁特定畫面物件"""
    sec = 1.6
    n = int(sec * SR)
    t = np.arange(n) / SR
    air = pink(sec)
    hi_v = lp(air, 2500)
    lo_v = lp(air, 250)
    mix = np.clip(t / 1.0, 0, 1)
    veil = (hi_v * (1 - mix) + lo_v * mix) * np.exp(-t / 0.9) * 0.5 * np.clip((sec - t) / 0.4, 0, 1)
    out = veil
    drop = lp(white(0.2), 700) * adsr(int(0.2 * SR), 0.002, 0.04) + np.sin(2 * np.pi * 70 * t_(0.2)) * adsr(int(0.2 * SR), 0.003, 0.05)
    place(out, drop * 0.6, 0.15)
    return reverb(out, 0.9, 0.3, 2000)


def cue_reconnect():
    """恢復：被蓋住的聲音往上打開（低通上掃）＋一個輕的木質音，比會合小聲、不搶戲"""
    sec = 2.0
    n = int(sec * SR)
    t = np.arange(n) / SR
    air = pink(sec)
    lo_v = lp(air, 250)
    hi_v = lp(air, 3000)
    mix = np.clip(t / 0.6, 0, 1)
    out = (lo_v * (1 - mix) + hi_v * mix) * np.sin(np.pi * np.clip(t / 1.2, 0, 1)) * 0.35
    place(out, mallet(659.25, 1.2, 0.6) * 0.5, 0.45)
    return reverb(out, 0.9, 0.22, 4000)


def save(out, name, x, peak=-3.0, rms=None):
    if VER >= 2 and 'loop' not in name:
        x = trim(x)
        x = fade_edges(x, 15)
    if PHONE:
        if 'loop' in name:  # 循環音檔：前後接起來再濾波，避免接縫處出現濾波暫態
            n0 = len(x)
            x = phone_voice(np.concatenate([x, x, x]))[n0:2 * n0]
        else:
            x = phone_voice(x)
    x = norm(x, peak, rms, voiced=True)
    x16 = (np.clip(x, -1, 1) * 32767).astype(np.int16)
    wavfile.write(os.path.join(out, name + ".wav"), SR, x16)


if __name__ == "__main__":
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    save(out, "01_card_place", card_place(), -4)
    save(out, "02_card_flip", card_flip(), -4)
    save(out, "03_paper_rustle", paper_rustle(), -6)
    save(out, "09_meet_chime", meet_chime(), -4)
    save(out, "10_freeze_frame", freeze_frame(), -4)
    save(out, "13_paper_step_a", paper_step(0), -6)
    save(out, "14_paper_step_b", paper_step(1), -6)
    save(out, "15_cue_can_place", cue_can_place(), -6)
    save(out, "16_cue_partner_placed", cue_partner_placed(), -5)
    save(out, "17_cue_countdown_3s", cue_countdown(), -6)
    save(out, "18_cue_disconnect", cue_disconnect(), -6)
    save(out, "19_cue_reconnect", cue_reconnect(), -6)
    print("done", out)
