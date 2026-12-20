# sound-v1（聲音小樣 v3，試作）
- `index.html` 試聽頁（手機可開；iPhone 先按大按鈕）｜`sound-design.md` 設計說明
- `mp3/`（cards、cues、moments、ambient，約 2.8 MB）｜`wav/`（原檔 27 MB，**不進 repo**，可用 src 重產）
- `src/`：`synth.py`＋`synth2.py` 產生音檔（`python3 src/synth.py wav 2 && python3 src/synth2.py wav`）、`analyze.py` 頻譜自審｜`review/`：三版頻譜圖與數值
- 全部自製合成，無外部素材。
