# 聲音設計 v1：把聲音當主要提示與沉浸手段（建議，未定案）
2026-12-20 ・ 依據：approach-v1（紙線／環境聲遠近／震動）、spec-v6.1（同框 10 秒、會合、帶著）、ux-review-v1、art-v8 紙雕風格。**沒有動 spec 與任何現有檔案。**
使用者的判斷：手機畫面本身很局限，沉浸感與提示都要靠聲音；iPhone 網頁沒有震動、畫面文字要少。所以聲音要同時做兩件事：**提示（資訊）**與**質感（沉浸）**。

## 一、結論（先看這段）
1. **成品聲音走「自製合成＋授權乾淨的 CC0 錄音混合」**。小樣全部是自製合成（本包的 19 個音，零授權風險）。要更真實的紙、麻線、水聲，從 **Freesound 只篩 CC0**、**Kenney（CC0）** 補；CC BY 可用但要標示；**Sonniss、ElevenLabs 先不用**（理由見第二節）。
2. **不要用現成「嗶、叮」介面音當主角**，那就是廉價感的來源。主角是會「連續變化」的聲音：紙線張力、環境聲疊合；離散事件（放牌、打結）用有物理感的短音。
3. **每個提示都要有視覺備援**（靜音、沒戴耳機、現場太吵時），第四節列了對照。
4. 我**無法親耳聽**。以下自審靠頻譜圖與數值（有抓到問題並改了兩版），但「好不好聽、廉不廉價」需要你戴耳機聽小樣，這是這版最大的未驗證處。

