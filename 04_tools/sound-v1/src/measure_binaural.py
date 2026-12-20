"""客觀自檢：量每個方位的雙耳時間差 ITD、各頻段雙耳音量差 ILD、前後頻譜差、最安靜耳的最低音量。
用法: measure_binaural.py <wav 資料夾> <輸出 png> <引擎1,引擎2,…>"""
import sys, glob, numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfiltfilt
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
fm.fontManager.addfont('/mnt/project-files/art-v8/fonts/NotoSerifTC.ttf'); plt.rcParams['font.family'] = 'Noto Serif TC'
d, png, engs = sys.argv[1], sys.argv[2], sys.argv[3].split(',')
BANDS = [(100, 500), (500, 1500), (1500, 4000), (4000, 8000), (8000, 14000)]
def load(f):
    sr, x = wavfile.read(f); x = x / 32768; return sr, x
def band(x, sr, lo, hi):
    X = np.abs(np.fft.rfft(x * np.hanning(len(x)))) ** 2; f = np.fft.rfftfreq(len(x), 1 / sr); return 10 * np.log10(X[(f >= lo) & (f < hi)].sum() + 1e-12)
res = {}
for e in engs:
    rows = []
    for f in sorted(glob.glob(f'{d}/{e}_*.wav'), key=lambda p: int(p.split('_')[-1][:-4])):
        az = int(f.split('_')[-1][:-4]); sr, x = load(f); x = x[: int(1.0 * sr)]
        sos = butter(4, 1500, 'low', fs=sr, output='sos'); l, r = sosfiltfilt(sos, x[:, 0]), sosfiltfilt(sos, x[:, 1])
        c = np.correlate(l[:8000], r[:8000], 'full'); mid = 7999; seg = c[mid - 60:mid + 61]; itd = (np.argmax(seg) - 60) / sr * 1000
        ild = [band(x[:, 0], sr, lo, hi) - band(x[:, 1], sr, lo, hi) for lo, hi in BANDS]
        m = x.mean(1); spec = [band(m, sr, lo, hi) for lo, hi in BANDS]
        rows.append((az, itd, ild, spec, 20 * np.log10(np.sqrt(np.mean(x ** 2, 0)).min() + 1e-9), 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)))
    res[e] = rows
fig, ax = plt.subplots(len(engs), 3, figsize=(14, 3.4 * len(engs)), squeeze=False)
for i, e in enumerate(engs):
    R = res[e]; az = [r[0] for r in R]
    ax[i, 0].plot(az, [r[1] for r in R], 'o-', color='#2f5fa8'); ax[i, 0].set_title(f'{e}：雙耳時間差 ITD（ms，正＝左耳先到）', fontsize=9); ax[i, 0].axhline(0, color='#999', lw=.5)
    for b, (lo, hi) in enumerate(BANDS): ax[i, 1].plot(az, [r[2][b] for r in R], label=f'{lo}–{hi} Hz')
    ax[i, 1].set_title(f'{e}：雙耳音量差 ILD（dB，正＝左耳大）', fontsize=9); ax[i, 1].legend(fontsize=6); ax[i, 1].axhline(0, color='#999', lw=.5)
    for b, (lo, hi) in enumerate(BANDS): ax[i, 2].plot(az, [r[3][b] - R[0][3][b] for r in R], label=f'{lo}–{hi} Hz')
    ax[i, 2].set_title(f'{e}：各頻段相對「正前方」的變化 dB（前後音色差）', fontsize=9); ax[i, 2].axhline(0, color='#999', lw=.5)
    for a in ax[i]: a.set_xlabel('方位（0＝正前，90＝左，180＝正後，270＝右）', fontsize=7); a.set_xticks([0, 90, 180, 270, 360 - 22])
plt.tight_layout(); plt.savefig(png, dpi=95)
for e in engs:
    R = res[e]; print(f'== {e}'); print('az  ITD(ms)  ILD@100-500 / 500-1500 / 1.5-4k / 4-8k / 8-14k   最安靜耳dBFS  整體dBFS')
    for az, itd, ild, spec, mn, tot in R: print(f'{az:3d}  {itd:+.2f}   ' + ' '.join(f'{v:+6.1f}' for v in ild) + f'    {mn:6.1f}   {tot:6.1f}')
    ff = [r for r in R if r[0] == 0][0]; bb = min(R, key=lambda r: abs(r[0] - 176))
    print('正後方(176°)相對正前方 各頻段 dB:', ' '.join(f'{bb[3][k]-ff[3][k]:+.1f}' for k in range(5)))
