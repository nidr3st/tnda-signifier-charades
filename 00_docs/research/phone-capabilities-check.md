# 手機功能查證報告：震動、傾斜、拖曳同步、音訊
日期：2026-12-20。標記：【已查證】＝讀到文件／資料；【已實測】＝我實際跑過；【推測】＝合理判斷但沒資料；【待實機】＝要你用手機測。
本次**沒有實機**，所以沒有任何「已實測」的手機結論，只有測試頁等你測。

## 1 震動 Vibration API
- iOS Safari：**不支援**。caniuse 列 Safari iOS 3.2 到 27.3 全部不支援【已查證，caniuse，2026-12-20】。
- Android Chrome：支援（caniuse 列 Chrome Android 159 支援）【已查證】。Firefox Android 列為不支援（162）；Samsung Internet 支援。
- 條件：MDN 寫要「使用者已互動過頁面」才會震；裝置在靜音或勿擾模式可能不震；沒有震動硬體時呼叫無效但不報錯，回傳 true/false 不代表真的有震【已查證，MDN】。
- 結論：iPhone 一定沒有震動，震動只能當 Android 加分，不能當提示的唯一手段（approach.md 已這樣寫，查證後維持）。MDN 的相容表在我這邊讀不到，Chrome Android 實際版本與靜音行為【待實機】。

## 2 傾斜 DeviceOrientation / DeviceMotion
- `DeviceOrientationEvent.requestPermission()` 要求 **HTTPS**，且必須由**點擊等使用者動作**直接呼叫；沒有動作會 NotAllowedError，回傳 granted 或 denied【已查證，MDN】。
- 這個函式只有 iOS（Safari 13 起）有；沒有這個函式的瀏覽器（Android Chrome）直接監聽事件就好，不用授權，但仍需 HTTPS【MDN 範例用 `typeof ...requestPermission !== "function"` 判斷；「iOS 13 起、Android 不需授權」是我的既有知識，MDN 頁沒寫，歸【推測】，【待實機】確認】。
- 授權是否會記住、被拒後怎麼再要一次：MDN 沒寫。我記得 iOS 被拒後要關掉分頁／清網站資料才能再問，**這是推測**【待實機】。
- 做法：進入走路畫面前放一顆「開啟傾斜」按鈕；失敗或 3 秒沒事件就自動改手指拖曳（approach.md 本來就是這樣設計）。傾斜取 gamma（左右），數值範圍與機型差異【待實機】。
- 風險：玩的人要看螢幕又要傾斜；網站在 LINE／IG 內建瀏覽器開時，權限常失效【推測】。

## 3 兩支手機拖曳座標經 PeerJS／WebRTC 同步
- 官方說明的 DataChannel 有三種模式：可靠有序（預設，掉包會擋住後面的包，重傳回來時資料已過期）、不可靠不排序（`ordered:false, maxRetransmits:0`，像 UDP）、部分可靠【已查證，web.dev，但文章 2014 年舊】。
- 現在 v10 的 net.js 用 `reliable:true`、JSON，座標也走可靠通道。網路好時沒差，跨國有掉包時，座標可能卡一下再一次湧入【推測，此為通則】。
- 延遲預期：我**沒有量過跨國數字**。台北—阿姆斯特丹光纖物理往返約 250 ms 級是常識估計，直連單程約 100–150 ms，走 TURN 中繼更高【推測】。容器內本機測過 1 ms，沒參考價值【已實測，v10 紀錄】。
- 平滑做法（業界通則【推測】，測試頁已做成開關讓你比較）：
  1. 送：每 50 ms（20 Hz）一次就夠，只送座標與序號，序號用來丟掉舊包。
  2. 收：不直接跳到新座標，畫面每幀往目標位置靠近一部分（指數平滑，測試頁用 0.25）。
  3. 更順：刻意延遲 100–150 ms 顯示，在兩個最新點之間插值；或用速度外推，掉包時不會停。
  4. 重要動作（遞、接、打結）用可靠通道，位置用不可靠通道。
- 要的實測資料：測試頁會回報 RTT、收到間隔的 p50／p95／最大值、缺包數、走直連或中繼。

## 4 iOS 網頁音訊
- 一定要使用者互動後才能出聲：MDN 建議在手勢裡建立或 `resume()` AudioContext，沒互動前狀態是 suspended【已查證，MDN】。做法：開場放一顆「進入」按鈕，在它的 click 裡 resume。
- 靜音鍵：iOS 的 Web Audio 在靜音撥片開啟時會被消音，`<audio>`／`<video>` 則不會【已查證，WebKit Bug 237322 與 unmute-ios-audio 說明】。該 bug 被標為 CONFIGURATION CHANGED（沒改程式）；2024-09 的留言說 **iOS 17 起可設 `navigator.audioSession.type = "playback"`**，音訊就不受靜音鍵影響【已查證，WebKit bugzilla】。舊系統可用 unmute-ios-audio 的做法（在互動時播一段無聲 `<audio>`）。**實際效果【待實機】**。
- 設計建議：聲音是氛圍，不要承載必要資訊；靜音時畫面仍要看得懂。
- Web Audio 延遲：MDN 該頁沒寫數字。`baseLatency`／`outputLatency` 可讀出系統估計值，iOS 的 outputLatency 常常讀不到（0 或 undefined）【推測】。真實點擊到出聲的時間必須用錄音量測【待實機】。藍牙耳機延遲通常明顯更高【推測】。
- 想要低延遲的短音效：載入後解碼成 AudioBuffer，用 `AudioBufferSourceNode` 播放，不要每次建 `<audio>` 元素【通則，推測】。

