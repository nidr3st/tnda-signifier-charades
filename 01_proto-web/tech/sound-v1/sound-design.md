# 聲音設計 v3（試作，非定案）
> 目的：手機畫面很局限、iPhone 網頁沒有震動、畫面文字要少，所以**聲音同時承擔「提示」和「沉浸感」**。
> 試聽：`index.html`（每個音旁都有「白話用途」和「什麼時候播」）。本檔講設計決定、來源授權、手機限制、自審。
> 2026-12-20 ・ 沒動 spec 與其他檔案。紙線／打結已依使用者回饋**整組移除**，距離提示不綁任何視覺物件。

## 1. 一句話做法
- **質感音**（牌、紙、定格、會合）：自製合成，只用「紙、卡紙、木」三種材料發聲，不用電子嗶聲。
- **距離感**：不靠特定畫面物件，靠環境聲：對方城市的聲音由悶變清、混響由多變少、聲像由側邊移到中間，我方城市退後；最近時播「會合」。
- **每個提示都有視覺備援**（見第 3 節），因為會有人靜音或沒戴耳機。

## 2. 聲音清單（27 個檔，分四類；用途細節看 index.html）
| 類別 | 檔案 | 用途 |
|---|---|---|
| 牌 `mp3/cards/` | 放牌 輕×2、中×2、重×1；翻牌 輕柔×2、俐落×2；拿起拖動紙 | 每次播放**隨機挑變體＋音高 ±3%＋音量隨機**，不會連兩次一樣；翻牌兩張牌各播一個、間隔 80–200 ms |
| 提示 `mp3/cues/` | 可以放牌、對方放牌了、剩 3 秒、斷線、恢復 | 取代震動與文字的資訊 |
| 重要時刻 `mp3/moments/` | **會合**、定格、紙偶走一步 A／B | 會合＝兩人化身碰在一起那一刻（**不是連線成功**）；使用者聽過覺得不錯先保留，美術風格定案後可能微調 |
| 環境聲 `mp3/ambient/` | 高雄、阿姆斯特丹各 4 個時段（早／午／傍晚／夜）18 秒無縫循環 | 每段背景；事件都有遠近與左右移動（機車經過、腳踏車經過、電車駛過、船、鐘聲遠近） |
- 已移除：紙線鬆／中／緊、打結、剪紙（使用者否決紙線；剪紙目前玩法用不到）。
- 恢復／斷線音也改成不依紙線：斷線＝聲音被蓋上一層紗，恢復＝紗打開。

## 3. 事件對應與視覺備援
| 事件 | 聲音 | 視覺備援（沒開聲音時） |
|---|---|---|
| 輪到你放牌 | 可以放牌 | 手牌輕微上浮＋柔光 |
| 放牌 | 放牌（力道隨手勢快慢選輕／中／重） | 牌落下的縮放與陰影 |
| 對方放牌了 | 對方放牌（依對方方向左右 pan） | 對方牌背從邊緣滑入 |
| 兩張牌翻開 | 翻牌輕柔；揭曉時用俐落 | 翻牌動畫 |
| 拖動牌 | 拿起拖動紙 | 跟手移動 |
| 化身走路 | 紙偶走一步（A、B 輪流） | 化身移動 |
| 兩城距離拉近 | 環境聲疊合（見第 1 節）| 視覺待「兩地時差交流」新串定案後配合 |
| 會合 | 會合 | 待該新串的視覺 |
| 剩 3 秒 | 剩 3 秒 | 邊框收緊的細條，不寫數字 |
| 定格 | 定格 | 畫面定格 |
| 斷線／恢復 | 斷線／恢復 | 提示圖示＋少量文字 |
聲音層級：事件音 > 對方環境聲 > 我方環境聲；事件音出現時環境聲短暫退 6 dB。

