# 手機功能查證報告：震動、傾斜、拖曳同步、音訊
日期：2026-12-20。標記：【已查證】＝讀到文件／資料；【已實測】＝我實際跑過；【推測】＝合理判斷但沒資料；【待實機】＝要你用手機測。
本次**沒有實機**，所以沒有任何「已實測」的手機結論，只有測試頁等你測。

## 1 震動／觸覺
- **Vibration API**：iOS Safari 不支援（caniuse 列到 iOS 27.3 都沒有）【已查證，2026-12-20】；已用 iPhone 實測 `navigator.vibrate` 不存在【已實測】。Android Chrome 支援，Firefox Android 不支援，Samsung Internet 支援【已查證】。需使用者已互動過頁面；靜音／勿擾下可能不震；pattern 是「震、停、震、停…」的毫秒陣列，傳新的會中斷舊的，傳 0 或空陣列取消，過長會被截斷【已查證，MDN】。Chrome 單段與總長的上限數字沒查到【待實機】。
- **iPhone 觸覺的網頁做法（非標準，利用漏洞性質的副作用）**：Safari 17.4 新增 `<input type="checkbox" switch>`，使用者切換時會有觸覺【已查證：WebKit 部落格說明 switch 於 17.4 出現；觸覺行為見開源專案 ios-haptics 與 web-haptics 的說明】。社群做法是在畫面上放一個看不見的 switch，用 `label.click()` 讓它切換【已查證，同上】。
- **限制**：①WebKit Bug 285120：原本可由 JS 直接觸發、不需使用者操作，2025-01 已修，改成需要使用者啟動（user activation）才會有觸覺【已查證，WebKit Bugzilla】。所以只能在使用者手指點下的當下附近觸發；「延遲後」「拖曳中」「收到對方訊息時」能否觸發，沒有資料，**歸【待實機】**（測試頁 B 延遲、C 拖曳兩項就是測這個）。②ios-haptics 的說明寫「iOS 26.5 已被 Apple 修補」（網頁快取版，2026-12-20 讀取，**未獨立驗證**），若屬實則更新後的 iPhone 會失效。③這不是正式 API，Apple 隨時可能改。④強度與長短不能控制，只有「一下喀」；多下用連續點擊拼，間隔過短可能糊在一起【推測】。
- **非 Web 的路徑**：
  - 加到主畫面的 PWA：仍是 WebKit，沒有 `navigator.vibrate`；switch 做法應同樣可用也同樣受限【推測，待實機】。
  - Capacitor 包殼 + `@capacitor/haptics`（`impact`、`notification`、`vibrate`）：真的呼叫原生 Taptic Engine，可在沒有手勢時觸發【已查證，Capacitor 官方文件；其授權頁面沒寫，我印象是 MIT，未查證】。成本：需要 Mac 與 Xcode 才能打包 iPhone 版；裝到自己的 iPhone 用免費 Apple ID 簽署可行但憑證約 7 天到期；上架 App Store 或 TestFlight 要 Apple 開發者帳號（付費，這是我的既有知識，未再查證）。與「只開網址就能玩」的方向衝突，**只建議當展演當天備案，不當主線**。
- **實機結果（iPhone，iOS 18.7，Safari 27.2，2026-12-20 21:05 UTC）【已實測】**：A 直接點原生開關「有感」；B 按鈕觸發（一下、兩下、五下、延遲 3 秒）「沒感覺」；C 拖曳中觸發「沒感覺」。結論：**這支 iPhone 只有「手指直接點在真開關上」才有觸覺**，用程式替使用者點隱藏開關（即使在按鈕點擊當下）無效。這與 WebKit Bug 285120 的修正方向一致，但我沒有查到「必須是手指直接點在該控制項上」的明文，是從實測推出來的。
- **能做與不能做（根據上面的實測，其餘為推測）**：
  - 能做：使用者手指**直接點或滑**在真開關（`<input type=checkbox switch>`）上的互動。做法一：把「放牌」「確認」按鈕蓋一層透明真開關（測試頁 D），外觀仍是原本按鈕，手指點到的是真開關；做法二：直接把原生開關當介面，例如「滑動放牌」（測試頁 E，開關大小用字級放大）。每次切換一下「喀」。
  - 不能做：拖曳搖桿過程中的連續觸覺（測試頁 C 已證實沒有）；系統主動觸發，例如對方放牌、紙線打結、倒數結束；延遲後觸發；自訂強度或長短。這些只能靠畫面與聲音。
  - 未知（待測 D、E）：透明真開關蓋在按鈕上是否有觸覺、是在按下或放開時；放大後的開關是否仍有。
  - 風險：非正式 API，Apple 隨時可能改（ios-haptics 說明寫 iOS 26.5 已修補，未驗證）；透明開關需在每次切換後重設為未勾選；會影響無障礙（讀屏會唸成開關）；Android 沒有這個問題，直接用 `navigator.vibrate`；桌機沒有觸覺，介面不能依賴。
