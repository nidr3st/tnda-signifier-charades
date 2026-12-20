# 照片重建第一版成果（阿姆斯特丹 Reguliersgracht）
> 用一張 CC0 照片，經深度估計、重建網格與 Blender 重新打光，做出可當美術起點的示範。照做步驟見上層的 [美術組員照做流程_重建版v1.md](../美術組員照做流程_重建版v1.md)，待優化清單在該文件第 9 節與 `00_docs/STATUS.md`。

| 檔案 | 內容 |
|---|---|
| `input_2400.jpg` | 輸入照片（2400 px；作者 Fons Heijnsbroek，CC0） |
| `CREDIT.json` | 授權標示：來源網址、作者、授權、模型（Depth Anything V2 Small，Apache-2.0）、真與假的說明 |
| `out/ams2_重建_緩慢推進.mp4` | 緩慢推進影片（約 0.9 MB） |
| `out/ams2_重建_still_1920.jpg` | 1920 px 靜幀 |
| `out/R4_分層vs重建_並排.jpg` | 分層紙片（舊）與重建＋打光（新）的並排比較 |

腳本在 `04_tools/photo-to-model/`（深度、前處理、Blender 重建）。第一版的已知限制：水面影子、天空過曝、深度細節不準，詳見待優化清單。
