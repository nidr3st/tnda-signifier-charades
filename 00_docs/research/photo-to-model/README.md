# 照片 → 模型：流程查證與重建示範
> 目標：用授權清楚的真實照片，經深度估計、切層、Blender 重建，做出 2.5D／可與 3D 接合的拼貼場景素材。

| 檔案 | 內容 |
|---|---|
| [report.md](report.md) | 工具與授權查證（成品限 Apache／MIT／CC0／CC BY）、免費 GPU、拍攝指引、工作量預估、缺口 |
| [美術組員照做流程_重建版v1.md](美術組員照做流程_重建版v1.md) | 一張照片到可嵌入網站素材的步驟、輸出規格、自審清單、授權標示欄位 |
| [photo-sources.md](photo-sources.md) | 示範用照片的來源、作者、授權（含需標示的 CC BY 2.0） |
| `images/` | 三輪示範比較圖（每步自審、Blender 組裝、現代照片與運鏡） |
| `../../../04_tools/photo-to-model/` | 管線腳本（深度、前處理、Blender 重建、烘焙示範） |

狀態：示範已跑過三輪；所有示範用照片為 CC0 或 CC BY（原檔未放入 repo，可依 photo-sources.md 重新下載）。成品使用前，每張照片都要填授權標示並登記 `ASSETS.md`。腳本依賴 Python 套件與 Depth Anything V2 Small（Apache-2.0）模型檔，路徑請依環境調整。
