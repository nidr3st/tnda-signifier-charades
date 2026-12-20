# 展演技術不確定項查證（2026-12-20）

標記：【查到】＝有來源直接寫明；【推測】＝我依資料推論，要實測才算數。

## 1. iPhone Safari 跑 MediaPipe＋開鏡頭
- 【查到】MediaPipe Web 版是 `@mediapipe/tasks-vision`，有 VIDEO 模式吃即時鏡頭；`detectForVideo()` 會卡住主執行緒，官方建議用 Web Worker。33 個身體關鍵點。
  來源：https://developers.google.com/edge/mediapipe/solutions/vision/pose_landmarker/web_js 、 https://developers.google.com/edge/mediapipe/solutions/vision/pose_landmarker
- 【查到】iOS 上只有 Safari 本身（與加到主畫面的網頁）可靠支援鏡頭；舊資料指出 App 內建瀏覽器（WKWebView，如 LINE/IG 內開）曾不支援，需提示「請用 Safari 開」。要用 playsinline；要先 getUserMedia 才拿得到鏡頭清單；同類型再次呼叫 getUserMedia 會讓前一個軌道靜音。
  來源：https://webrtchacks.com/guide-to-safari-webrtc/ （2018–2020 年文章，iOS 版本很舊，細節要實測）
- 【查到】https 是必要條件（getUserMedia 只在安全環境可用），所以「區網 http://192.168…」在 iPhone 上開不了鏡頭。（通則，來源見上述 WebKit 相關文件；本點我沒有找到單一權威頁逐字寫 iOS，標為通則）
- 【查到】已知 bug：WebKit 321693，iOS 27 beta 5 上，把仍在擷取的鏡頭 video 設 display:none 並同時播放另一支影片，會讓 GPU 程序崩潰、頁面重載；回報者正是用 MediaPipe PoseLandmarker（GPU/WebGL2）。已被標為重複並說「近期已修」。
  來源：https://bugs.webkit.org/show_bug.cgi?id=321693
  → 對策：鏡頭 video 不要 display:none（用 opacity:0 或縮小），避免擷取中切換影片。
- 【查到】MediaPipe GPU 與 CPU 速度差異在不同版本回報不一，無 iOS Safari 的公開跑分。來源：https://github.com/google-ai-edge/mediapipe/issues/6041（macOS Python，僅參考）
- 【查不到】iPhone Safari 上 Pose 的實際 FPS 數字，我沒找到可信公開數據。【推測】用 lite 模型、降低解析度（如 480×360）、隔幀推論，多數近年 iPhone 應可到可用速度，但必須在使用者與組員的真機實測。
- 展演風險：若只有一端（高雄）需要鏡頭，阿姆斯特丹端只收骨架資料，可大幅降低風險。

## 2. WebSocket 經 Tailscale Funnel；WebRTC 跨國
- 【查到】Funnel 官方文件沒寫 WebSocket；維護者 bradfitz 說明 Funnel 是 TCP 代理，不終止 TLS、不看內容，所以不分 HTTP 或 WebSocket。同一 issue 顯示 WebSocket 升級請求確實能到後端（另有「查詢參數遺失」的未決回報，可用訊息內帶資料避開）。
  來源：https://github.com/tailscale/tailscale/issues/18651 、官方文件 https://tailscale.com/docs/features/tailscale-funnel
- 【推測】因此 WebSocket 應可通，但官方未保證，須實測。
- 【查到】Funnel 仍標示 beta；連接埠只有 443/8443/10000；流量上限不公開且不可調；網址只能是 `〇〇.ts.net`；訪客不用裝 Tailscale；你的電腦要開機連網且 Tailscale 在跑。
- 【查到】穩定性風險：2026-08～09 Tailscale 1.102.1 之後有人回報 Funnel 顯示 on 但外面連不進（TLS 失敗），降版回 1.98.x 才好；原因是控制連線中斷時 Funnel 會把節點移除。
  來源：https://github.com/tailscale/tailscale/issues/20739
- 【查到】WebRTC TURN：Chrome 的 P2P 通話約 17.7% 最後走 TURN 中繼（12.1% UDP、5% TCP）。來源：https://medium.com/@fippo/what-kind-of-turn-server-is-being-used-d67dbfc2ff5d 。PeerJS 官方 FAQ：兩端都在對稱 NAT 時必須有 TURN；公用 PeerServer 只做訊號（免費、443 埠），不含 TURN。來源：https://peerjs.com/client/faq
  → 跨國＋學校／飯店／行動網路 NAT 常見，【推測】展演必須準備 TURN 備案。Cloudflare 提供免費無限 STUN（stun.cloudflare.com），TURN 每月前 1000 GB 免費（超過 $0.05/GB）。來源：https://developers.cloudflare.com/realtime/turn/faq/ （需 Cloudflare 帳號；骨架資料量極小，遠低於上限）
