"""自審：數值檢查 + 頻譜圖。 用法 analyze.py <wav資料夾> <輸出png> <標題>"""
import sys, glob, os
import numpy as np
from scipy.io import wavfile
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.signal import spectrogram
d, outpng, title = sys.argv[1:4]
files = sorted(glob.glob(os.path.join(d, "*.wav")))
import math
rows_n = math.ceil(len(files)/3)
fig, axs = plt.subplots(rows_n, 3, figsize=(15, 3*rows_n))
rows = []
for ax, f in zip(axs.ravel(), files):
    sr, x = wavfile.read(f)
    x = x.astype(float) / 32768
    m = x.mean(axis=1) if x.ndim == 2 else x
    peak = 20*np.log10(np.abs(x).max()+1e-9)
    rms = 20*np.log10(np.sqrt((m**2).mean())+1e-9)
    F = np.abs(np.fft.rfft(m)); fr = np.fft.rfftfreq(len(m), 1/sr)
    cen = (F*fr).sum()/F.sum()
    seam = abs(m[0]-m[-1])
    typ = np.abs(np.diff(m)).mean()
    corr = np.corrcoef(x[:,0], x[:,1])[0,1] if x.ndim==2 else 1.0
    rows.append((os.path.basename(f), len(m)/sr, peak, rms, cen, seam/(typ+1e-9), corr))
    fq, tt, S = spectrogram(m, sr, nperseg=1024, noverlap=768)
    ax.pcolormesh(tt, fq/1000, 10*np.log10(S+1e-12), vmin=-110, vmax=-30, cmap="magma", shading="auto")
    ax.set_ylim(0, 12); ax.set_title(os.path.basename(f)[:-4], fontsize=9); ax.set_ylabel("kHz")
fig.suptitle(title); plt.tight_layout(); plt.savefig(outpng, dpi=80)
print("file dur peak rms centroid seam/typ LRcorr")
for r in rows: print("%-26s %5.2fs %6.1f %6.1f %6.0fHz %6.2f %5.2f" % r)