- 建議：震動只當加分。Android 用 `navigator.vibrate`，iPhone 用 switch 做法並在使用者點擊／按住時才觸發；兩者都失敗時畫面（紙線打結、光）仍要完整表達。不要把必要資訊放在震動。
- 測試頁 `01_proto-web/tech/phone-check/index.html` 的「1 震動／觸覺」有 A 基準（直接點原生開關）、B 按鈕觸發（一下、兩下、五下、延遲 3 秒）、C 拖曳中觸發，每項都請回答有沒有感覺，結果會寫進「複製回報」。

## 1b 觸覺與聽覺回饋：再多查的結果與替代設計（2026-12-20 補查）
### 已有的開源做法（授權都先看過）
| 專案 | 做法 | 授權 | 備註 |
|---|---|---|---|
| ios-haptics（npm，tijnjh/ios-haptics） | 臨時建立隱藏 label＋switch，用程式點擊；技巧最早來自 cobalt.tools | MIT | 我們的 B 測試就是同類做法，在這支 iPhone 無效 |
| web-haptics-polyfill（doublej） | iOS 用隱藏 switch；Android 用 `navigator.vibrate` 的快慢脈衝模擬強弱；桌機用濾波雜訊代替 | MIT | 很新、1 顆星，品質未知 |
| lochie/web-haptics（原創者之一） | 同上，有預設效果 | 未確認 | 授權沒讀到，不使用 |
| haptics.kushagragolash.dev | **把隱藏 switch 放在要點的元素裡面，由真的手指點到；點擊再轉給元素**。宣稱度過了 iOS 26.5 的修補；iOS 26.5 以上多段圖樣只有第一下有感，單下完整 | MIT | 與我們實測一致：只有真手指點到才有 |
| Software Mansion Pulsar | 用 `vibrate` 的脈衝長短模擬強弱與頻率；沒有震動時播聲音模擬 | 未確認 | 設計思路可參考 |
| WICG Web Haptics 提案 | 未來的 `navigator.playHaptics()`、CSS 宣告式觸覺 | — | 提案階段，沒有瀏覽器實作，也沒有 Apple 立場【已查證，2026-11 版】 |
我只參考做法，沒有複製任何程式碼進 repo（測試頁是自己寫的），所以 `ASSETS.md` 不需登記。若之後要直接使用某個函式庫，要先登記並再確認授權。
**與我們實測的落差，已找到最可能的解釋：見 1c（測試用 iPhone 很可能是 iOS 27.2，不是 18.7）。**
### iPhone 能做與不能做（能做的標來源）
| 項目 | 結果 |
|---|---|
| 手指直接點真開關 | 能（已實測 A） |
| 手指點「蓋著透明真開關的按鈕」 | 多半能（開源庫都這樣做；測試 D 待實測） |
| 程式替使用者點、拖曳中連續、延遲後、對方動作觸發 | 不能（已實測 B、C） |
| 一排真開關橫滑 | 未知（測試 F 待測） |
| 系統選單滾輪、滑桿的內建觸覺 | 未知，是系統自己的，不是我們控制（測試 G 待測，推測部分有） |
| 強弱、長短、圖樣自訂 | 不能；iOS 26.5 以上多段圖樣只剩第一下 |
| 加主畫面 PWA／包殼 | PWA 同受限（推測）；Capacitor 原生觸覺可，但要 Mac、Xcode、付費帳號才好發佈 |
### Android 能做與不能做
`navigator.vibrate(圖樣)` 可用，要求使用者互動過、HTTPS，頁面在背景會停，單次約 10 秒上限【已查證，MDN 與 lochie 文件】。強弱只能用脈衝快慢模擬；馬達好壞差很多，高階是線性馬達、中低階反應慢，要實機測【已查證，lochie 文件】。圖樣庫見測試 H。
### 低頻聲音讓機身有體感？
我搜到的是專利與論文，沒有找到「iPhone 網頁播低頻聲讓手感到震」的可靠實測資料，**此項歸【推測】**：手機小喇叭很難播出 100 Hz 以下的聲音，低頻能量多半出不來；較高（約 100–200 Hz）、音量大、有衝擊起音的「咚」比較可能讓機身微震。測試 I 的「低頻咚」就是用 110→50 Hz 下滑加 165 Hz 倍頻，請你用手握著試，結果是第一手資料。
### 震動不可用時的聲音＋畫面替代（提案，未實測）
| 互動 | 觸覺（有就用） | 聲音 | 畫面 |
|---|---|---|---|
| 放牌、確認（手指點） | iPhone：透明真開關；Android：`vibrate([30])` | 短促「喀」＋紙放下的聲音 | 牌輕壓縮一下、紙邊陰影加深 |
| 兩張牌同時翻開 | Android 雙擊；iPhone 靠放牌那下 | 低頻「咚」 | 兩張牌同時翻面＋極短閃光 |
| 紙線打結、貼膠帶（會合） | Android 圖樣「棘輪」；iPhone 無（系統觸發） | 紙張摩擦漸強＋「啪」 | 線收緊、畫面輕微晃動 |
| 對方放牌（遠端事件） | **iPhone 完全不能震**；Android 輕點 | 對方放牌的紙聲（讓人知道對方動了） | 對方那側出現紙角、邊緣光 |
| 遞、接 | 接住時手指點確認＝可震 | 接住的「咚」 | 兩個化身手靠近、物件換邊 |
| 抵達的一刻 | Android 心跳；iPhone 無 | 環境聲淡入＋「咚咚」 | 紙撕開、鏡頭拼貼露出 |
原則：因為沒有視訊，對方的動作要靠聲音與畫面讓人感覺到；震動只放在「自己手指點下去」的確認上（iPhone 唯一可靠的位置），遠端事件不指望震動。這是設計建議，不是已驗證的結論。
### 測試頁新增（只加沒測過的）
F 一排開關橫滑、G 系統選單與滑桿、H Android 圖樣庫、I 聲音與畫面組合。D、E 在 PR #31 已加但尚未實測。