- 【查到】台北—阿姆斯特丹骨幹網路 RTT 平均約 169.5 ms（範圍 165–185 ms，0% 掉包）；加上雙方家用／手機網路，【推測】單向約 100–150 ms、整體 RTT 200–300 ms。骨架關鍵點是小資料，這種延遲只影響「即時感」，不影響可用性。若玩法是「錄 5 秒再送」，延遲幾乎無感。來源：https://hatsnet.io/docs/network/latency/pairs/tpe-ams-rtt
- 【查不到】台荷間 WebRTC DataChannel 的公開成功率統計。

## 3. 需要買網域或上架嗎？
結論：**不一定。** 只要要「讓別人的手機打開」，就需要一個公開的 https 網址；這個網址不一定要自己買網域。

| 方案 | 要準備什麼 | 費用 | 能做雙向即時？ | 主要風險 | 備案 |
|---|---|---|---|---|---|
| A. GitHub Pages（靜態）＋預錄對手 | GitHub 公開 repo；網址 `帳號.github.io/…` 自動 https | 免費（站台 ≤1GB、流量軟上限 100GB/月；私人 repo 需付費方案）https://docs.github.com/pages/getting-started-with-github-pages/github-pages-limits | 否（預錄或假互動） | 內容全公開；無即時 | 最穩，本身就是備案 |
| B. GitHub Pages＋PeerJS 免費訊號＋STUN/TURN | 同 A＋PeerJS 雲端（免費，不需帳號）＋ TURN（Cloudflare 帳號） | 免費～近零 | 是（P2P） | 約 17.7% 連線需要 TURN；公用 PeerServer 無 SLA | 連不上就自動切預錄 |
| C. Tailscale Funnel（你的電腦當伺服器） | 電腦開機、裝 Tailscale、管理後台開 Funnel、跑 WebSocket 服務 | 免費 | 是 | beta；上限不公開；電腦睡眠或版本 bug 即斷（issue #20739）；網址是 ts.net | 同時準備 A |
| D. Cloudflare Quick Tunnel（trycloudflare） | 電腦跑 cloudflared，不需帳號、網域 | 免費 | 通常可（Tunnel FAQ 寫完整支援 WebSocket，但 Quick Tunnel 頁未提；SSE 不支援） | 官方說只供測試、無保證；網址每次隨機；電腦關了就沒 | 同 A |
| E. 正式 Cloudflare Tunnel ＋自己的網域 | Cloudflare 帳號、買網域 | 網域約每年美金 10 元上下（Cloudflare 按批發價、無加價，確切價格要在其網站查，我沒讀到數字） | 是 | 設定較多 | 同 A |

我的建議（待你與組員決定）：
1. **主體用 A**：示意網站＋預錄，確保匯報一定有東西；不用買網域。
2. **即時連線用 B**，並加「連不上自動切預錄」；不需要伺服器，也不用你的電腦一直開著。
3. C、D 只當開發測試或第二備案；展演當天不要把單點故障押在自己的筆電。
4. 只有需要「固定好記的網址」或私人存取控制時才買網域。
5. 展演前一週：用 iPhone 真機＋阿姆斯特丹組員的真網路，各測一次 B。

## 4. API 是什麼？（白話）
API ＝ 一個程式留給另一個程式的「點菜窗口」。你不用知道廚房怎麼做，只要照菜單（格式）送出需求，就會拿到結果。
- 付費 API 的意思是「每點一次菜就收錢」，例如叫 AI 模型生成圖或文字。
- 「呼叫 API」不等於「買網址」；兩者是不同的事。
這個專案：
- 用得到但免費、在使用者手機上跑：瀏覽器的鏡頭 API（getUserMedia）、MediaPipe 的 JS 函式庫（程式庫，不是付費線上服務）、WebRTC／WebSocket（傳資料的通道）。
- 可能用到的外部服務：PeerJS 訊號伺服器（免費）、STUN/TURN（免費額度）。
- 不需要：任何付費 AI API（現行玩法為預先寫好的題庫＋骨架傳輸，符合你們「不每次遊玩呼叫付費 API」的決定）。

## 還沒查證／要實測
1. iPhone Safari 上 MediaPipe Pose 的真實 FPS 與發熱。
2. Funnel 上 WebSocket 實測（含連續 30 分鐘不斷線）。
3. 台灣↔阿姆斯特丹用 PeerJS 實際是否走 TURN。
4. 展演場地網路是否擋 WebRTC／非 443 埠。
