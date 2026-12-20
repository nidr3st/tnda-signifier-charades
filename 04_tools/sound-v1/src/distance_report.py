"""遠近示範的量測與圖：在「手機喇叭模擬」（單聲道、800 Hz–8 kHz）下，近中遠差多少。"""
import sys, os
OUT = sys.argv[1] if len(sys.argv) > 1 else "."
sys.argv = [sys.argv[0], "/tmp/x"]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import matplotlib; matplotlib.use("Agg")
from matplotlib import font_manager as _fm
for _p in ("/mnt/project-files/art-v8/fonts/NotoSerifTC.ttf",):
    if os.path.exists(_p):
        _fm.fontManager.addfont(_p); matplotlib.rcParams["font.family"] = _fm.FontProperties(fname=_p).get_name()
import matplotlib.pyplot as plt
import distance_test as D
from distance_test import SR, proc, source, CONFIGS
from synth import hp, lp
src = source()
def phone(x): return lp(hp(x, 800, 3), 8000, 3)
def rms(x): return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-12)
def cen(x):
    F = np.abs(np.fft.rfft(x)) ** 2; f = np.fft.rfftfreq(len(x), 1 / SR); return (F * f).sum() / F.sum()
def attack(x):  # 最大起音斜率（相對）
    e = np.abs(x); e = np.convolve(e, np.ones(64) / 64, "same"); return np.max(np.diff(e)) * SR
rows = {}
print("%-34s %-4s %9s %9s %9s %9s" % ("變因", "距離", "手機模擬音量dB", "重心Hz", "乾濕比DRR dB", "起音斜率"))
for name, cfg in CONFIGS.items():
    p00 = proc(src, **{k: v for k, v in cfg[0].items() if k not in ('lv', 'fm')}); ref0 = D.prms(p00); rf0 = D.frms(p00); ref = None
    for lab, p in zip(("近", "中", "遠"), cfg):
        y = proc(src, ref=ref0, rf=rf0, **p); yd = proc(src, ref=ref0, rf=rf0, **{**p, "wet": 0.0}); yw = y[: len(yd)] - yd if len(y) >= len(yd) else y
        ph = phone(y[: int(2.6 * SR) + int(1.5 * SR)])
        drr = 10 * np.log10(np.sum(yd ** 2) / (np.sum((y[: len(yd)] - yd) ** 2) + 1e-9)) if p.get("wet", 0) > 0 else float("inf")
        r = rms(ph); ref = r if ref is None else ref
        rows.setdefault(name, []).append((r - ref, cen(ph), drr, attack(ph)))
        print("%-34s %-4s %9.1f %9.0f %9s %9.2f" % (name, lab, r - ref, cen(ph), "乾" if drr == float('inf') else "%.1f" % drr, attack(ph) / 1e3))
# 圖1：每個變因的「近→遠」手機模擬音量差與重心
fig, ax = plt.subplots(1, 3, figsize=(15, 4.2))
names = list(CONFIGS); short = ["A 只音量", "B 只明亮度", "C 只殘響", "D 組合", "E 組合+柔化起音"]
for i, n in enumerate(names):
    v = rows[n]; ax[0].plot([0, 1, 2], [a[0] for a in v], marker="o", label=short[i]); ax[1].plot([0, 1, 2], [a[1] for a in v], marker="o", label=short[i])
for a, t in zip(ax[:2], ("手機模擬下的音量（dB，近＝0）", "手機模擬下的頻譜重心（Hz）")):
    a.set_xticks([0, 1, 2]); a.set_xticklabels(["近", "中", "遠"]); a.set_title(t); a.grid(alpha=.3); a.legend(fontsize=8)
# 圖3：各參數隨距離（建議曲線 E）
d = np.array([0, 1, 2]); P = CONFIGS["E_combined_plus_softer_attack"]
ax[2].plot(d, [p.get("lv", 0) for p in P], marker="o", label="音量 dB（手機模擬）"); ax[2].plot(d, [np.log2(p.get("lp_hz", 14000) / 1000) * 3 for p in P], marker="s", label="低通 (3×log2 kHz)")
ax[2].plot(d, [p.get("wet", 0) * 10 for p in P], marker="^", label="殘響比例×10"); ax[2].plot(d, [p.get("pre", 0) * 200 for p in P], marker="v", label="預延遲 ms×0.2")
ax[2].set_xticks(d); ax[2].set_xticklabels(["近", "中", "遠"]); ax[2].set_title("建議（E）各參數隨距離"); ax[2].grid(alpha=.3); ax[2].legend(fontsize=8)
plt.tight_layout(); plt.savefig(OUT + "/dist_curves.png", dpi=75)
# 圖2：E 的近中遠頻譜（金色＝手機實際放得出的 800 Hz–8 kHz）
fig, ax = plt.subplots(1, 2, figsize=(12, 4))
for j, key in enumerate(("A_volume_only", "E_combined_plus_softer_attack")):
    for lab, p, c in zip(("近", "中", "遠"), CONFIGS[key], ("tab:green", "tab:orange", "tab:red")):
        y = proc(src, ref=D.prms(proc(src, **{k: v for k, v in CONFIGS[key][0].items() if k not in ("lv", "fm")})), **p)[: int(4 * SR)]; F = np.abs(np.fft.rfft(y)) ** 2; f = np.fft.rfftfreq(len(y), 1 / SR)
        edges = np.geomspace(100, 16000, 50); idx = np.digitize(f, edges)
        ax[j].plot(edges[1:], [10 * np.log10(F[idx == i].sum() + 1e-12) for i in range(1, len(edges))], color=c, label=lab)
    ax[j].axvspan(800, 8000, color="gold", alpha=.15); ax[j].set_xscale("log"); ax[j].set_title(("A 只改音量" if j == 0 else "E 組合（建議）") + " 的近中遠頻譜"); ax[j].legend(); ax[j].set_xlabel("Hz（金色＝手機放得出）")
plt.tight_layout(); plt.savefig(OUT + "/dist_spectra.png", dpi=75)