## 1c iPhone 為什麼不行？再深入查的結果（2026-12-20）
**1. Apple 為什麼不做 Vibration API【已查證】**：WebKit 在標準立場 issue #267 對 Vibration API 的立場是 **oppose（反對）**，理由：①太簡單，表達不了觸覺（Apple 的硬體能做的遠比「開／關」多）；②容易被濫用成通知機制、擾人；③沒定義「震」是什麼，各裝置感覺不同；④使用案例與使用者好處不明；另有人提到 Apple 原生平台上無法照該 API 支援。（GitHub issue 頁，讀取日期 2026-12-20，頁面沒顯示日期，也沒確認標籤是否已正式套用）Software Mansion 的文章另列指紋辨識、與感測器組合推測環境等隱私理由【已查證，但那是文章作者的歸納，不一定是 Apple 的官方說法】。所以「憑什麼 Android 可以」的答案是：Chrome 實作了這個簡單 API，Apple 認為它設計不好並刻意不做；**目前沒有看到 Apple 要做的任何計畫**。新提案 WICG Web Haptics（`navigator.playHaptics`，有 tick、success 等語意效果）已被 Microsoft 等人提出，仍在構想階段、沒有瀏覽器實作、Apple 立場未知【已查證】。
**2. 為什麼 ios-haptics 說 17.4–26.4 可用，而你的測試沒感覺**：多個開源庫的記錄一致：**iOS 26.5 起 Apple 修補（WebKit bug 309082）：只有手指真的落在真開關上，Taptic 才會響；程式點擊、計時器、await 之後都靜音**；舊版（17.4–26.4）程式點擊是可以的【已查證：flarum issue、tappt、tracknstick PR】。你的 UA 寫「iPhone OS 18_7」但 Safari 是 27.2，**最可能是 UA 把系統版本凍結在 18.x，實際是 iOS 27.2**（推測，待你在設定確認）。如果是，你的結果（A 有、B 沒有、C 沒有）與「26.5 以後的修補」完全吻合，不是我們做錯。另有回報說 iOS 27 開發者測試版 1 曾恢復，來源未驗證，且你的實測顯示現在沒有。
**3. 現在還有效的做法【已查證，待實測】**：tappt（MIT）在 26.5 以後的做法：在按鈕上蓋一張透明的 `<label for="共用開關">`，開關放在畫面外；手指點到 label 就等於點到真開關，**點擊當下的第一下有感**，之後 await、計時器、非蓋住的元素都沒有；多段圖樣縮成一下。強弱不能調（`impact` 輕重在 Safari 都一樣）。測試頁 D（開關本身透明蓋住）與新加的 D2（label 蓋住共用開關）就是這兩種。haptics.kushagragolash.dev 的做法類似（開關當子元素）。
**4. 其他路徑**
| 路徑 | 結果 |
|---|---|
| Telegram 小程式內的網頁 | tappt 文件說 iOS 的 Telegram Mini App 內觸覺有輕重之分（用 Telegram 提供的觸覺接口）【僅一份文件提到，未驗證】。代價：要大家用 Telegram、建 bot，與「開網址就玩」衝突 |
| 加到主畫面 PWA | 同 WebKit 引擎，沒有看到任何資料說會有差【推測：同樣受限】 |
| WKWebView／Capacitor 包殼 | 可用原生 Taptic（`@capacitor/haptics`：impact、notification、vibrate），從程式、計時器、對方事件都能觸發【已查證，Capacitor 文件】。**成本**【已查證，Expo 文章 2026-12-20】：要 Mac＋Xcode；免費帳號只能裝到自己的最多 3 支 iPhone、每個版本 7 天過期、不能給別人；TestFlight 要付費開發者計畫 US$99／年，可邀最多 10,000 位測試者；App Store 一樣要付費。 |
| 聲音低頻體感 | 沒查到可靠資料【推測】；小喇叭放不出很低的聲音；測試 I 讓你實際握著試 |
| 系統選單／滑桿／日期選擇器／長按預覽的內建觸覺 | 沒查到任何文件；那是系統控制項自己的行為，我們不能控制；測試 G 試選單與滑桿，其餘沒測 |
**5. 最終建議（根據目前資料，D／D2／F／G／I 實測後可能調整）**
- **純網頁最大化觸覺**：①只在「手指點下去」的確認上放觸覺（放牌、確認、遞、接），用蓋在按鈕上的真開關或 label，每次只期待一下；②Android 用 `vibrate` 做圖樣；③iPhone 上對方的動作、紙線打結、抵達，用聲音與畫面補（見 1b 對照表）；④偵測方式：`navigator.vibrate` 有就用 Android 路徑，否則用 iOS 路徑，兩者都沒有就只用聲音與畫面。
- **要不要走包殼 App**：目前**不建議當主線**。理由：展演要的是開網址就能玩、兩地兩個人；包殼需要 Mac、付費帳號才能發給阿姆斯特丹的組員，7 天過期的免費版不能給別人。若 D／D2 實測在你手機上有感，純網頁已經夠用；若團隊之後認為「對方放牌時要能震」是核心，才值得評估 Capacitor＋TestFlight（US$99／年），並列為備案而非預設。

