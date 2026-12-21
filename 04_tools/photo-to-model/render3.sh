#!/bin/sh
# 第三輪渲染：先出緩慢推進影片，再出 1920 靜圖。
# 在 04_tools/photo-to-model/ 內執行；輸出目錄自行指定（此處用 out/）。
P=${PYTHON:-python3}
mkdir -p out/dolly out/hires
$P build_recon.py -- ams2 out/dolly dolly 30 800 24 1
$P build_recon.py -- ams2 out/hires still 1 1920 64 1