## 二、來源與工具比較（授權規則：只用自製、CC0、公有領域、CC BY 並標示；不明不用）
| 來源 | 能做什麼 | 授權 | 手機網頁適合度 | 結論 | 可聽／可看的範例 |
|---|---|---|---|---|---|
| **自製合成（本包，Python 離線渲染成 wav/mp3）** | 全部事件音、紙線、環境聲 | 自製，無風險 | 檔小（mp3 共 1.2 MB），解碼快 | **主力** | 本包 `index.html` 內 19 個音；[頻譜圖](spectro/v2_final_spec.png) |
| **Web Audio API 即時合成** | 紙線張力、環境聲遠近可「連續」隨距離變（無需預錄每個距離） | 自寫程式，無風險 | iOS 需先點擊；CPU 輕 | **用來做混音與距離變化；質感音仍播預錄樣本** | [MDN Web Audio](https://developer.mozilla.org/en-US/docs/Web/API/Web_Audio_API)；[Tone.js 範例](https://tonejs.github.io/examples/)；本包 `index.html` 的「靠近體驗」 |
| **Tone.js**（MIT） | 排程、合成器、效果器；適合做木質音、混響 | MIT（程式庫） | 約 150 KB 再加載入，可用 | 備選；本案混音簡單，直接用原生 Web Audio 就夠 | [官網](https://tonejs.github.io/)、[GitHub](https://github.com/Tonejs/Tone.js)、[範例](https://tonejs.github.io/examples/) |
| **Howler.js**（MIT） | 播放樣本、處理解鎖與格式備援 | MIT | 輕量，處理 iOS 解鎖 | 備選（只播樣本時方便） | [官網](https://howlerjs.com/)、[GitHub](https://github.com/goldfire/howler.js) |
| **Freesound** | 真實錄音（紙、麻繩、水、腳踏車鈴、港口） | **逐檔不同**：CC0 可直接用；CC BY 要標示；**CC BY-NC 等非商用不用** | 預覽有 mp3/ogg；API 下載原檔要註冊金鑰 | **只篩 CC0**，必要時 CC BY 並寫進 ASSETS.md | 搜尋頁（已套 CC0 篩選）：[paper rustle](https://freesound.org/search/?q=paper+rustle&f=license%3A%22Creative+Commons+0%22)、[rope creak](https://freesound.org/search/?q=rope+creak&f=license%3A%22Creative+Commons+0%22)、[scissors paper](https://freesound.org/search/?q=scissors+cut+paper&f=license%3A%22Creative+Commons+0%22)；[API 文件](https://freesound.org/docs/api/) |
| **Kenney 音效包** | 乾淨的介面與撞擊音（桌面敲擊可借底） | **CC0** | wav/ogg，小 | 補充用；介面音偏電玩感，**少用** | [Interface Sounds（100 檔）](https://kenney.nl/assets/interface-sounds)、[Impact Sounds](https://kenney.nl/assets/impact-sounds)、[全部音效類](https://kenney.nl/assets/category:Audio) |
| **OpenGameArt** | 社群音效，部分 CC0 | **混雜**（CC0／CC BY／GPL），逐檔查 | 同上 | 備用，逐檔確認 | [Interface Sounds 頁](https://opengameart.org/content/interface-sounds)、[站首（可依授權篩）](https://opengameart.org)、[Kenney 在此也有同批](https://opengameart.org/content/interface-sounds) |
| **Wikimedia Commons 音檔** | 少量環境錄音 | 逐檔（公有領域／CC BY／CC BY-SA） | ogg 為主，iOS 支援不一 | 只作備案，要轉檔 | [搜尋 paper rustle](https://commons.wikimedia.org/w/index.php?search=paper+rustle+filetype%3Aaudio)、[搜尋 harbor ambience](https://commons.wikimedia.org/w/index.php?search=harbor+ambience+filetype%3Aaudio)、[搜尋 canal](https://commons.wikimedia.org/w/index.php?search=canal+water+filetype%3Aaudio) |
| **Sonniss GDC 免費音效包** | 大量高品質錄音 | **自訂授權合約**（非 CC0）：可商用、免標示、可修改，但**不得原樣轉售／再散布成音效庫** | 檔案大要自行轉檔 | **先不用**：不在你定的白名單，且 repo 是公開的，原檔放進去可能算再散布；要用需你確認 | [官網](https://sonniss.com/gameaudiogdc)、[授權 PDF（2023 包）](https://dn710009.ca.archive.org/0/items/game-audio-gdcpart-7/Sonniss.com%20-%20GDC%202023%20-%20Game%20Audio%20Bundle/License.pdf)、[授權摘要](https://tryslicemedia.com/podcast-tools/sonniss) |
| **ElevenLabs 音效生成** | 文字描述生成音效 | **免費方案不含商用授權**，且要標示來源；付費方案才有商用授權；AI 生成物是否適合放公開 repo 未查清 | 輸出 mp3，可用 | **先不用**（與 AI 生成圖的處理一致：查清前不進 repo） | [Sound Effects 頁](https://elevenlabs.io/sound-effects)、[商用說明（第三方整理）](https://aliteq.com/elevenlabs-commercial-use)、[免費方案說明](https://www.lilachbullock.com/is-elevenlabs-free/) |
| **Adobe／Canva／Figma 連接器** | 目前連接器只有圖像、PDF、影片、語音增強，**沒有音效生成工具**；Firefly 網頁版有音效功能但本環境無法呼叫，也沒查授權 | — | — | 本次沒用到 | — |
| **既有 skill：asset-gen** | 清單寫可產生本機音效，**我沒試**，授權與品質未知 | 未知 | — | 未試，不採用 | — |

關於 iPhone 的幾個事實（已查證）：
- iOS Safari 的 Web Audio **必須由使用者點擊後才出聲**（`AudioContext.resume()`）。
- 靜音鍵：iOS 17 起，設 `navigator.audioSession.type = 'playback'` 可讓 Web Audio 不被靜音鍵消音；舊版 iOS 需用 `<audio>`／`<video>` 元素播放的舊技巧。來源：[huddee](https://huddee.com/blog/apple-quietly-fixed-web-audio-bug)、[WebKit bug 237322](https://bugs.webkit.org/show_bug.cgi?id=237322)、[nattog.dev](https://nattog.dev/blog/web-audio-ios-unmute)。
- iPhone Safari **沒有 Vibration API**，所以震動提示不可靠（技術串前面也提過），聲音＋畫面是主力。

## 三、聲音語彙：怎麼做到「紙雕拼貼」而不廉價
風格基準（art-v8）：紙纖維、厚度、陰影、邊緣瑕疵。聲音對應：
- **材質一致**：只用「紙、卡紙、麻線、膠帶、木」五種材料發聲，不用電子嗶聲、不用玻璃叮。木質音是木琴／卡林巴式，泛音刻意壓低（第一版高泛音像玻璃玩具，改掉了）。
- **有「瑕疵」**：紙聲用隨機小爆點（紙纖維斷裂）而不是平滑噪音；麻線用 stick-slip 摩擦脈衝，不用掃頻。
- **空間感**：所有事件音過短混響（像小房間桌面），環境聲過長混響，兩者不會互相打架。
- **連續變化優先**：距離不是三段切換，是環境聲淡入淡出＋濾波器漸開（遠的像隔著紙牆悶悶的，近了才清楚）。
- 兩城各自的「聲音指紋」（避免刻板印象的懸念，**內容是我選的，要組員確認**）：
  - 高雄：機車經過（有都卜勒左右移動）、遠處港口汽笛、麻雀、市場人聲底（無字）。
  - 阿姆斯特丹：運河水聲、遠處教堂鐘旋律、腳踏車鈴與輪胎細響、海鷗。
  - 風險：這些是「典型意象」，和專案「符號所指因人而異」有張力。建議組員各提供 3 個自己會用來形容「早上這座城市」的聲音，替換或增補（也可做成牌的一部分）。

## 四、事件對應表（聲音＝提示；每項都有視覺備援）
| 事件（流程圖／spec 位置） | 聲音（檔名） | 傳達什麼 | 視覺備援（沒開聲音時） |
|---|---|---|---|
| 進入一段、可以放牌 | 輕敲兩下紙板（`15_cue_can_place`） | 輪到你、這是邀請 | 手牌輕微上浮＋一圈柔光 |
| 放下自己的牌 | 軟拍落桌（`01_card_place`） | 動作成功、牌有重量 | 牌落下的縮放與陰影 |
| **對方放牌了** | 紙從那側滑來壓桌（`16_cue_partner_placed`，依對方方向左右 pan） | 對方已動，不必看畫面 | 對方牌背從邊緣滑入 |
| 兩張牌翻開 | 氣流＋落下（`02_card_flip`） | 揭曉 | 翻牌動畫 |
| 拿起／拖動紙 | 紙張摩擦（`03_paper_rustle`） | 操作回饋 | 跟手移動 |
| **靠近：方向** | 紙線聲與腳步聲偏向對方那一側（stereo pan） | 往哪走 | 紙線在畫面上的朝向 |
| **靠近：距離** | 紙線鬆→中→緊三層連續變（`05/06/07`）＋對方城市環境聲從悶到清（低通 500→11500 Hz）＋我方環境聲退後 | 越近越緊、越清楚 | 紙線鬆緊（本來就有） |
| 人偶走一步 | 紙偶輕點（`13/14` 交替） | 每一步的實感（**補足「身體感測走路」做不到時的回饋**，手機按鈕走路也有腳步聲） | 人偶移動 |
| **會合** | 打結（`08_knot_tie`）→ 兩個木質音（`09_meet_chime`），此時環境聲壓低 | 兩人碰到了 | 線打結貼膠帶 |
| **剩 3 秒** | 三下木質滴答，音高微升（`17_cue_countdown_3s`） | 快結束 | 邊框收緊的細條，不寫數字 |
| 定格 | 雙響快門＋屏息，環境聲抽走（`10_freeze_frame`） | 這一刻被貼住 | 畫面定格＋紙框 |
| 剪／換貼紙（若用到） | 剪紙（`04_scissors_cut`） | 被改動 | 貼紙被剪開 |
| **斷線** | 紙線鬆落＋聲音蒙紗（`18_cue_disconnect`） | 對方不見了，不是你壞了 | 紙線變虛線＋小圖示（需要少量文字說明） |
| **恢復** | 線重新拉緊＋輕木質音（`19_cue_reconnect`，比會合小聲，不搶戲） | 連回來了 | 紙線變實線 |

聲音層級（避免互相蓋）：事件音 > 紙線 > 對方環境聲 > 我方環境聲；事件音出現時環境聲短暫退 6 dB（ducking）。建議整體開在 −18 dB 左右的舒適音量，會合與定格是全場最大聲。

## 五、手機與連線限制（對應設計）
| 限制 | 影響 | 設計 |
|---|---|---|
| iOS 需點擊才出聲 | 第一個畫面沒聲音 | 「進入」按鈕本身就是解鎖點（`AudioContext.resume()`＋預載）；進場畫面說明一句「戴耳機更好」 |
| iOS 靜音鍵 | 靜音時整場無聲 | iOS 17+ 設 `audioSession.type='playback'`；舊版用 `<audio>` 備援；**同時做視覺備援，不要假設一定聽得到** |
| 無震動 | 提示不能靠震動 | 聲音＋畫面，不做震動 |
| 延遲 | 觸控到出聲有 20–100 ms | 全部預載到記憶體（AudioBuffer），不即時串流；事件音很短 |
| 檔案大小 | 兩城環境聲各 18 秒 | 現況 mp3 128 kbps 全包 1.2 MB（兩個環境聲各 290 KB）。載入頁預載即可 |
| 無縫循環 | 環境聲循環不能有接縫 | 已做尾巴交叉淡入；接縫差值已量（見自審） |
| 兩端同步 | 兩人聽到的事件必須對應同一時刻 | **聲音由各自裝置依「事件訊息」本地播放**，不傳音訊；事件靠連線層廣播（放牌、會合、倒數）。倒數以伺服端或一端時間為準，各自本地播放滴答；會有數十到數百毫秒差，但每人只聽自己的，不會察覺 |
| 同時只有一個音訊內容 | 部分手機後台會暫停 | 回到前景時 `resume()`；斷線事件播 18 |
| 展演現場喇叭 | 主持端大螢幕可能放聲 | 現場只放環境聲底與會合／定格，事件音留在手機（待決） |

## 六、自審紀錄（每版圖與修法）
工具：頻譜圖＋數值（峰值、RMS、頻譜重心、循環接縫）。**限制：沒有人耳。**
1. **v1**（[頻譜圖](spectro/v1_spec.png)）問題：
   - 紙線三層像「沙沙噪音」：頻譜重心 4.7–6 kHz，寬頻全亮，沒有麻線的低沉摩擦感；→ 改濾波頻帶往下（250–3200 Hz）、加強 stick-slip 脈衝對比。
   - 翻牌、剪紙偏尖：高頻 8–12 kHz 都很亮；→ 翻牌頻帶上限 6.5 kHz，剪紙刀刃金屬鳴降 60%。
   - 會合木質音有 8–9 kHz 持續亮線，像玻璃玩具；→ 高泛音降振幅、縮短衰減。
   - 腳踏車鈴最高泛音過亮；→ 降。
   - 環境聲比事件音大聲（RMS −21 vs −24 dB），會蓋住提示；→ 環境聲壓到 −30、紙線依張力 −34／−30／−26。
   - 事件音尾端有一長段無聲（1.2 s 檔實際 0.5 s）；→ 自動裁尾。
2. **v2a**（[頻譜圖](spectro/v2a_spec.png)）問題：紙線加了脈衝後頻寬又被撐開（重心仍 4.5 kHz）；會合音第二音尾有「喀」聲（切斷）。→ 調整完畢：紙線在調變後再低通（重心降到 1.1／1.5／1.9 kHz，隨張力升高）；木質音尾加淡出。
3. **v2 final**（[頻譜圖（19 個）](spectro/v2_final_spec.png)、[數值表](spectro/v2_numbers.txt)）：再抓到斷線音 1.6 s 處有切斷痕，已加淡出。目前頻譜上看沒有明顯接縫或破音；循環接縫差值 ≤ 2.8 倍平均樣本差（鬆紙線最大，聽感待驗）。
4. **還沒做到的**：沒有人耳驗證；環境聲裡的「人聲底」、麻雀、海鷗是合成近似，**最可能聽起來不像真的**（這幾項我認為合成天花板偏低）。若耳聽不夠真，建議這幾類改用 Freesound CC0 錄音（本環境連不到 Freesound，我沒法挑與試聽，需你或有網路的串去挑）。

## 七、小樣位置與怎麼聽
資料夾：`/mnt/project-files/sound-v1/`
- `index.html`：19 個音可逐一試聽；**「靠近體驗」滑桿**可聽距離從遠到近的環境聲疊合、紙線收緊、近到自動打結＋會合。需用 http 開（資料夾內 `python3 -m http.server`），iPhone 要先點「開始」。
- `wav/`（原檔 8 MB）、`mp3/`（網頁用 1.2 MB）、`spectro/`（自審圖與數值）、`src/synth.py`（合成程式，可重現）、`src/analyze.py`。
- 授權：全部自製，無外部素材。尚未放進 repo，也沒更新 ASSETS.md；放進去前請你確認。

## 八、待你決定／確認
1. 你聽過小樣後，哪幾個「像紙雕」、哪幾個「廉價」？（我最不確定：人聲底、麻雀、海鷗、會合木質音）
2. 兩城環境聲的內容要不要請兩位組員各提供自己的聲音清單（避免刻板印象）。
3. 是否接受「Freesound 只篩 CC0 補真實錄音」，以及 CC BY 是否可用（要標示）。Sonniss 與 ElevenLabs 是否維持不用。
4. 展演現場：大螢幕端要不要放聲，還是只有手機。
5. 紙偶腳步聲：按按鈕走路時也播，是否符合你想把「身體感測走路」降為次要的方向（`ux`／approach 建議 ① 身體為主、③ 按鈕備案，聲音讓兩者都有實感）。

未驗證清單：iPhone 實機出聲與靜音鍵行為、舊 iOS、兩端事件到聲音的延遲、聽感品質、授權（Freesound 每檔要逐一確認）。