## 1d 系統怎麼做觸覺、別人怎麼在網頁做（回答「你在 iOS 設定的滑桿有震，網頁為什麼不行」）
**系統機制【部分已查證】**
- **iOS 原生 App**：用 `UIFeedbackGenerator`（選擇、衝擊、通知三類）或 Core Haptics 呼叫 Taptic Engine，Apple 的 UIKit 元件（滑桿、選單、開關、長按預覽）自己在內部呼叫；原生 App 的程式可以在任何時間點觸發【已查證：Apple 文件頁面只讀到「所有回饋產生器的父類別」，三類細節是我的既有知識，歸推測】。
- **Android**：App 用 `Vibrator`／`VibrationEffect`（內建 CLICK、TICK、DOUBLE_CLICK，也可自訂波形、Android 11 起可組合）或 `View.performHapticFeedback`，需要 VIBRATE 權限；沒有振動馬達的裝置呼叫無效；振幅調整要硬體支援，不支援時只剩全開或全關【已查證：Android 開發者文件，2026-12-20】。Chrome 把 Web 的 `navigator.vibrate()` 接到這個系統接口，所以 Android 網頁能震。
- **網頁在 iPhone 上**：Safari 沒有把任何觸覺接口開給網頁（Apple 反對 Vibration API），只有「Safari 自己渲染的原生控制項被手指真的操作時，控制項內部會呼叫 Taptic」這一條路。**所以你在 iOS 設定裡拉滑桿有震，是因為那是原生 UI；網頁裡的滑桿與選單是 Safari 畫的，實測（G）沒有觸覺**；目前確定有觸覺的網頁控制項只有 `<input type=checkbox switch>`【已實測】。
- 在網頁裡「做出」觸覺的人，都是利用這顆開關。
**可參考的實作（只讀做法，沒有複製程式碼）**
| 來源 | 做法 | 授權 |
|---|---|---|
| cobalt.tools（imputnet/cobalt，這是技巧的最早來源）`web/src/lib/haptics.ts` | 臨時建立隱藏 label＋switch，加到 `document.head`，`click()` 後立刻移除；確認＝兩下相隔 120 ms，錯誤＝三下相隔 120 ms；先檢查裝置支援與使用者有沒有關閉動態效果 | 我印象是 AGPL-3.0，**未查證**，所以只參考做法，不貼程式碼 |
| ios-haptics（npm） | 同上 | MIT |
| tappt | 26.5 之後改成蓋 label（點擊當下第一下有感） | MIT |
| web-haptics-polyfill | iOS 隱藏開關、Android 脈衝模擬強弱、桌機聲音替代 | MIT |
| WICG Web Haptics 提案 | 未來 `navigator.playHaptics()`；尚無實作 | — |
cobalt 的做法就是我們測試的「程式觸發」，**在 iOS 26.5 以後已失效**（實測 B 與新頁第 5 項）。能用的是蓋真開關。
**回覆使用者的疑問**：①「按鍵會消失」那一欄我沒有辨認出是哪一項，新頁 `01_proto-web/tech/haptic-lab/index.html` 重做成每項一個按鈕、一句預期、有震／沒震要按，並顯示「已記錄」，且畫面元素不會消失，若再出現請截圖；②「介面設計不太可能做不到」：做得到，做法是把重要的點擊做成真開關外觀（第 2、3 項）；做不到的是系統主動觸發與拖曳中連續。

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
- **同地測試，不能代表台灣到阿姆斯特丹。** 測試時兩支手機放得很近（同房間，可能同一個網路）。這次 RTT 61 ms 與直連成功，只證明「手機同地、網路狀況好時」可行；連 NAT 穿透、中繼、掉包都沒被考驗。跨國數字仍沒有。
- 聲音疑點：回報「靜音鍵開時都有聽到，測試也有」。我無法確定「沒設播放模式的第一顆按鈕」靜音時是否沒聲。若沒設時也有聲，代表 iOS 27 已不消音；若沒設時沒聲、設了才有聲，才證明 audioSession 有用。需要再測順序：重新整理頁面 → 靜音鍵開 → 先按「按我出聲」（記有沒有聲）→ 再按「播放模式」那顆。
- 這支 iOS 版本是 iOS 18.7 搭 Safari 27.2，版本組合不尋常，結論只適用這一支。