## 4. 來源與授權（只用自製、CC0、公有領域、CC BY 標示；不明不用）
| 來源 | 授權 | 結論 | 範例 |
|---|---|---|---|
| **自製合成（本包）** | 自有 | **主力**，零風險 | `index.html`、`04_tools/sound-v1/review/v3_spec.png` |
| Web Audio API（即時混音） | 自寫 | 距離與聲像用它即時混 | [MDN](https://developer.mozilla.org/en-US/docs/Web/API/Web_Audio_API)、[Tone.js 範例](https://tonejs.github.io/examples/) |
| Tone.js／Howler.js | MIT | 備選，本案不必要 | [Tone.js](https://tonejs.github.io/)、[Howler](https://howlerjs.com/)、[Tone GitHub](https://github.com/Tonejs/Tone.js) |
| Freesound | 逐檔：**只篩 CC0**，CC BY 標示可用，NC 不用 | 補真實錄音（本環境連不到，未試） | [paper rustle](https://freesound.org/search/?q=paper+rustle&f=license%3A%22Creative+Commons+0%22)、[canal ambience](https://freesound.org/search/?q=canal+ambience&f=license%3A%22Creative+Commons+0%22)、[scooter pass](https://freesound.org/search/?q=scooter+pass+by&f=license%3A%22Creative+Commons+0%22) |
| Kenney | CC0 | 乾淨但偏電玩感，少用 | [Interface](https://kenney.nl/assets/interface-sounds)、[Impact](https://kenney.nl/assets/impact-sounds)、[Audio 全部](https://kenney.nl/assets/category:Audio) |
| Sonniss GDC | 自訂授權（不得原樣再散布） | **先不用**（公開 repo 疑慮） | [官網](https://sonniss.com/gameaudiogdc)、[授權 PDF](https://dn710009.ca.archive.org/0/items/game-audio-gdcpart-7/Sonniss.com%20-%20GDC%202023%20-%20Game%20Audio%20Bundle/License.pdf)、[摘要](https://tryslicemedia.com/podcast-tools/sonniss) |
| ElevenLabs 音效 | 免費方案不可商用；AI 生成物待查 | **先不用** | [Sound Effects](https://elevenlabs.io/sound-effects)、[商用說明](https://aliteq.com/elevenlabs-commercial-use)、[免費方案](https://www.lilachbullock.com/is-elevenlabs-free/) |
Adobe／Canva／Figma 連接器目前沒有音效生成工具，本次沒用。

## 5. 手機限制與對策
| 限制 | 對策 |
|---|---|
| iOS 要先點一下才出聲 | 「進入」按鈕就是解鎖點：`AudioContext.resume()`＋預載 |
| iOS 靜音鍵 | iOS 17+ 設 `navigator.audioSession.type='playback'`；舊版用 `<audio>` 備援；**不假設一定聽得到，所以每個提示都有視覺備援**（[說明](https://huddee.com/blog/apple-quietly-fixed-web-audio-bug)、[WebKit bug](https://bugs.webkit.org/show_bug.cgi?id=237322)） |
| iPhone 無震動 | 聲音＋畫面 |
| 延遲 | 全部預載成 AudioBuffer，事件音很短 |
| 檔案大小 | mp3 128 kbps 全包約 2.8 MB；環境聲只載入選到的時段 |
| 兩端同步 | 各自裝置依事件訊息**本地播放**，不傳音訊；差幾十到幾百毫秒聽不出來 |
| 展演現場 | 大螢幕是否放聲待決 |

## 6. 自審紀錄（工具：頻譜圖＋數值；**沒有人耳**）
| 版 | 圖 | 抓到的問題 | 修法 |
|---|---|---|---|
| v1 | `04_tools/sound-v1/review/v1_spec.png` | 紙線像寬頻沙沙（重心 4.7–6 kHz）；翻牌、剪紙偏尖；會合音有高頻亮線像玻璃玩具；環境聲比事件音大 | 降高頻、重混音量階層 |
| v2 | `04_tools/sound-v1/review/v2a_spec.png` | 紙線調變後頻寬又撐開；會合音尾有切斷聲；斷線音尾有切痕 | 低通、淡出 |
| **v3（本版）** | `04_tools/sound-v1/review/v3_spec.png`、`v3_numbers.txt` | 使用者回饋：放牌翻牌太用力、不細緻；環境聲太單一；紙線土 | 見下 |
- v3 牌：每次動作拆成三層——指尖摩擦（滑到位／捻起一角）、空中（翻牌的氣流與紙邊顫動）、落桌（低頻身體＋桌面共鳴＋短拍擊），三層都隨「力道」縮放；做輕／中／重三級（輕級比重級小約 11 dB）與翻牌輕柔／俐落，各兩個變體。
- v3 環境聲：每城 4 時段，聲源有**距離**（遠＝較小、較悶、較多混響）和**左右移動路徑**；高雄夜的蟲鳴第一次做成持續單音（頻譜上是一條直線，像電子嗡聲），改成每隻 3–4 下不規則脈衝。
- **仍不確定**：人聲底、麻雀、海鷗、蟲鳴、蟬是合成近似，最可能不夠真；若不夠，改用 Freesound CC0 錄音。

## 7. 待決
1. 聽完後哪些像紙雕、哪些廉價？
2. 兩城環境聲內容請兩位組員各提供自己的「早上／夜裡的聲音」，避免刻板印象（現在是我選的典型意象）。
3. CC BY 可否用；大螢幕是否放聲。
4. 靠近與會合的視覺待「兩地時差交流」新串定案，聲音再配合。
未驗證：iPhone 實機、舊版 iOS、兩端延遲、聽感、授權（Freesound 每檔要逐一確認）。
