# Metered：取得 TURN 憑證並只放進瀏覽器（手機逐步）
> 12/20，使用者已註冊並建立 App，方案頁顯示「Free Trial · Global 500 MB／Free」（其餘 Growth $99/月起）。
> **憑證等於密碼：不貼聊天、不進 repo、不進討論串、不截圖外傳。**
> 圖：![步驟](images/5_Metered取得憑證.png)

## 一、額度已確認：每月 500 MB，這個週期 12/20–1/20，中間不會重置
使用者 12/20 的 TURN Server Dashboard 截圖：Plan「TURN TRIAL · 500 MB」、0 MB／500 MB used、**RENEWS Jan 20, 2027（31 天後）**、PRICE $0/mo、Overage rate $0.00/GB、Auto-reload Off、Top-up balance $30.00。Attention 寫：Free plan 超過每月額度，服務**停到下個週期**（不收費）。方案頁另寫「No uptime SLA」。
- **關鍵：1/6、1/12、1/13、1/14 全在同一個週期（到 1/20 才重置）**，12 月到現在的所有測試也算進去，共用這 500 MB。
- Overview 另顯示的「QUOTA REMAINING 50 GB」**不採信**（與 Dashboard 的 500 MB 不符）；預算一律用 500 MB。
- Top-up balance $30 與 Add funds：**不要按**，Auto-reload 保持 Off。Overage rate $0.00/GB 表示超量不會被收費，但我不確定 $30 餘額什麼情況會動用；保險起見不要綁卡、不要加值。
- 驗證：建好憑證、勾「強制只走中繼」跑約 1 分鐘後，Dashboard 的「0 MB／500 MB used」應該跳到約 1 MB。沒動就回報。

## 二、額度預算（同一週期 12/20–1/20，共 500 MB）
| 時間 | 估計上限 | 說明 |
|---|---|---|
| 現在到 1/5：驗證、組員自測、preflight | ≤ 20 MB | 平常走直連；強制中繼只開約 1 分鐘 |
| 1/6 第一次跨國實測 | ≤ 40 MB | 先直連，只用 1–2 分鐘強制中繼 |
| 1/12 彩排 | ≤ 60 MB | 約 4–5 局 |
| 1/13 壓力測試 | ≤ 200 MB | 最壞：全行動網路全中繼 |
| 1/14 展演日（含 30 分鐘前自測） | ≤ 60 MB | |
| **合計** | **≤ 約 380 MB（76%）** | 只剩約 120 MB 緩衝；估計多為假設，中繼商計費常是資料量 2–4 倍 |
結論：**只有一個帳號時偏緊，最壞情境（壓測全走中繼）可能吃光。** 所以：
1. **備援帳號要提早，且最好在 1/10 前後註冊**（它的週期從註冊日起算，這樣 1/13–1/14 會是它全新的 500 MB，不受前面測試影響）。誰註冊：另一位組員用自己的信箱。
2. 每台走中繼的裝置在 `nettest.html` 把「額度」改成較小數字（例如 4 台中繼 → 各 100 MB），頁頂橘／紅警示才會在合計逼近 500 MB 前出現。
3. 平常測試不勾「強制只走中繼」；每次測試前後看 Dashboard 的 used。
4. 用到 **350 MB（70%）**：立刻改靠備援帳號與備援通道，通知使用者；到 450 MB（90%）停止所有非必要測試。
5. 到上限只是「中繼停用」不是收費；之後自動走第 3 道門（備援通道），再不行才預錄。

### 備援帳號的時程
| 日期 | 做什麼 |
|---|---|
| 現在 | 主帳號建憑證、貼進 nettest、驗證用量會跳 |
| 1/6 前 | 跨國實測；回報 Dashboard 用量 |
| **1/10 前後** | **備援帳號註冊並建憑證**，用「再加一組」放進大螢幕電腦與阿姆斯特丹手機 |
| 1/12 | 彩排前記下主帳號 used |
| 1/13、1/14 | 壓測與展演前後各記一次主、備用量 |