## 實機回報 2：iPhone 第二次回報的網路異常（2026-12-20 21:05 UTC）【已實測，原因為推論】
數字：RTT p50 29 ms 但平均 1697 ms、p95 8610 ms、最大 8820 ms；收包間隔 p50 50 ms、p95 84 ms，但最大 20655 ms；缺包 0；路徑 srflx/prflx（直連，兩支手機仍在同地）。
判讀：
- 大多數時間正常（中位數 29 ms、50 ms），極端值只有少數幾筆，而且**沒有掉任何包**。可靠通道遇到卡頓會「延後再一起送達」而不是丟包，所以缺包 0 不能排除網路短暫停頓。
- 最可能的原因（推論，未證實）：**其中一支手機的頁面在背景或被系統暫停**。iOS Safari 切到別的 App、鎖螢幕、切分頁（例如去貼回報、看另一支手機）時會凍結計時器與網路回呼，回來才處理積壓的 ping/pong，造成 RTT 與收包間隔出現幾秒到幾十秒的「一格」。20 秒的收包間隔也可能只是對方手指沒動（測試頁只在移動時才送）。
- 次要可能：Wi-Fi 短暫卡住。兩者無法只從這份數字分開。
- 這也是展演要注意的：**手機頁面不能進背景**；正式頁面應偵測 `visibilitychange`，回前景時主動重新同步狀態，並顯示「對方暫離」而不是當成斷線。
重測方式（頁面已加記錄）：測試頁現在會在回報裡加 `vis`：`hiddenCount`（進背景次數）、`hiddenMsTotal`（背景總時間）、`maxTimerGapMs`（計時器最大卡頓）。請兩支手機都保持螢幕亮著、頁面在最前面，不切 App，連續拖曳 3 分鐘，各自複製回報。判斷：若 `hiddenCount` 為 0 且 `maxTimerGapMs` 很小但 RTT 仍有秒級極端值，才是網路問題；若 `hiddenCount`>0 或 `maxTimerGapMs` 與極端值相近，就是手機自己暫停。

