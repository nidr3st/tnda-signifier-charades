# Metered：取得 TURN 憑證並只放進瀏覽器（手機逐步）
> 12/20，使用者已註冊並建立 App，方案頁顯示「Free Trial · Global 500 MB／Free」（其餘 Growth $99/月起）。
> **憑證等於密碼：不貼聊天、不進 repo、不進討論串、不截圖外傳。**
> 圖：![步驟](images/5_Metered取得憑證.png)

## 一、500 MB 是每月還是一次性？（已確認：每月）
使用者 12/20 的 Metered 方案頁（截圖）寫明：Free Trial · Global「limited to 500 MB a month」、「Stops at the monthly limit, never charged」、「No uptime SLA」。所以：**每月 500 MB、到上限就停、不會扣款、沒有可用性保證**。（先前官方定價頁文字與「trial」名稱的矛盾，以這張實際方案頁為準。）
- 到上限會「停」＝中繼不能用，不是收費；此時自動走第 3 道門（備援通道），再不行才預錄。
- 無 SLA＝偶爾不穩不賠償，所以仍要保留備援與 `preflight.html`。
- 每月重置的具體日期後台應有顯示，沒看過，請順手記下。

### 後台顯示與方案頁不一致（12/20 發現，**未驗證**）
使用者後台 Overview 的 TURN Server 卡片顯示「QUOTA REMAINING 50 GB，0% of 50 GB used」，頂端另有「Top-up balance $30.00 · awaiting first usage · Auto-reload disabled」與「Add funds」按鈕。方案頁卻寫 Free 每月 500 MB。**兩者哪個才是實際上限，我無法由畫面判定**（可能是後台預設／促銷額度、預付餘額換算，或方案頁文案未更新；都只是猜測）。
- **預算一律用 500 MB 保守計**，50 GB 當「顯示、未驗證」。
- **不要按 Add funds，Auto-reload 保持 disabled**，避免誤花錢；也不要在這個帳號綁信用卡。
- **驗證辦法（花不到 2 MB）**：① 建好憑證、貼進 `nettest.html` 後，勾「強制只走中繼」跑一次約 1 分鐘（約 0.5–1 MB）；② 回後台 Overview 按 Refresh，記下 QUOTA REMAINING 與「used」百分比（用量條）；③ 看用掉的 MB 對應的百分比：用掉約 1 MB 後，若顯示 0.002% of 50 GB 就是 50 GB 上限，若顯示約 0.2% of 500 MB 就是 500 MB；④ 把這張截圖（遮住 Key）給我；⑤ 同時打開 Read TURN docs 與方案頁的 FAQ／Billing 文字，找「free」「top-up」「credit」說明。若上限仍不明，**就當 500 MB**，並在 1/6 前請 Metered 客服（後台右下角聊天）詢問：「免費方案實際月上限是 500 MB 還是 50 GB？Top-up balance $30 是什麼？會自動扣款嗎？」

## 二、額度預算（每月 500 MB）
| 項目 | 估計 | 說明 |
|---|---|---|
| 一局全中繼 | 約 12 MB | 假設；本機直連實測約 0.09 MB/分鐘，中繼商計費常為 2–4 倍 |
| 每次自測（nettest／preflight，約 1 分鐘） | 約 1 MB 以內 | 強制中繼只在證明 TURN 通時才開 |
| 1/6 第一次跨國實測 | ≤ 50 MB | 先走直連，只用 1–2 分鐘強制中繼 |
| 1/12 彩排 | ≤ 60 MB | 約 4–5 局 |
| 1/13 壓力測試 | ≤ 200 MB | 最壞：全行動網路全中繼 |
| 1/14 展演日 | ≤ 60 MB | 含 30 分鐘前自測 |
因為是**每月**額度，1 月內的用量合計：1/13＋1/14 都在同一個月，約 260 MB／500 MB，餘量充足；1/6 與 1/12 若也在 1 月，合計約 370 MB，仍保留約 130 MB。**若日期跨到不同月份，每月都各有 500 MB**（但是否按日曆月重置要看後台）。
規則：(1) 平常測試不勾「強制只走中繼」；(2) 測試前看控台「中繼額度」；(3) 用到 70%（350 MB）改靠備援通道並通知使用者；(4) 仍建議 1/12 前再請另一位組員用自己的信箱註冊一個備援（額度與帳號各自獨立）。

## 三、取得憑證（只放進瀏覽器）
1. **選方案**：方案頁第一列「Free Trial · Global 500 MB」按 Select。若要求輸入信用卡就停手回報。
1b. **出現「What are you building?」問卷頁（Realtime Messaging · Get started）**：這是即時訊息功能的開通頁，我們用不到（連線資料走 PeerJS，不走它）。**不要按「Enable Realtime Messaging」，直接離開這頁**回後台首頁；若一定要選才能離開，選「Multiplayer game」。不需信用卡。免費方案本來就含少量 Realtime Messaging 額度，不開不影響。
2. **到 TURN Server 卡片建立憑證**（使用者 12/20 截圖確認位置）：離開問卷回後台 Overview，往下找「TURN Server」卡片（狀態 READY），按橘色 **Create your first credential**。建立後頁面會顯示憑證／API Key，**建立畫面的實際欄位我沒看過**，卡住請截圖（遮住 Key）給我。
3. **取得憑證**：官方文件記載憑證端點為 `https://App名稱.metered.live/api/v1/turn/credentials?apiKey=你的Key`，回傳 `iceServers` 陣列（來源：Metered Open Relay 頁，12/20 查）。在手機瀏覽器開這個網址，畫面會是一長串 `[{...}]`，全選拷貝。**不要截圖、不要貼聊天。** 若後台直接顯示「新增憑證（username／password）」也可使用，格式見下。
4. **貼進測試頁**：開 `nettest.html`（同一支裝置）→ 貼進「TURN 設定」大框 → 「儲存 TURN 設定並重新載入」。`nettest.html` 能吃整段陣列、`{iceServers:[…]}`、單一物件，**也能直接吃 Metered 給的 `const iceServers = [ … ];` 或 `var myPeerConnection = new RTCPeerConnection({ iceServers: [ … ], });` 整段（含沒加引號的欄位名、註解）**，整段貼進去就可以，stun 那組會自動略過。若是 username／password：`[{"urls":["turn:主機:80","turn:主機:443?transport=tcp","turns:主機:443?transport=tcp"],"username":"…","credential":"…"}]`（主機名稱以後台為準）。
5. **驗證**：TURN 清單該組要顯示「可用」。每個要走中繼的裝置（大螢幕電腦、阿姆斯特丹手機）都要各做一次。
6. 給組員：不要把憑證貼聊天。若要讓對方手機免貼，用 `nettest.html` 的「產生含 TURN 設定的連結」，**只用你與該組員的私訊單獨傳，用完請對方刪除訊息**；懷疑外洩就到 Metered 後台重設憑證，再更新所有裝置。

## 四、沒測的
我沒有登入你的 Metered，所以後台按鈕實際名稱、憑證端點在你的帳號上能否直接使用、`turns:443` 是否可用、用量重置日，都**未驗證**，要你操作時回報。
