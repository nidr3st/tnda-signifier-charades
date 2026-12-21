# 照片重建：其餘成果（CC0 與 CC BY 來源）
第一版成果在 `../delivery/`；本資料夾放第一輪與第二輪的其餘成果與輸入照片，全部經深度推估、切層或 Blender 重建改作。

| 路徑 | 內容 | 來源與授權 |
|---|---|---|
| `video/ams2_*.mp4` | 阿姆斯特丹運河橋的四種運鏡（推進、繞轉一次、繞轉循環、快速平移），第二輪 | Fons Heijnsbroek，CC0 |
| `video/run1_rijks_parallax_once.mp4` | 第一輪：舊照片切層視差 | 荷蘭國家博物館館藏，約 1890，CC0 1.0 |
| `images/run2_*.webp` | 第二輪運鏡比較與逐步比較圖（由 PNG 轉 WebP） | 同上 CC0 照片 |
| `inputs/ams1_*`、`khh1_*`、`khh2_*` | 輸入照片（Commons 2400 px 縮圖版） | CC0，作者與頁面見 `../../photo-sources.md` |
| `inputs/khh3_LoveRiver_CCBY2.jpg` | 輸入照片 | **CC BY 2.0**，須標示 |
| `inputs/run1_rijks_200317231_CC0.jpg` | 第一輪輸入 | 荷蘭國家博物館，CC0 |

## CC BY 2.0 標示（khh3）
「Kaohsiung Love River 20180101」，作者 xiquinhosilva，CC BY 2.0（https://creativecommons.org/licenses/by/2.0/），來源 https://commons.wikimedia.org/wiki/File:Kaohsiung_Love_River_20180101.jpg 。已改作：切層、深度推估、重建。使用於成品或網頁時，這段標示須一起出現。

## 深度模型
Depth Anything V2 Small（Apache-2.0），ONNX 轉檔取自 Hugging Face `onnx-community/depth-anything-v2-small`（第一輪紀錄），模型檔不放 repo。
