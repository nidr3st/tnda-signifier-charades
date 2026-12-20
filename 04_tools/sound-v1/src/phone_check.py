"""手機喇叭檢查：單聲道下混是否相消、能量落在哪個頻段、平均頻譜。
用法: phone_check.py <新版資料夾> [<舊版資料夾> <輸出png>]（表格印新版；圖上灰＝舊版、紅＝新版）"""
import sys, glob, os
import numpy as np
from scipy.io import wavfile
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

def stats(path):
    sr, x = wavfile.read(path); x = x.astype(float)/32768
    st = x if x.ndim == 2 else np.stack([x, x], 1)
    m = st.mean(axis=1)
    e_lr = (st[:,0]**2).mean() + (st[:,1]**2).mean()
    mono_db = 10*np.log10(((st[:,0]+st[:,1])**2).mean() / (e_lr + 1e-12) + 1e-12)  # 0 dB＝完全不相消；-3 dB＝兩邊不相關；更低＝相消
    F = np.abs(np.fft.rfft(m))**2; f = np.fft.rfftfreq(len(m), 1/sr); tot = F.sum()+1e-12
    low = F[f<300].sum()/tot; mid = F[(f>=300)&(f<8000)].sum()/tot; hi = F[f>=8000].sum()/tot
    side = ((st[:,0]-st[:,1])**2).mean() / (((st[:,0]+st[:,1])**2).mean() + 1e-12)
    return dict(low=low*100, mid=mid*100, hi=hi*100, mono=mono_db, side=side, f=f, F=F/tot, sr=sr)

def table(d):
    rows = {}
    for p in sorted(glob.glob(os.path.join(d, "*.wav"))):
        rows[os.path.basename(p)] = stats(p)
    return rows

if __name__ == "__main__":
    A = table(sys.argv[1])
    print("%-26s %6s %6s %6s %8s %7s" % ("file", "<300Hz", "300-8k", ">8k", "mono_dB", "side/mid"))
    for k, s in A.items():
        print("%-26s %5.1f%% %5.1f%% %5.1f%% %8.1f %7.2f" % (k, s["low"], s["mid"], s["hi"], s["mono"], s["side"]))
    if len(sys.argv) > 3:
        B = table(sys.argv[2]); keys = [k for k in A if "_loop" in k and k in B]
        fig, axs = plt.subplots(2, 4, figsize=(18, 7))
        for ax, k in zip(axs.ravel(), keys):
            for s, lab, c in ((B[k], "before (old)", "tab:gray"), (A[k], "after (new)", "tab:red")):
                f, F = s["f"], s["F"]
                edges = np.geomspace(60, 16000, 60); idx = np.digitize(f, edges)
                y = [10*np.log10(F[idx == i].sum()+1e-12) for i in range(1, len(edges))]
                ax.plot(edges[1:], y, color=c, label=lab)
            ax.axvspan(300, 8000, color="gold", alpha=0.15); ax.set_xscale("log"); ax.set_title(k[:-4], fontsize=9)
            ax.set_xlabel("Hz (gold = phone speaker band)"); ax.legend(fontsize=7)
        plt.tight_layout(); plt.savefig(sys.argv[3], dpi=70)
