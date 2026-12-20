# 聲音設計 v3（試作，非定案）
> 目的：手機畫面很局限、iPhone 網頁沒有震動、畫面文字要少，所以**聲音同時承擔「提示」和「沉浸感」**。
> 試聽：`index.html`（每個音旁都有「白話用途」和「什麼時候播」）。本檔講設計決定、來源授權、手機限制、自審。
> 2026-12-20 ・ 沒動 spec 與其他檔案。紙線／打結已依使用者回饋**整組移除**，距離提示不綁任何視覺物件。

## 1. 一句話做法
- **質感音**（牌、紙、定格、會合）：自製合成，只用「紙、卡紙、木」三種材料發聲，不用電子嗶聲。
- **距離感**：不靠特定畫面物件，靠環境聲：對方城市的聲音由悶變清、混響由多變少、聲像由側邊移到中間，我方城市退後；最近時播「會合」。
- **每個提示都有視覺備援**（見第 3 節），因為會有人靜音或沒戴耳機。

## 2. 聲音清單（28 個檔，分四類；用途細節看 index.html）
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
| **自製合成（本包）** | 自有 | **主力**，零風險 | `index.html`、`review/v3_spec.png` |
| Web Audio API（即時混音） | 自寫 | 距離與聲像用它即時混 | [MDN](https://developer.mozilla.org/en-US/docs/Web/API/Web_Audio_API)、[Tone.js 範例](https://tonejs.github.io/examples/) |
| Tone.js／Howler.js | MIT | 備選，本案不必要 | [Tone.js](https://tonejs.github.io/)、[Howler](https://howlerjs.com/)、[Tone GitHub](https://github.com/Tonejs/Tone.js) |
| Freesound | 逐檔：**只篩 CC0**，CC BY 標示可用，NC 不用 | 補真實錄音（本環境連不到，未試） | [paper rustle](https://freesound.org/search/?q=paper+rustle&f=license%3A%22Creative+Commons+0%22)、[canal ambience](https://freesound.org/search/?q=canal+ambience&f=license%3A%22Creative+Commons+0%22)、[scooter pass](https://freesound.org/search/?q=scooter+pass+by&f=license%3A%22Creative+Commons+0%22) |
| Kenney | CC0 | 乾淨但偏電玩感，少用 | [Interface](https://kenney.nl/assets/interface-sounds)、[Impact](https://kenney.nl/assets/impact-sounds)、[Audio 全部](https://kenney.nl/assets/category:Audio) |
| Sonniss GDC | 自訂授權（不得原樣再散布） | **先不用**（公開 repo 疑慮） | [官網](https://sonniss.com/gameaudiogdc)、[授權 PDF](https://dn710009.ca.archive.org/0/items/game-audio-gdcpart-7/Sonniss.com%20-%20GDC%202023%20-%20Game%20Audio%20Bundle/License.pdf)、[摘要](https://tryslicemedia.com/podcast-tools/sonniss) |
| ElevenLabs 音效 | 免費方案不可商用；AI 生成物待查 | **先不用** | [Sound Effects](https://elevenlabs.io/sound-effects)、[商用說明](https://aliteq.com/elevenlabs-commercial-use)、[免費方案](https://www.lilachbullock.com/is-elevenlabs-free/) |
Adobe／Canva／Figma 連接器目前沒有音效生成工具，本次沒用。

## 4b. 能不能串 MCP／外掛／模型做更細的聲音？（評估與計畫，還沒花任何額度）
| 工具 | 能做什麼 | 授權／成本 | 容器能不能用 | 結論 |
|---|---|---|---|---|
| **Stable Audio 3／Open 1.0**（本機 MCP：[audio-studio-mcp](https://github.com/kanaworksai-hue/audio-studio-mcp)；模型 [Open 1.0](https://huggingface.co/stabilityai/stable-audio-open-1.0)） | 文字生成音效與背景聲，可循環、可標準化響度 | 程式 MIT；**模型是 Stability Community License，年營收未滿 100 萬美元可商用**；訓練資料全為 CC0／CC BY／Sampling+ | **不行**：需 Apple Silicon 或 NVIDIA 8 GB 顯卡，容器只有 CPU；HuggingFace 也不在網路白名單。只能在**你的電腦**上跑（有顯卡才行，未知） | 先不採用。若你的電腦有顯卡且想試，我再給安裝步驟；成品要不要進 repo，授權你決定 |
| **Freesound CC0 真實錄音**（[搜尋頁](https://freesound.org/search/?q=paper+rustle&f=license%3A%22Creative+Commons+0%22)、[API 文件](https://freesound.org/docs/api/)、[Kenney](https://kenney.nl/assets/category:Audio)） | 紙、水、腳踏車、蟬的真錄音，拿來疊在合成層上 | CC0 免費；CC BY 要標示 | 容器**連不到**；需你在專案設定放行 freesound.org，或你自己下載 | **最值得做**：合成的紙與人聲底最不像真的，真錄音能補質感 |
| **pyroomacoustics**（[GitHub](https://github.com/LCAV/pyroomacoustics)，MIT） | 模擬房間脈衝響應：用真實的早期反射與殘響取代我現在的「隨機噪音殘響」，距離感更自然 | 免費、MIT | 可（pip 在白名單內） | **建議採用**：改善遠近與殘響細節，零授權風險 |
| **Resonance Audio Web SDK**（Google，Apache-2.0，我印象中已封存但仍可用，**未實測**） | 在 Web Audio 上做房間殘響、距離衰減、雙耳空間音效 | 免費 | 可（npm 在白名單內，未試） | 值得試：耳機下的空間感；擴音下仍以 5c 的做法為主 |
| **Faust**（函數式 DSP 語言，可編譯成 Web Audio，授權 GPL 並對產生的程式碼有例外，**未逐項核對**） | 專業等級的濾波、殘響、壓縮器，可在本機離線渲染或輸出成網頁程式 | 免費 | 可（需安裝編譯器，未試） | 備選；目前 numpy/scipy 已夠用 |
| **Pedalboard**（Spotify，GPL-3.0） | 專業效果器鏈（殘響、壓縮、EQ） | GPL：離線處理輸出的音檔不受影響，但不要把它的程式碼放進成品 | 可 | 可選；與現有 scipy 重疊，暫不需要 |
| Web Audio 內建 PannerNode（HRTF） | 耳機上的 3D 定位 | 瀏覽器內建 | 可 | 耳機加分用，不在擴音下依賴 |
| **連接器**：Splice、Tella（音效庫／影片剪輯）、Descript、AudioPod（降噪、分軌）、Sonos | 各自功能；Splice 有音效庫 | Splice 為自家授權（非 CC0），其餘與本案無關 | 未連線 | 不採用（授權不在白名單或用不到） |
| **Adobe／Canva／Figma 連接器** | 目前**沒有音效生成工具**（Adobe 只有語音增強） | — | — | 不適用 |
| **外掛／skill**：asset-gen（可產生本機音效，**我沒試**，模型與授權未知）、SoundWeaver（52 個現成介面音，偏廉價感）、Audiorective（Web Audio 工具包 skill） | 各自 | 未知／社群 | — | 不採用；Audiorective 之後做互動音訊時可參考 |
**原則（使用者 12/20）**：優先開源、免費、本機能跑的工具；有額度的服務（如 ElevenLabs）留到最後，生成前先貼提示詞與說明給使用者審，一次只送一個。本檔所有評估**沒有花任何額度**。
**計畫**：①你同意放行 freesound.org（或自己下載）→ ②我挑 CC0 候選（紙、水、腳踏車、蟬、市集底）→ ③和合成層疊在一起，再用 pyroomacoustics 做距離殘響 → ④照手機喇叭檢查重驗。第 2、3 步在你放行前不會做。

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
| 手機擴音下遠近分不出 | 見第 5c 節：音量、明亮度（低通要落在 800 Hz 以上）、殘響與預延遲、起音柔化分開測，再決定組合 |
| 我沒有手機硬體 | 請用 `mp3/demo/phone_speaker_band_test.mp3`（11 段由低到高的窄頻噪音）告訴我你的手機最低聽到哪一段，我再依實測調整 200 Hz 切點與諧波量 |

## 5b. 遠近與左右怎麼做、手機擴音怎麼辦（v4 新增）
**怎麼做（白話）**
- **遠近**：三件事一起動——音量（遠的小約 28 dB）、明亮度（遠的用 700 Hz 低通，聽起來悶；近的開到 12.7 kHz）、乾濕比（遠的混響多、近的乾）。環境聲裡的單一事件（機車、腳踏車）也各有自己的「遠近值」，遠的更小聲、更悶、更多迴響。
- **左右**：用聲像（equal-power pan）。機車、電車從左掃到右，對方城市放在側邊、靠近時移到中間。
- **只當加分**：左右只有耳機或雙喇叭才明顯，**手機單喇叭幾乎聽不出**，所以遠近不靠它。

**手機擴音的檢查與發現**（`04_tools/sound-v1/src/phone_check.py`；圖 `04_tools/sound-v1/review/v4_phone_before_after.png`）
| 項目 | 檢查前 | 修正後 |
|---|---|---|
| 手機喇叭放得出的頻段（300 Hz–8 kHz）占能量 | 高雄環境聲只有 4–14%（其餘都在 300 Hz 以下，幾乎發不出聲）；放牌中／重 8–24%；定格 10% | 高雄 55–76%；放牌 90% 以上；定格 76% |
| 單聲道下混（左右相消） | 沒有相消（最差 1.1 dB，0＝全消、3＝完全不消） | 同；另把左右「延遲副本」改成「時間反轉的獨立副本」，避免單聲道時出現梳狀濾波、聽起來悶 |
| 循環接縫 | — | 改在前後接起來後再濾波，接縫差值 ≤ 1.7 倍平均樣本差（先前一度到 19.7） |
- **修法**：①切掉 200 Hz 以下（喇叭放不出，留著只吃音量）②取 260 Hz 以下的低頻做諧波激發（330 Hz 以上），耳朵靠「虛擬音高」仍感覺低沉③落桌的低頻「咚」整體上移到 300–560 Hz④音量以 300 Hz 以上頻段來對齊。
- **取捨**：低頻變少，環境聲會比較「薄」、少了 sub 的厚度；這是手機喇叭的現實，戴耳機或接外接喇叭時才會有差。
- **未驗證**：我沒有手機喇叭實測（沒有硬體），只做了頻段能量與單聲道下混的計算。

## 5c. 為什麼 v4 擴音下分不出遠近，v5 怎麼改（一次一個變因）
**v4 的錯**（使用者實聽回饋：越來越「圓」、分不出是殘響還是漸弱）：遠的版本用 700 Hz 低通。手機小喇叭本來就約從 800 Hz 往下衰減（[Oliver Smith：手機喇叭約 800 Hz 開始衰減、4–5 kHz 偏突出、很多是單聲道](https://www.oliversmithsound.com/blog/how-to-make-your-mobile-game-sound-better)），低通剛好落在喇叭自己的衰減區，結果「悶」＝「小聲＋圓」，聽不出是遠還是只是被削掉。而且來源是一團環境噪音，沒有明顯的起音可以讓殘響顯現。

**業界與研究怎麼做遠近**（我能讀到的來源；Wwise 官方部落格與 Zahorik 綜述全文我這邊打不開，只讀到搜尋摘要，下列是依摘要與一般共識整理，需要時再查證）
| 線索 | 做法 | 在手機單喇叭下 |
|---|---|---|
| 音量隨距離衰減 | 反平方定律或自訂衰減曲線（[Web Audio PannerNode 的 inverse／linear／exponential 距離模型](https://developer.mozilla.org/en-US/docs/Web/API/PannerNode/distanceModel)、[Wwise 距離建模](https://www.audiokinetic.com/en/blog/a-wwise-approach-to-spatial-audio-part-1/)） | 有效，但太小聲會變成「聽不到」而不是「遠」；範圍不能太大 |
| 乾濕比（直達聲對殘響）與預延遲 | 近＝乾，遠＝殘響占比高、預延遲拉長；研究一致認為在室內是很可靠的距離線索（[Zahorik/Bronkhorst 綜述](https://link.springer.com/article/10.3758/s13414-015-1015-1)、[Zahorik 2002](http://www.icad.org/Proceedings/2002/Zahonk2002.pdf)） | 單聲道也有效，**但需要有明顯起音的來源**才聽得出殘響尾巴 |
| 高頻衰減（空氣吸收） | 遠＝低通 | 低通必須落在喇叭放得出的頻段內（約 800 Hz 以上），不能壓到 800 Hz 以下 |
| 起音柔化／細節分層（LOD） | 遠處的聲音沒有尖銳起音、沒有細碎細節；近處才有 | 擴音下很明顯，因為是「質感」不是「大小」 |
| 近處的臨場感 | 近＝4–5 kHz 稍突出（手機喇叭本來就強的頻段） | 放大近中遠對比 |
| 多普勒與聲像 | 移動聲源才用；聲像耳機才明顯 | 只當加分 |
**專業工具的現實**：Wwise／FMOD 是專有中介軟體，無法直接放進網頁；網頁版等價物就是 Web Audio（PannerNode 距離模型＋自己的低通與殘響）。可串的開源工具見第 4b 節（pyroomacoustics 等）。

**v5 示範：一次只改一個變因**（`mp3/demo/dist_*.mp3`；每段前 1／2／3 下木魚＝近／中／遠，後接同一段腳踏車鈴＋腳步＋敲木，每檔相同）
| 檔 | 只改什麼 | 手機模擬下近→遠 |
|---|---|---|
| A | 音量 | −7、−14 dB |
| B | 明亮度（低通 3.5 k／1.6 k，全頻段音量對齊） | 重心 2752→1678 Hz；在手機模擬下遠段自然小約 8 dB（悶的聲音落在喇叭放不出的頻段） |
| C | 殘響與預延遲（全頻段音量對齊） | 乾→殘響與直達聲約相等（直達對殘響比 −0.2 dB） |
| D | 三者組合，遠比近小 12 dB | 重心 2735→2028 Hz |
| E | D＋遠處起音柔化 | 同上，且遠處腳步與敲擊變糊 |
圖：`04_tools/sound-v1/review/dist_curves.png`（各變因的近中遠曲線與建議參數）、`dist_spectra.png`（A 與 E 的近中遠頻譜）。**要請使用者驗證**：A–E 哪一個最容易分出近中遠？最好告訴我「只有 A 就夠」或「B 最明顯」之類，我再把網頁預設改成那個組合。

## 6. 自審紀錄（工具：頻譜圖＋數值；**沒有人耳**）
| 版 | 圖 | 抓到的問題 | 修法 |
|---|---|---|---|
| v1 | `review/v1_spec.png` | 紙線像寬頻沙沙（重心 4.7–6 kHz）；翻牌、剪紙偏尖；會合音有高頻亮線像玻璃玩具；環境聲比事件音大 | 降高頻、重混音量階層 |
| v2 | `review/v2a_spec.png` | 紙線調變後頻寬又撐開；會合音尾有切斷聲；斷線音尾有切痕 | 低通、淡出 |
| v3 |  `review/v3_spec.png`、`review/v3_numbers.txt` | 使用者回饋：放牌翻牌太用力、不細緻；環境聲太單一；紙線土 | 見下 |
| **v4（本版）** | `04_tools/sound-v1/review/v4_phone_before_after.png`、`v4_spec.png` | 使用者用手機擴音聽：高雄環境聲 86–96% 能量在 300 Hz 以下，手機喇叭發不出；放牌的「咚」也在低頻；循環接縫經濾波後出現暫態 | 見第 5b 節 |
- v3 牌：每次動作拆成三層——指尖摩擦（滑到位／捻起一角）、空中（翻牌的氣流與紙邊顫動）、落桌（低頻身體＋桌面共鳴＋短拍擊），三層都隨「力道」縮放；做輕／中／重三級（輕級比重級小約 11 dB）與翻牌輕柔／俐落，各兩個變體。
- v3 環境聲：每城 4 時段，聲源有**距離**（遠＝較小、較悶、較多混響）和**左右移動路徑**；高雄夜的蟲鳴第一次做成持續單音（頻譜上是一條直線，像電子嗡聲），改成每隻 3–4 下不規則脈衝。
- **仍不確定**：人聲底、麻雀、海鷗、蟲鳴、蟬是合成近似，最可能不夠真；若不夠，改用 Freesound CC0 錄音。

## 7. 待決
1. 聽完後哪些像紙雕、哪些廉價？
2. 兩城環境聲內容請兩位組員各提供自己的「早上／夜裡的聲音」，避免刻板印象（現在是我選的典型意象）。
3. CC BY 可否用；大螢幕是否放聲。
4. 靠近與會合的視覺待「兩地時差交流」新串定案，聲音再配合。
未驗證：iPhone 實機、舊版 iOS、兩端延遲、聽感、授權（Freesound 每檔要逐一確認）。
