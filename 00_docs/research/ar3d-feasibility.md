# 3D／AR 可行性評估（2026-12-20）
> 專案資料夾內的評估報告；測試頁與素材（約 25 MB）未放進 repo。專案期望與待評估問題見 `00_docs/HANDOFF.md` 第 5.5 節。
標記：【已查證】讀到文件／頁面；【已實測】在容器裡跑過；【推測】合理判斷；【待實機】要用手機實測。
**重要限制：容器沒有手機也沒有真 GPU（用軟體繪圖），所以沒有任何「手機 FPS」的已實測數字。**

## 一句話結論
1. **真 3D 建模不建議**；**「真實照片切成多層紙片＋視差」(2.5D) 建議當主線**，已用駁二舊照做出可動的測試，6 層、WebP 142 KB。
2. **AR 的最小可行版＝「相機畫面當背景，2.5D 紙雕疊上去」**，iPhone 和 Android 都能做。真正放在桌面上的 WebXR AR 只有 Android Chrome。
3. 本文的「2.5D」指照片切層、有景深的做法。

## 一、網頁 AR 現況
- iPhone Safari 沒有 WebXR，也沒有 immersive-ar；網站（2026-06 更新）寫 Apple 沒有宣布要加【已查證，二手來源 abratabia】。維基列 WebXR 在 visionOS（Vision Pro）的 Safari 有支援，手機 Safari 沒寫【已查證】。
- Android Chrome 79 起支援 WebXR，AR 走 ARCore，要手機有 ARCore【已查證，維基＋abratabia】。
- model-viewer（Google，Apache-2.0）：同一個 GLB，Android 走 WebXR 或 Scene Viewer，iPhone 走 AR Quick Look（USDZ 由 USDZExporter 自動轉）。Quick Look 是系統內建的**靜態放置**，不能即時同步、不能放我們的互動【已查證，deepwiki 與官方文件】。
- 8th Wall：雲端平台 2026-02-28 已關閉；改成 8thwall.org 開源。引擎框架 MIT（含圖像目標、臉部特效），SLAM 只有二進位版（授權涵蓋商用與非商用）；文件與工具還在搬家【已查證，Niantic 官方文章】。是否好用、iPhone Safari 效果，沒查到也沒測【待實機】。
- MindAR：MIT，純 JS，圖像追蹤＋臉部追蹤；開發版 10 MB 以上【已查證，GitHub】。要印圖卡、學新工具，不建議在 1/14 前碰。
- 鏡頭疊合：`getUserMedia` 後鏡頭＋透明 WebGL；測試頁已寫，容器用假鏡頭跑通【已實測，僅假鏡頭】。真手機畫面與權限【待實機】。LINE／IG 內建瀏覽器常會擋鏡頭與感測器【推測】，要請大家用 Safari／Chrome 開。

## 二、「真實照片」要怎麼變立體
- 照片→真 3D（photogrammetry／高斯潑濺）：要同一個靜止場景的幾十到幾百張照片。免費工具：Meshroom（MPL-2.0）、COLMAP（BSD）要 NVIDIA 顯卡；手機 App 有 RealityScan（免費）、KIRI（免費 150 張）、Polycam 免費版 10 次、匯出只有 glTF（Meshy 2026-10 整理，條款會變）【已查證】。街景這種大場景會糊成「泥塑」，**和紙雕拼貼風衝突**【推測】；容器沒有顯卡也沒能下載模型，沒實測。
- 單張照片→3D（TripoSR 等）：適合單一物件，不適合場景【推測】。
- **照片切層 2.5D（建議）**：一張照片切成 6 張紙片，放在不同深度。做法與效果見示意圖 1，測試頁選「照片切 6 層（駁二）」。