## 實機回報 3：iPhone 完整觸覺與網路（2026-12-20 22:45 UTC，這支手機在 5G）【已實測】
| 測試 | 結果 |
|---|---|
| A 直接點真開關 | 有感 |
| B 按鈕程式點隱藏開關、C 拖曳中觸發 | 沒感（再次確認） |
| D 透明真開關蓋住按鈕 | **有感，震在「放開時」** |
| D2 透明 label 連到共用開關 | **有感** |
| E 放大的原生開關（滑動） | 有感，大小夠大 |
| F 一排開關橫滑 | 只有手指按到的那顆有感（滑過去不會每顆都喀） |
| G 系統選單、滑桿 | 沒感 |
| I 低頻咚 | 只有聲音，沒有體感；組合效果（咚＋畫面震動＋閃光）評為「普通」 |
結論：**iPhone 上「手指真的點到」的蓋法 D、D2、E 都能用，程式替人點與拖曳中連續都不行**，與 iOS 26.5 修補吻合。震在放開（click 觸發）時，不是按下時，設計上要把確認放在放開那下。低頻聲音沒有體感，不能指望。
網路（5G，直連 srflx/prflx）：收包間隔 p50 55 ms、p95 196 ms、最大 602 ms；RTT p50 25 ms、p95 454 ms（只有 7 筆）；缺包 0。這次記錄顯示頁面進過背景 2 次共約 13 秒、計時器最大卡 11.5 秒，**與上次 RTT 數秒極端值的「手機頁面被暫停」推論一致**：這次的 RTT 極端值只有 454 ms，因為背景時間較短。仍是同地測試。

