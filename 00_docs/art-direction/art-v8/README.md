# 美術 v8 資料夾導覽
| 路徑 | 內容 |
|---|---|
| `art-v8-spec.md` | 調整規格與版本記錄（先讀這份） |
| `tools-and-sources.md` | 工具與資料庫比較 |
| `boards/` | 授權清楚的示意板（WebP）：部件總覽、人偶組合、兩城街景 |
| `versions/` | 製作過程圖（WebP）：人偶、場景、質感版本 |
| `src/` | 產生上述圖片的 Python／Blender 腳本 |
| `../../../03_collage-render/avatar-kit-v8/`、`avatar-kit-v9/` | 造型庫 v8 與 2 倍候選版 v9 |

## 重跑腳本
- 腳本是從專案工作環境原樣放入，內含該環境的路徑（`/mnt/...`、`/tmp/...`）；重跑時請先把輸入與輸出路徑改成自己的資料夾。
- 需要的套件：Python 3、Pillow、NumPy、OpenCV；`blender_*`、`scene_*`、`render_real_*` 需要 Blender（PyPI `bpy`）。
- 入口：`build_all.py`（整套）、`scene_khh.py`／`scene_ams.py`（場景）、`parts.py`／`sheetparts.py`（部件）、`paper.py`／`paper_real.py`（紙材質）、`pose.py`（姿勢）。

## 刻意沒放（原因）
| 內容 | 原因 |
|---|---|
| 展示板 00、診斷板 03／04、片段卡 07、抵達的一刻 08、新舊對照 09 | 內含授權未確認的測試照 |
| 參考對應板 10–14、`refs/` | 內含授權不明的參考圖，只供內部評估 |
| `versions/` 中的 arrival_*、cards_*、p25d | 同上（測試照或以測試照切層） |
| 字型 NotoSerifTC | 檔案 17 MB；開源字型，請自行下載（Google Fonts／Noto 官方） |
| `hf-v1/`、`generated/` | 外部 AI 生成嘗試，授權與條款未確認 |
