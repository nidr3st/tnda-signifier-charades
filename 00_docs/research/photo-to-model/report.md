# 真實照片→模型 流程查證（2026-12-20）
參考圖原檔只供內部評估，未放進 repo。標記：【已查證】=讀到官方頁面（2026-12，部分為快取）；【推測】=判斷；【未測】=沒實跑。

## 結論
主線＝照片→深度→切 6–8 層紙片→Blender 組裝→視差網頁；重點物件才用 TripoSR/TRELLIS 補 3D。

## 授權（成品限 Apache/MIT/CC0/CC BY）
- Depth Anything V2：Small Apache-2.0；Base/Large CC BY-NC【已查證 github.com/DepthAnything/Depth-Anything-V2】
- Depth Anything 3：Small Apache-2.0、Giant CC BY-NC，輸出深度＋相機位置＋GLB/高斯 PLY【已查證 huggingface.co/depth-anything/da3-small、da3-giant】
- TripoSR MIT；TRELLIS MIT、需 16GB 顯卡【已查證 github.com/microsoft/TRELLIS】
- Hunyuan3D：領域排除歐盟、英國、南韓；MAU>100 萬需另請【已查證 huggingface.co/tencent/Hunyuan3D-2/blob/main/LICENSE】→ 阿姆斯特丹組員在歐盟，不用
- Stable Fast 3D：Stability 社群授權（年營收<$100 萬免費）【已查證 stability.ai/license】→ 非 MIT/Apache，只內部
- Meshroom MPL-2.0【已查證】；COLMAP BSD【已查證】；gsplat Apache-2.0、需 CUDA【已查證】；原版 Inria 高斯為非商用【既有知識，未重查】
- Blender MCP：GPL-3.0（2.4.0 起）、含 Poly Haven（免 key）、Hyper3D/Meshy/Tripo/Hunyuan3D（需各自 key）【已查證 github.com/ahujasid/blender-mcp】；需 Blender 在維護者的電腦上
- Poly Haven：CC0、API 要自訂 User-Agent【已查證 polyhaven.com/our-api】
- Unsplash：自家授權，非 CC0【已查證】；Mapillary：CC BY-SA 4.0【已查證】

## 免費 GPU
- HF ZeroGPU：免費帳號每日 5 分鐘，未登入 2 分鐘【已查證 huggingface.co/docs/hub/spaces-zerogpu】
- Kaggle 約每週 30 小時（有人回報，未查證）、Colab 不公布（Google 自述）；皆隨時會變【gpuperhour.com 2026-09 文章】
- 容器無 GPU，連不到 PyTorch 官方下載站【先前實測】→ 容器跑深度模型【未測】

## 拍攝（Meshroom 手冊【已查證】）
側向重疊≥60%、前後≥80%、每張換位置、陰天柔光、不閃光、避免反光透明移動物、不變焦。2.5D 只需 5–9 張、角度差 10–20 度【推測】。

## 預估工作量【推測】
拍照＋授權單：組員 0.5 天；深度＋切層一個地點：0.5 天（首次含環境 1 天）；Blender 組裝：0.5 天／地點；3D 物件：每件 0.5 天，可能失敗；進網頁沿用現有測試頁。

## 沒做／缺口
- 沒用真實多角度照片實跑；沒測連接器（Adobe/Canva/HF/SketchUp）實際切層品質，避免耗額度。
- Openverse 官方文件讀不到；Wikimedia 容器端被 429 限流。
- COLMAP、DepthFlow 沒取到 ≥3 張參考圖。