## 實機回報 4：觸覺實驗室（iPhone，2026-12-20 23:02 UTC）【已實測】
真開關、按鈕蓋透明開關（ov1，放開時）、按鈕蓋透明標籤（ov2，按下時）、連點三下（ov3）都「有震」；cobalt 式程式觸發、延遲 3 秒、畫面以外的程式觸發「沒震」；Android 圖樣與聲音按鈕在 iPhone 上答「沒震」（Android 圖樣預期如此；聲音項目答案語意可能被誤解，見規格第 4 節）；畫面抖動有看到。結論與可直接使用的元件規格見 `haptic-component-spec.md`。

## 真正的跨國壓力測試需要的條件
1. 兩人真的在不同地點、**不同網路**：一人高雄、一人阿姆斯特丹（或至少兩支手機分處不同網路，例如一支 Wi-Fi、一支行動網路）。
2. 分別試：雙方 Wi-Fi、雙方行動網路（5G）、一 Wi-Fi 一行動，以及學校或公司網路（常擋直連）。行動網路與校園網最容易用到 NAT 而不能直連。
3. 要測到中繼：需先設好 TURN（見 NETWORK.md），再用 nettest.html 勾「強制只走中繼」，看延遲與穩定度；測試頁 phone-check 目前沒有 TURN 設定，不會走中繼。
4. 持續拖曳至少 60 秒，兩邊各記 RTT p50／p95／最大、收包間隔 p95、缺包數、路徑（直連或中繼）。
5. 建議再各測一次不可靠通道與 20／60 Hz，比較有無卡頓與補包。
6. 時間點：展演當天附近的時段（兩地的網路忙碌程度不同）。

## 要你用實機測的步驟
測試頁：`01_proto-web/tech/phone-check/index.html`；網址 https://nidr3st.github.io/tnda-signifier-charades/01_proto-web/tech/phone-check/index.html
1. iPhone 與 Android 各一支，各自開頁：
   - 震動：按「震 300ms」，回答有沒有感覺。
   - 傾斜：按「開啟傾斜感測」，iPhone 會跳授權；左右傾，看 gamma 範圍與 Hz。再試按「不允許」後能否重來。
   - 聲音：按「按我出聲」；iPhone 把側邊撥片打開（靜音）再按一次；再按「播放模式」那顆，看靜音下有沒有聲。藍牙耳機也試一次。
2. 同步：A 手機「開房」，B 手機輸入房號「加入」。分別試 Wi-Fi／行動網路、20 與 60 Hz、可靠與不可靠、平滑開關，兩人一起拖。看「直連或中繼」「RTT」「間隔 p95」。最好高雄與阿姆斯特丹各一人真的跨國測。
3. 每支手機按「複製回報」貼回討論串。

## 來源（讀取日期 2026-12-20）
- WebKit：An HTML Switch Control https://webkit.org/blog/15054/an-html-switch-control/
- WebKit Bug 285120（switch 觸覺需使用者啟動）：https://bugs.webkit.org/show_bug.cgi?id=285120
- ios-haptics 說明：https://unpkg.com/ios-haptics@3.1.1/README.md
- web-haptics-polyfill（MIT）：https://doublej.github.io/web-haptics-polyfill/
- Capacitor Haptics：https://capacitorjs.com/docs/apis/haptics
- w3c/vibration 郵件列表通知（提及 web-haptics 作 iOS 做法）：https://lists.w3.org/Archives/Public/public-device-apis-log/2026Mar/0000.html
- caniuse Vibration API：https://caniuse.com/vibration
- MDN Navigator.vibrate：https://developer.mozilla.org/en-US/docs/Web/API/Navigator/vibrate
- MDN DeviceOrientationEvent.requestPermission：https://developer.mozilla.org/en-US/docs/Web/API/DeviceOrientationEvent/requestPermission_static
- MDN Web Audio best practices：https://developer.mozilla.org/en-US/docs/Web/API/Web_Audio_API/Best_practices
- WebKit Bug 237322：https://bugs.webkit.org/show_bug.cgi?id=237322
- unmute-ios-audio：https://github.com/feross/unmute-ios-audio
- web.dev WebRTC data channels：https://web.dev/articles/webrtc-datachannels
- 網頁抓取工具回傳的是快取版本，與官方現況可能有落差。