## 三、已實測的 2.5D 數字（容器軟體繪圖，只看結構，不代表手機）
| 項目 | 結果 |
|---|---|
| 駁二照片 6 層 | PNG 1.88 MB → WebP 142 KB【已實測】 |
| draw calls | 6–7【已實測】 |
| 貼圖估計記憶體 | 約 24 MB（1024×768 × 6 層，含 mipmap 粗估）【已實測，粗估】 |
| 美術 v8 場景烘成 7 層 | PNG 4.2 MB、draw calls 8、貼圖約 51 MB【已實測】；原本 156 片獨立貼圖 draw calls 150+【已實測】 |
| 疊 20 張額外全幅半透明層 | 軟體繪圖 FPS 明顯掉（約 60→27），方向代表「重疊面積是成本」；手機數字【待實機】 |
- 結論：**層數要少（6–8 層）、每層裁到物件範圍或縮圖，不要一片一張貼圖**。大面積透明重疊是主要成本【推測，方向有軟體繪圖旁證】。
- 手機 FPS、iPhone 記憶體上限【待實機】：請用測試頁各測 7 層與 156 片。

## 四、2.5D 的已知缺點（自審）
1. 被擋住的背景要「補洞」，傾斜時會看到糊（天空已用漸層補；建築被擋住的牆仍有糊塊）。
2. 剪紙邊目前是**以多邊形手描**；真正做要請美術用 Canva／Adobe 去背與「分離圖層」工具（兩個連接器都有，尚未試）。
3. 這張測試照是舊檔（授權未確認，只內部），成品要用組員拍的或 CC0／CC BY。
4. 版本紀錄：v1 用 GrabCut 自動切，白牆和白路燈分不開，失敗；v2 改手動多邊形，但用顏色判天空，把藍色看板當天空，失敗；v3 改整棟建築手畫多邊形；v4 補天空漸層（天空從綠色塊改成淺藍）。v1、v2 的圖沒有留檔，只留 v4 與視差截圖（`images/process/`）。

## 五、與現有設計的相容性
- 手指拖曳：測試頁已做（拖曳紙人、無傾斜時拖曳改視差）。傾斜 iPhone 要按鈕授權、需 https【已查證，見 report-phone-capabilities.md】。
- 遞接／同框 10 秒：2.5D 只是背景，不衝突。兩機位置同步沿用 PeerJS，測試頁第 ④ 頁已寫；容器連不到 PeerJS 雲端，**跨國沒測**。
- 聲音：不受影響。
- 風險：同框時兩邊畫面要有「骨架驅動的人偶」，2.5D 場景要留出人偶站的位置與深度。

## 六、建議（含最小可行版）
- **主線（1/14 前做得完）**：把現有美術場景改成 6–8 層紙片＋陀螺儀／手指視差。估 1–2 天整合（推測）。
- **選配（做完主線才做）**：鏡頭＋紙雕疊合（約 1 天）；兩機同框傳位置（約 1 天，需跨國實測）。
- **彩蛋**：Android 桌面 AR、iPhone Quick Look（GLB 1.9 MB 已備）。
- **不做**：真 3D 建模、MindAR／8th Wall。
- 需要維護者決定：①是否以「2.5D 照片切紙片」當美術主線（已列入基本條件）；②是否把測試頁放上 GitHub Pages，才能用兩支手機（需 https）實測。

## 七、檔案
- 測試頁 `tech-checks/ar3d-lab/index.html`（要 https；vendor 內含 three 與 model-viewer 與 PeerJS，MIT／Apache-2.0／MIT）
- 示意圖 `images/1_照片切紙片_2.5D.png`、`2_AR能做到哪一步.png`、`3_雙城兩機同框.png`、`4_方案比較表.png`；過程圖 `images/process/`
- 切層腳本 `photo-to-layers.py`

## 來源（2026-12-20 讀取，部分為快取）
- Niantic 8th Wall 開源：https://info.nianticspatial.com/blog/8th-wall-open-source
- 8th Wall GitHub：https://github.com/8thwall/8thwall
- WebXR 維基：https://en.wikipedia.org/wiki/WebXR
- WebXR 裝置支援（abratabia）：https://www.abratabia.com/webxr-games/webxr-device-support.php
- model-viewer AR 功能：https://deepwiki.com/google/model-viewer/4.5-augmented-reality-features
- model-viewer 授權：https://modelviewer.dev/docs/faq.html
- MindAR：https://github.com/hiukim/mind-ar-js
- 免費 photogrammetry 整理（Meshy）：https://www.meshy.ai/blog/free-photogrammetry-software