## 實機回報 1：iPhone（iOS 18.7，Safari 27.2），2026-12-20 19:49 UTC
| 項目 | 結果 | 標記 |
|---|---|---|
| 震動 | `navigator.vibrate` 不存在，沒感覺 | 已實測，與 caniuse 一致 |
| 傾斜 | 需授權函式存在，按允許後 granted；約 40 Hz；gamma 範圍 -32 到 42 | 已實測 |
| 聲音 | AudioContext 點擊後直接 running；`navigator.audioSession` 存在，設 playback 成功；回報說靜音鍵開時有聽到聲音 | 已實測（但見下方疑點） |
| Web Audio 延遲 | baseLatency 約 3 ms、outputLatency 約 15 ms（系統回報值，非實際錄音量測；內建喇叭，沒測藍牙） | 已實測（估計值） |
| 網路 | 直連（host/srflx），RTT p50 61 ms、p95 74 ms、最大 85 ms，缺包 0 | 已實測 |
| 收包間隔 | p50 59 ms，但有一次 3541 ms | 見下方判讀 |

判讀：
- 3.5 秒間隔**不是卡頓**。測試頁只在手指移動時才送座標，只收到 15 筆，這段應是手指停住或離開螢幕。證據：RTT 穩定（最大 85 ms）、缺包 0、其他間隔中位數 59 ms，與設定的 20 Hz（50 ms）相符。這是我的推論，不是直接證據；要確認要在持續拖曳 30 秒以上再測。
- **同地測試，不能代表台灣到阿姆斯特丹。** 使用者說兩支手機放得很近（同房間，可能同一個網路）。這次 RTT 61 ms 與直連成功，只證明「手機同地、網路狀況好時」可行；連 NAT 穿透、中繼、掉包都沒被考驗。跨國數字仍沒有。
- 聲音疑點：回報「靜音鍵開時都有聽到，測試也有」。我無法確定「沒設播放模式的第一顆按鈕」靜音時是否沒聲。若沒設時也有聲，代表 iOS 27 已不消音；若沒設時沒聲、設了才有聲，才證明 audioSession 有用。需要再測順序：重新整理頁面 → 靜音鍵開 → 先按「按我出聲」（記有沒有聲）→ 再按「播放模式」那顆。
- 這支 iOS 版本是 iOS 18.7 搭 Safari 27.2，版本組合不尋常，結論只適用這一支。

## 真正的跨國壓力測試需要的條件
1. 兩人真的在不同地點、**不同網路**：一人高雄、一人阿姆斯特丹（或至少兩支手機分處不同網路，例如一支 Wi-Fi、一支行動網路）。
2. 分別試：雙方 Wi-Fi、雙方行動網路（5G）、一 Wi-Fi 一行動，以及學校或公司網路（常擋直連）。行動網路與校園網最容易用到 NAT 而不能直連。
3. 要測到中繼：需先設好 TURN（見 NETWORK.md），再用 nettest.html 勾「強制只走中繼」，看延遲與穩定度；測試頁 phone-check 目前沒有 TURN 設定，不會走中繼。
4. 持續拖曳至少 60 秒，兩邊各記 RTT p50／p95／最大、收包間隔 p95、缺包數、路徑（直連或中繼）。
5. 建議再各測一次不可靠通道與 20／60 Hz，比較有無卡頓與補包。
6. 時間點：展演當天附近的時段（兩地的網路忙碌程度不同）。

## 要你用實機測的步驟
測試頁：`01_proto-web/phone-check.html`；網址 https://nidr3st.github.io/tnda-signifier-charades/01_proto-web/phone-check.html
1. iPhone 與 Android 各一支，各自開頁：
   - 震動：按「震 300ms」，回答有沒有感覺。
   - 傾斜：按「開啟傾斜感測」，iPhone 會跳授權；左右傾，看 gamma 範圍與 Hz。再試按「不允許」後能否重來。
   - 聲音：按「按我出聲」；iPhone 把側邊撥片打開（靜音）再按一次；再按「播放模式」那顆，看靜音下有沒有聲。藍牙耳機也試一次。
2. 同步：A 手機「開房」，B 手機輸入房號「加入」。分別試 Wi-Fi／行動網路、20 與 60 Hz、可靠與不可靠、平滑開關，兩人一起拖。看「直連或中繼」「RTT」「間隔 p95」。最好高雄與阿姆斯特丹各一人真的跨國測。
3. 每支手機按「複製回報」貼回討論串。

## 來源（讀取日期 2026-12-20）
- caniuse Vibration API：https://caniuse.com/vibration
- MDN Navigator.vibrate：https://developer.mozilla.org/en-US/docs/Web/API/Navigator/vibrate
- MDN DeviceOrientationEvent.requestPermission：https://developer.mozilla.org/en-US/docs/Web/API/DeviceOrientationEvent/requestPermission_static
- MDN Web Audio best practices：https://developer.mozilla.org/en-US/docs/Web/API/Web_Audio_API/Best_practices
- WebKit Bug 237322：https://bugs.webkit.org/show_bug.cgi?id=237322
- unmute-ios-audio：https://github.com/feross/unmute-ios-audio
- web.dev WebRTC data channels：https://web.dev/articles/webrtc-datachannels
- 網頁抓取工具回傳的是快取版本，與官方現況可能有落差。
