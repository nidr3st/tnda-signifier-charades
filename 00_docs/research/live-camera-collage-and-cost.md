# 即時鏡頭拼貼化、兩地連線、費用與金鑰（2026-12-20）
標記：【查到】有來源；【推測】我推論，需實測。

## 一、要不要買？
- 網域：不用。GitHub Pages 免費給 https 網址；網站大小≤1GB、流量軟上限100GB/月、需公開 repo（私人 repo 要付費方案）https://docs.github.com/pages/getting-started-with-github-pages/github-pages-limits 【查到】
- 主機：靜態網頁不用。只有「自架 PeerJS 總機」「自架 TURN」才需要主機；用 PeerJS 免費雲端總機就不用 https://peerjs.com/peerserver.html 【查到】（官方建議正式環境自架，【查到】）
- HTML：不用買，是自己寫的檔案（可由 agent 產生）。

## 二、即時鏡頭拼貼化：開源零件
| 零件 | 用途 | 授權 | 手機瀏覽器 |
|---|---|---|---|
| MediaPipe Image Segmenter 的 SelfieSegmenter（人物/背景） https://developers.google.com/edge/mediapipe/solutions/vision/image_segmenter | 摳出人物，做「紙片剪貼」 | MediaPipe 倉庫 Apache-2.0 https://github.com/google-ai-edge/mediapipe 【查到】；文件寫 Web 支援 VIDEO 模式，Pixel 6 單張約 33–35 ms（原生數據，非網頁）【查到】 | 網頁可跑【查到】；iPhone Safari 實際 FPS【查不到】需實測 |
| 自寫 WebGL 濾鏡（邊緣＋色塊化＋紙張紋理＋白邊貼紙描邊） | 拼貼風格本體 | 自己的 | WebGL 適合即時，官方文章說比 2D canvas 快一個量級 https://web.dev/articles/manipulating-live-effects 【查到】 |
| toonshader-webgl https://github.com/aakshayy/toonshader-webgl | 色塊量化＋Sobel 邊緣＋影片降閃爍，可當做法參考 | **GPL-3.0**【查到】→ 直接複製會讓你們整個程式也要 GPL 開源，建議只參考做法不貼程式碼 | 未標示 |
| PixiJS Filters（DotFilter 半色調、OutlineFilter 描邊、PixelateFilter）https://pixijs.io/filters/docs/ | 現成濾鏡積木 | 該頁未寫授權【查不到】，使用前看 repo 的 LICENSE | 未標示 |
| AnimeGAN.js（TensorFlow.js）https://github.com/mrchens/animegan.js | AI 動漫化 | README 未寫授權【查不到】 | 官方只做「照片轉換」，沒有即時數據；【推測】手機即時太重，不建議 |
| WebRTC 官方範例：鏡頭經 canvas 濾鏡再輸出 https://webrtc.github.io/samples/src/content/capture/canvas-filter （倉庫 https://github.com/webrtc/samples ） | 「鏡頭→canvas 濾鏡→串流」的最小範例 | 倉庫頁未寫授權【查不到】 | 瀏覽器範例 |
- AI 風格化（AnimeGAN 類）vs 手寫 WebGL 色塊：【推測】前者更像「畫」，但手機即時不穩；後者可控、輕。拼貼風格本來就是剪貼＋色塊＋白邊，後者就夠。

## 三、兩地交流：骨架 vs 影像
- PeerJS：`peer.connect()` 傳資料；`peer.call(id, mediaStream)` 傳影像；MIT 授權 https://peerjs.com/docs/ 【查到】
- 影像要先濾鏡再傳，用 canvas.captureStream()；MDN 標「廣泛可用」，Safari 無細節；舊文章說 Safari 支援 canvas.captureStream 但 HTMLMediaElement.captureStream 不支援 https://levelup.gitconnected.com/webrtc-capturestream-ios-compatibility-2ba51cdc7207 【查到，2022】；WebKit 另有 iOS「本機播放 captureStream」bug 回報 https://bugs.webkit.org/show_bug.cgi?id=206829 （被標為 181663 的重複，修復版本未見）【查到】→ 讓 iPhone 當「送出端」前必須真機測。
- 頻寬【推測】：480p 影像約 0.5–1 Mbps，10 分鐘約 40–75 MB；骨架幾乎可忽略。若走 TURN，這些流量才算進 TURN 用量。
- 三種方案見圖 5：A 只傳骨架、B 對岸先濾鏡再傳、C 傳原始鏡頭由高雄端濾鏡。我偏向 A 為底、B 或 C 當「最後一刻」特效，且一律有預錄備案。（推測）

## 四、「API 有點恐怖」：費用、金鑰、看不懂
| 選項 | 要帳號？ | 要金鑰？ | 被收費風險 |
|---|---|---|---|
| GitHub Pages | GitHub 帳號 | 不用 | 免費方案不收費；超量是限流（HTTP 429）【查到】 |
| MediaPipe（程式庫＋模型檔） | 不用 | 不用 | 無，在手機端跑 |
| PeerJS 免費總機＋Google STUN | 不用 | 不用（預設 key 即可） | 無 |
| Cloudflare STUN | 不明 | 不用 | 免費、無上限【查到】 |
| Cloudflare TURN | 要 Cloudflare 帳號 | **要，且金鑰必須放伺服器端**（文件：clients never receive the TURN key；範例用 Worker 發臨時憑證，TTL 60 秒–48 小時）https://developers.cloudflare.com/realtime/turn/generate-credentials/ 【查到】 | 前 1000 GB 免費，之後每 GB 0.05 美元【查到】；文件沒提帳單上限／警報【查不到】；是否需綁信用卡【查不到】 |
| Metered TURN | 要註冊 | 要 API key，範例把 key 放在瀏覽器請求網址裡【查到】，文件無安全建議 | 定價頁：免費方案 500 MB／月、**硬上限不會超收**【查到】；但 Open Relay 頁寫 20 GB／月【查到，兩頁數字不一致，以註冊後後台為準】 |
| Cloudflare Workers（發憑證用） | 要帳號 | — | 免費方案每日 10 萬次請求；超過後的行為文件未寫明【查不到】 |
最安全的做法：
1. 第一階段完全不碰 TURN：只用 GitHub Pages＋PeerJS 免費總機＋免費 STUN，連不上就切預錄。費用風險＝0、沒有任何金鑰。
2. 要 TURN 再選「硬上限」的（Metered 免費方案），金鑰外洩最壞只是額度被用完而非被扣款（【推測】依其「硬上限」描述）。
3. 若用 Cloudflare TURN：金鑰只放 Worker，TTL 設短，註冊後先去帳單頁找花費警報／上限（我沒查到文件，要實際確認）。
4. 金鑰不要寫進 GitHub 公開 repo（repo 是私人的，但 GitHub Pages 需公開 repo，所以公開的網頁檔裡不能有任何秘密）。
5. 本專案不需要任何付費 AI API。
