# 美術檔案對照表（檔案、用途、腳本與產出對應、怎麼重跑）

| 美術項目 | 成果位置 | 腳本位置 | 怎麼重跑 | 狀態 |
|---|---|---|---|---|
| 造型庫 v8（1 倍） | `03_collage-render/avatar-kit-v8/`、原型使用的 `01_proto-web/assets/avatar-kit/` | `03_collage-render/avatar-kit-v8/src/`、`00_docs/art-direction/art-v8/src/` | 見 `art-v8/README.md` 重跑段 | 已在 main |
| 造型庫 v9（2 倍候選） | `03_collage-render/avatar-kit-v9/` | 同 v8 腳本，尺寸參數加倍 | 同上 | 已在 main，尚未接入原型 |
| 美術 v8 規格與版本記錄 | `00_docs/art-direction/art-v8/art-v8-spec.md`、`tools-and-sources.md` | 無 | 無 | 已在 main |
| 美術 v8 示意板與製作過程圖 | `00_docs/art-direction/art-v8/boards/`、`versions/` | `00_docs/art-direction/art-v8/src/` | `build_all.py` | 本 PR（授權清楚的部分） |
| 風格評估 v7 | `00_docs/art-direction/style-eval-v7/` | `style-eval-v7/src/run1–7.py` | 依序執行 | 已在 main |
| 時差視覺 motion1–5 | `00_docs/art-direction/timediff/motion1–5/` | `00_docs/art-direction/timediff/src/`（含對照 README） | 見 `timediff/src/README.md` | 影片已在 main，腳本本 PR |
| 照片重建第一版（run3） | `00_docs/research/photo-to-model/delivery/` | `04_tools/photo-to-model/`（`pipeline_run2.py`、`prep3.py`、`build_recon.py`、`render3.sh`） | 見 `00_docs/research/photo-to-model/美術組員照做流程_重建版v1.md` | 已在 main |
| 照片重建 run1／run2 腳本 | 無（成品圖見 `photo-to-model/images/`） | `04_tools/photo-to-model/earlier-runs/` | 參考用，路徑需自行改 | 本 PR |
| 紙材質 | `00_docs/art-direction/art-v8/versions/` 的 real_* | `art-v8/src/paper_real.py`、`paper.py` | `render_real_all.py` | 本 PR |
| 流程圖 v9.2 | `00_docs/flowcharts/v9-2/` | 專案資料夾（未放） | 重出 v9.3 時一併處理 | 圖片已在 main |

## 刻意沒放（授權不明或未確認）
- 參考圖（`refs/`、參考對應板 10–14）、含測試照的示意板與過程圖（展示板、診斷板、片段卡、抵達的一刻、新舊對照、2.5D 切層）。
- 外部 AI 生成嘗試（`hf-v1/`、`generated/`），條款未確認。
- 字型 NotoSerifTC：開源字型，請自行從 Google Fonts 或 Noto 官方下載。

## 選點與照片到模型流程（背景照片之後要替換成實際地點）
1. 在 `art-v8/location-candidates.md` 挑地點（高雄、阿姆斯特丹各幾個），確認授權（CC0／公有領域／CC BY）與可用性。
2. 取得原照片（維基共享資源檔案頁），記下作者、授權、網址。
3. 依 `04_tools/photo-to-model/` 的流程做深度重建、切層、再打光，輸出網頁背景。
4. 放進 `01_proto-web/assets/backgrounds/`，登記 `ASSETS.md` 與 `CREDIT.json`；畫面標「示意」並顯示署名。

## 站位分層（人偶站進照片場景）
- 分層資料：`01_proto-web/assets/backgrounds/layers/`（阿姆斯特丹：背景、近遠兩張遮擋層、`ams2_ground.json` 的可站範圍與人高公式）；程式在 `01_proto-web/render/playview.js`。
- 高雄還沒接：站位粗估，原圖左下角有攝影師小字浮水印，要先裁掉。
- 之後換成深度視差版時，沿用同樣的疊放順序：背景、腳底陰影、人偶、遮擋層。

