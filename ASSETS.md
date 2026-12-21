# ASSETS｜素材與授權登記
> 規則：**來源或授權查不到，一律不進 repo。** 新增任何圖片、字型、影片、音效、程式庫、模型檔，都要在本表加一列，缺欄位的 PR 不得合併。
> 最後更新：2026-12-21

## 1. 登記表（新增請照格式往下加）
| 檔案／資料夾 | 類型 | 來源網址或作者 | 授權 | 可公開？ | 進成品？ | 備註 |
|---|---|---|---|---|---|---|
| 01_proto-web/assets/backgrounds/layers/（ams2_back.webp、ams2_occ_near.webp、ams2_occ_far.webp、ams2_ground.json） | 圖（照片改作）＋資料 | 同阿姆斯特丹背景：Fons Heijnsbroek 的 CC0 照片（Reguliersgracht 磚橋） | CC0（原照片），改作為本專案 | 是 | 是（網頁站位分層，示意） | 背景、遠近兩張遮擋層（車、欄杆等比腳底更近的東西）、手標可站範圍與人高公式；畫面標「示意」並附署名 |
| 01_proto-web/assets/backgrounds/ams.webp | 圖（照片改作） | Wikimedia Commons：Amsterdam free canal photo with brick old bridge, location Reguliersgracht 01-2022；作者 Fons Heijnsbroek；https://commons.wikimedia.org/wiki/File:Amsterdam_free_canal_photo_with_brick_old_bridge,_location_Reguliersgracht_01-2022,_Fons_Heijnbroek.jpg | CC0（原照片），改作為本專案 | 是 | 是（網頁背景，示意） | 經深度重建與 Blender 重新打光；畫面標「示意」並附署名文字 |
| 01_proto-web/assets/backgrounds/khh.webp | 圖（照片改作） | Wikimedia Commons：Kaohsiung Love River 20180101；作者 xiquinhosilva；https://commons.wikimedia.org/wiki/File:Kaohsiung_Love_River_20180101.jpg | CC BY 2.0（必須顯示作者與授權） | 是 | 是（網頁背景，示意） | 經深度重建與重新打光；畫面顯示「示意｜照片：xiquinhosilva｜CC BY 2.0｜經重建與打光改作」；署名資料 `assets/backgrounds/CREDIT.json`；深度模型 Depth Anything V2 Small（Apache-2.0） |
| 03_collage-render/avatar-kit/parts、icons、stickers、scenes、previews（參考圖總圖除外） | 圖 | 美術以程式與手繪邏輯自製（本專案） | 本專案自有 | 是 | 是 | 頭是地標替身，非照片；逐檔來源待美術補 |
| 00_docs/proposal/meaning-v1/、archive/*（示意圖、截圖、影片） | 圖／影片 | 本專案自製 | 本專案自有 | 是 | 否 | 示意用 |
| 01_proto-web/demo（mp4） | 影片 | 本專案錄製 | 本專案自有 | 是 | 否 | |
| 00_docs/research/photo-to-model/images/（3 張比較圖） | 圖 | 本專案以腳本產生；內含的示範照片為 Wikimedia Commons 的 CC0 與 CC BY 2.0（作者與頁面見 00_docs/research/photo-to-model/photo-sources.md；CC BY 2.0 的 khh3 作者 xiquinhosilva，需標示）及其深度、重建衍生圖；經 Blender 重建改作 | CC0／CC BY 2.0（標示於 photo-sources.md） | 是 | 否（研究示範） | 照片到模型流程示範 |
| 00_docs/research/photo-to-model/delivery/input_2400.jpg | 圖（照片） | Wikimedia Commons：Amsterdam free canal photo with brick old bridge, location Reguliersgracht 01-2022（作者 Fons Heijnsbroek；頁面見 delivery/CREDIT.json） | CC0 | 是 | 否（研究示範） | 輸入照片，可自願標示作者 |
| 00_docs/research/photo-to-model/delivery/out/（重建影片、靜幀、並排比較圖） | 影片／圖 | 由上列 CC0 照片經 Depth Anything V2 Small（Apache-2.0）深度估計與 Blender 重建、打光改作 | CC0 衍生（可自願標示 Fons Heijnsbroek） | 是 | 否（研究示範） | 未帶入 CC BY 2.0 的愛河照片 |
| 00_docs/research/photo-to-model/outputs/（5 支 mp4、2 張 WebP、5 張輸入照片） | 影片／圖／照片 | 輸入照片為 Wikimedia Commons（CC0）、荷蘭國家博物館（CC0）與 1 張 CC BY 2.0（xiquinhosilva，標示見該資料夾 README）；影片與圖為本專案重建改作 | CC0；khh3 為 CC BY 2.0（須標示） | 是 | 否（研究示範） | 第一輪與第二輪的其餘成果 |
| 04_tools/photo-to-model/pipeline_run2.py、render3.sh | 腳本 | 本專案自寫；第二輪深度與空間感加強、第三輪渲染步驟 | 本專案自有 | 是 | 否（研究示範） | 與 build_recon.py、prep3.py 同組；模型檔不放 repo |
| 00_docs/art-direction/timediff/（motion1–4 的 mp4 與 png／jpg） | 圖／影片 | 本專案自製概念示意：人偶與背景沿用自畫造型庫，無外部像素；參考圖未放入 repo | 本專案自有 | 是 | 否（示意） | 兩地時差視覺的方向評估 |
| 01_proto-web/vendor/mp/（vision_bundle.mjs、wasm、pose_lite.task） | 程式庫／模型 | https://github.com/google-ai-edge/mediapipe | Apache-2.0（模型檔授權依官方模型卡，**待逐項核對**） | 是（需保留授權聲明） | 是 | |
| 00_docs/research/ux-review-v1/images/（9 張問題板與介面設計示意） | 圖 | 本專案自製，場景與化身用自畫造型庫，無第三方截圖 | 本專案自有 | 是 | 否（審查示意） | UX 審查 |
| 01_proto-web/assets/avatar-kit/ | 圖 | 同造型庫 | 本專案自有 | 是 | 是 | |
| 03_collage-render/avatar-kit-v9/parts/（@2x 部件 PNG） | 圖 | 本專案自繪（程式剪紙＋紙雕光影），無外部素材 | 本專案自有 | 是 | 尚未接入（候選） | 見 00_docs/art-direction/art-v8/art-v8-spec.md |
| 03_collage-render/avatar-kit-v8/ | 圖／設定／腳本 | 本專案自繪（人物部件、圖示、場景、貼紙、建置腳本） | 本專案自有 | 是 | 是（現行造型庫的來源版本） | 與 01_proto-web/assets/avatar-kit/ 對應 |
| 00_docs/art-direction/art-v8/boards/、versions/（WebP） | 圖 | 本專案自繪的示意板與製作過程圖，由 PNG 轉 WebP；不含測試照與參考圖 | 本專案自有 | 是 | 否（示意） | 授權不明的板已排除，清單見 art-v8/README.md |
| 00_docs/art-direction/art-v8/src/、timediff/src/、04_tools/photo-to-model/earlier-runs/ | 腳本 | 本專案自寫；部分腳本檔內提到授權未確認的測試照檔名，檔案本身不在 repo | 本專案自有 | 是 | 否 | 路徑需自行修改 |
| 00_docs/proposal/script-v1/images/ | 圖 | 本專案自製（Python PIL 示意圖，無外部素材） | 本專案自有 | 是 | 否 | 劇本示意 |
| 00_docs/research/net-backup/images/（5 張連線說明圖） | 圖 | 本專案自製（Python PIL 繪製，無外部素材，字型文泉驛正黑僅用於繪製） | 本專案自有 | 是 | 否 | 連線備案說明用 |
| 字型 | 字型 | 網頁只指定 `Noto Sans TC` 名稱，**未內嵌字型檔** | Noto Sans TC 為 SIL OFL 1.1 | 是 | 是 | 若日後內嵌要附授權 |
| 00_docs/art-direction/fonts/NotoSerifTC.ttf、OFL.txt | 字型 | Google Fonts 的 Noto Serif TC（來源見 fonts/README.md） | SIL OFL 1.1（附 OFL.txt） | 是 | 是（可嵌入成品） | 不可單獨販售字型檔 |

## 2. 已移出 repo（授權不明或屬他人作品；2026-12-21）
| 原路徑 | 內容 | 移出原因 |
|---|---|---|
| 00_docs/art-direction/refs/、03_collage-render/avatar-kit/style-refs/（各 9 張，重複） | Hoch、DasUndbild、Picasso、bboard、zines、Tuntex、Pier-2、Harbor、Wendingen（來源自稱 Wikimedia） | 未逐張確認作者與授權；Hoch 為近代藝術家作品，授權風險高 |
| 00_docs/art-direction/images/參考對應圖.png、avatar-kit/previews/style_ref_map.png | 內含上列參考圖的對照總圖 | 內含授權不明圖 |
| 00_docs/art-direction/materials/素材來源比較.png | 內含上列參考圖縮圖 | 同上 |
| 00_docs/proposal/archive/story-card-ref/images/（8 張 jpg） | 他人遊戲（Questline、Storyteller 等）截圖 | 他人作品，無授權 |
| 00_docs/flowcharts/method/ref-images/、own-images/ | 取自他人 Canva 作品的參考圖與截圖，含他人姓名欄位 | 他人作品＋個資 |

## 3. 規則
1. **參考圖與測試照只供內部評估**，授權不明不得放進 repo 或成品。要參考就記「網址、作者、授權」，不放圖檔。
2. 成品只用可確認授權的素材：組員自拍（要確認有權使用，並取得入鏡者同意）、自己掃描的紙品、自繪部件、CC0／公有領域（記出處）。CC BY／BY-SA 要署名，BY-SA 會要求衍生物用同授權，用前先問擁有者。
3. 別人的作品（Canva 範本、非自由授權的 Wikimedia 檔案、遊戲截圖、品牌圖）不得直接放入。
4. 程式：不貼 GPL 程式碼（例如 toonshader-webgl 是 GPL-3.0，只參考做法）；用第三方函式庫要記名稱與授權（MediaPipe Apache-2.0、PeerJS MIT）；授權沒寫明的先看其 LICENSE 再用。
5. 字型要確認可嵌入網頁與展演使用。
6. 真人鏡頭：拍到的人要取得同意；不放清楚人臉與車牌；阿姆斯特丹組員的即時鏡頭先拼貼化。
7. AI 生成圖若使用，記平台與條款，不作主視覺。

## 4. 美術串新增（風格評估與造型庫 v6 更新）
| 檔案／資料夾 | 類型 | 來源 | 授權 | 可公開？ | 進成品？ | 備註 |
|---|---|---|---|---|---|---|
| 00_docs/art-direction/style-eval-v7/src/ | 程式 | 美術自寫 | 本專案自有 | 是 | 否 | 腳本會讀測試照，測試照不在 repo，無法直接重跑 |
未放入（含授權未確認的測試照）：style-eval-v7/images 全部、avatar-update-v6 的「抵達的一刻」與「片段卡」示意圖。

## 5. 連線層新增（v10）
| 檔案 | 類型 | 來源 | 授權 | 備註 |
|---|---|---|---|---|
| 01_proto-web/vendor/peerjs/peerjs.min.js（v1.5.5） | 程式庫 | https://github.com/peers/peerjs（npm `peerjs`） | MIT（授權檔在同資料夾） | 只用免費公用總機與免費 STUN；TURN 帳密由各人貼在瀏覽器，不進 repo |
| 00_docs/overview-images/overview-1page.png（由 04_tools/overview/make_overview_png.py 產生） | 圖 | 本專案以 Pillow 程式自繪，無外部素材；圖中文字以文泉驛正黑（WenQuanYi Zen Hei，GPL＋字型例外，可用於產出文件）渲染成點陣圖，未內嵌字型檔 | 本專案自有 | 是 | 否（導讀圖） | 總覽導讀用 |
| 00_docs/overview-images/handoff-art.png、file-guide.png、status.png、art-report.png | 圖 | 本專案以 Pillow 自繪；file-guide.png 內含本專案原型（stage.html、costume.html）的畫面截圖；文字以文泉驛正黑渲染成點陣圖，未內嵌字型檔 | 本專案自有 | 是 | 否（說明圖） | 美術接手與導覽用 |
| 00_docs/art-direction/timediff/motion5/（1 mp4、1 png、1 jpg） | 影片／圖 | 本專案自製概念示意（固定中景、墨沿影子疊印），無外部素材 | 本專案自有 | 是 | 否（示意） | 兩地時差視覺方向（甲案）的動態示意 |
| 00_docs/art-direction/timediff/blend-vs-overprint.png | 圖 | 本專案自製的概念示意（混色與疊印前後對照），無外部素材 | 本專案自有 | 是 | 否（示意） | 兩地時差融合畫面的選項說明 |
| 00_docs/proposal/card-draft-v1/images/（3 張草稿圖與空白範本） | 圖 | 本專案以 Pillow 自繪，無外部素材；文字以文泉驛正黑渲染成點陣圖，未內嵌字型檔 | 本專案自有 | 是 | 否（草稿） | 牌內容初版 |

## 6. 聲音小樣（sound-v1，v16）
| 檔案 | 類型 | 來源 | 授權 | 可公開？ | 進成品？ | 備註 |
|---|---|---|---|---|---|---|
| 01_proto-web/tech/sound-v1/mp3/（mp3，分 cards／cues／moments／ambient／demo／binaural） | 音效 | 本專案以 Python（numpy、scipy）程式合成，無任何外部錄音或素材；程式在 04_tools/sound-v1/src/，可重現 | 本專案自有 | 是 | 待定（試作小樣） | wav 原檔（27 MB）不放 repo |
| 04_tools/sound-v1/review/ | 圖 | 自審頻譜圖（matplotlib 產生） | 本專案自有 | 是 | 否 | |
| 聲音來源評估（Freesound、Kenney、Sonniss、ElevenLabs 等） | 文件 | 見 sound-design.md 第 4 節 | — | — | — | 只評估，**沒有**下載或放入任何外部音檔 |
| 耳機空間音訊測試檔（mp3/binaural/） | 音效 | 聲源為本專案合成（腳步、衣物、類人聲低語、碎粒）；經瀏覽器內建 PannerNode（HRTF）與 Google Resonance Audio（Apache-2.0，npm `resonance-audio`）離線渲染；早期版本用 MIT KEMAR HRIR（Python 套件 slab 內附，使用須註明 MIT Media Lab） | 合成聲源為本專案自有；Resonance Audio＝Apache-2.0 | 是（保留 Apache-2.0 授權聲明與 KEMAR 來源） | 否（試作） | 沒有使用任何外部錄音 |
## 5. 補登（2026-12-21 盤點發現尚未登記的資料夾）
| 檔案／資料夾 | 類型 | 來源 | 授權 | 可公開？ | 進成品？ | 備註 |
|---|---|---|---|---|---|---|
| 01_proto-web/clips/（18 個 json） | 動作資料 | 專案內產生的姿勢關鍵格（無外部動作捕捉資料）；**製作者待確認** | 待確認 | 待確認 | 否（原型示範用） | 由 stage.html、play.html 讀取 |
| 00_docs/proposal/after-flip-v1/（5 張 png） | 圖 | 專案說明示意圖；**製作者待確認** | 待確認 | 是（無外部素材，待製作者確認） | 否 | 翻牌後方案示意 |
| 00_docs/research/net-diagrams/（5 張 png） | 圖 | 專案連線說明圖；**製作者待確認** | 待確認 | 是（無外部素材，待製作者確認） | 否 | 與 net-backup/images 同類 |
| 00_docs/flowcharts/v9-2/png、simple（WebP，由 PNG 壓縮；含第 22 頁 F7、第 23 頁 F4 草案、第 24 頁 F8 補頁，自繪簡圖；合成多頁 PDF 操作流程圖.pdf；產生腳本 04_tools/flowchart-pages/fb_page.py） | 圖 | 專案流程圖；內含示意畫面 | 本專案自有 | 是 | 否 | 若內嵌測試照需另行確認，見第 2 節 |

## 6. 聲音小樣（sound-v1，v16）
| 檔案 | 類型 | 來源 | 授權 | 可公開？ | 進成品？ | 備註 |
|---|---|---|---|---|---|---|
| 01_proto-web/tech/sound-v1/mp3/（mp3，分 cards／cues／moments／ambient／demo／binaural） | 音效 | 本專案以 Python（numpy、scipy）程式合成，無任何外部錄音或素材；程式在 04_tools/sound-v1/src/，可重現 | 本專案自有 | 是 | 待定（試作小樣） | wav 原檔（27 MB）不放 repo |
| 04_tools/sound-v1/review/ | 圖 | 自審頻譜圖（matplotlib 產生） | 本專案自有 | 是 | 否 | |
| 聲音來源評估（Freesound、Kenney、Sonniss、ElevenLabs 等） | 文件 | 見 sound-design.md 第 4 節 | — | — | — | 只評估，**沒有**下載或放入任何外部音檔 |
| 耳機空間音訊測試檔（mp3/binaural/） | 音效 | 聲源為本專案合成（腳步、衣物、類人聲低語、碎粒）；經瀏覽器內建 PannerNode（HRTF）與 Google Resonance Audio（Apache-2.0，npm `resonance-audio`）離線渲染；早期版本用 MIT KEMAR HRIR（Python 套件 slab 內附，使用須註明 MIT Media Lab） | 合成聲源為本專案自有；Resonance Audio＝Apache-2.0 | 是（保留 Apache-2.0 授權聲明與 KEMAR 來源） | 否（試作） | 沒有使用任何外部錄音 |