## 三、取得憑證（只放進瀏覽器）
1. **選方案**（已完成）：方案頁第一列「Free Trial · Global 500 MB」按 Select。若要求輸入信用卡就停手回報。
1b. **出現「What are you building?」問卷頁（Realtime Messaging · Get started）**：這是即時訊息功能的開通頁，我們用不到（連線資料走 PeerJS，不走它）。**不要按「Enable Realtime Messaging」，直接離開這頁**回後台首頁；若一定要選才能離開，選「Multiplayer game」。不需信用卡。免費方案本來就含少量 Realtime Messaging 額度，不開不影響。
2. **到 TURN Server 卡片建立憑證**（使用者 12/20 截圖確認位置）：離開問卷回後台 Overview，往下找「TURN Server」卡片（狀態 READY），按橘色 **Create your first credential**，或進 TURN Server Dashboard 按右上 **＋ New credential**。建立後頁面會顯示 `const iceServers = [ … ]` 一類的程式碼片段，**整段就是要複製的東西**；建立畫面的欄位我沒看過，卡住請截圖（遮住 Key）給我。
3. **取得憑證**：官方文件記載憑證端點為 `https://App名稱.metered.live/api/v1/turn/credentials?apiKey=你的Key`，回傳 `iceServers` 陣列（來源：Metered Open Relay 頁，12/20 查）。在手機瀏覽器開這個網址，畫面會是一長串 `[{...}]`，全選拷貝。**不要截圖、不要貼聊天。** 若後台直接顯示「新增憑證（username／password）」也可使用，格式見下。
4. **貼進測試頁**：開 `nettest.html`（同一支裝置）→ 貼進「TURN 設定」大框 → 「儲存 TURN 設定並重新載入」。`nettest.html` 能吃整段陣列、`{iceServers:[…]}`、單一物件，**也能直接吃 Metered 給的 `const iceServers = [ … ];` 或 `var myPeerConnection = new RTCPeerConnection({ iceServers: [ … ], });` 整段（含沒加引號的欄位名、註解）**，整段貼進去就可以，stun 那組會自動略過。若是 username／password：`[{"urls":["turn:主機:80","turn:主機:443?transport=tcp","turns:主機:443?transport=tcp"],"username":"…","credential":"…"}]`（主機名稱以後台為準）。
5. **驗證**：TURN 清單該組要顯示「可用」。每個要走中繼的裝置（大螢幕電腦、阿姆斯特丹手機）都要各做一次。
6. 給組員：不要把憑證貼聊天。若要讓對方手機免貼，用 `nettest.html` 的「產生含 TURN 設定的連結」，**只用你與該組員的私訊單獨傳，用完請對方刪除訊息**；懷疑外洩就到 Metered 後台重設憑證，再更新所有裝置。

## 四、沒測的
我沒有登入你的 Metered，所以後台按鈕實際名稱、憑證端點在你的帳號上能否直接使用、`turns:443` 是否可用、用量重置日，都**未驗證**，要你操作時回報。

## 五、貼了還是「格式不對」怎麼辦
- 網站有快取（約 10 分鐘），手機可能還在用舊版頁面。**判斷方法**：新版的錯誤訊息開頭是「格式不對（解析器 v3）」。看到沒有「解析器 v3」就是舊頁面。
- **強制換新**：網址最後加 `?v=3` 再開一次（例如 `…/nettest.html?v=3`）；iPhone Safari 也可長按重新整理鈕選「重新載入但不使用內容阻擋器／重新載入」，或關掉分頁重開。
- 新版已處理手機貼上常見的怪字元：智慧引號（“ ”）、不換行空白、`&quot;` 這類 HTML 實體、零寬字元，以及 Metered 兩種範例（`const iceServers = [...]`、`new RTCPeerConnection({ iceServers: [...] })`）。
