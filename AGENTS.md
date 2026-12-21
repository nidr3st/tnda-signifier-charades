# AGENTS｜SIGNIFIER City to City（高雄 × 阿姆斯特丹）
> 用途：給接手的 AI 工具與組員，pull 下來讀完即可動工
> 最後更新：2026-12-21（台北時間）｜現行規格：spec-v6

## 0. 一定要先知道的三件事
1. **唯一規格依據：`00_docs/proposal/spec-v6/spec.md`。** 有出入以它為準；`spec-v6.1.md`（同資料夾）有補充或修訂處，文件之間有出入時，以 spec-v6.1 為準。
2. **spec-v5（事件卡＋全場貼紙）以及更早的玩法（比手畫腳、眾人蓋一天、同格對撞、邀請卡、城市規則／吊橋、符號落差、翻譯、極簡猜答等）都已不採用，請勿照做。** 它們的檔案已在 12/21 整理時刪除，只剩 git 歷史（整理前 commit `2e6d7cc`）與 `VERSIONS.md` 的玩法時間線，當思考紀錄。
3. 規格裡標「待定」的地方不要自己補成定案：先做可抽換的「暫代版」，並在畫面上標「暫代」。

## 1. 現行玩法一句話（spec-v6，未試玩）
高雄一位、阿姆斯特丹一位，1v1。一天分時段（共四段：早晨、中午、傍晚、第四段（半夜／清晨，待試）），每段是一個「待補的格」加一個任務。在地人用自己城市的素材（組員真實拍的片段）放進格子，訪客用虛擬化身補上自己那一半，補滿＝完成；上一段結果帶進下一段。一天完成後解鎖「抵達的一刻」：海報紙片撕開，露出對岸組員當下的即時鏡頭（先拼貼化），訪客化身疊進去同框。換邊，另一人完成對方城市的一天。輸出兩張城市一天海報。**不評比、無分數、無排名、不判對錯**，只顯示完成與否與解鎖。

## 2. 待定項（卡人的，不要當成已定）
| 待定 | 現況與給 agent 的做法 |
|---|---|
| **每格「為什麼這樣放」** | 已選接法 B（缺一不可）：兩人手上拿不同的牌、看不到對方的，兩邊都放才成格，搭哪兩張沒有配對答案。內容待定。做可抽換介面 `cellInteraction`，畫面標「互動內容待定」。不要自創配對規則 |
| **卡牌實際內容與誰寫** | 互相給：每人手上是自己城市可給對方的牌。骨架見 `00_docs/proposal/spec-v6/card-bank-skeleton.md`；內容須是組員真實經驗，不由 AI 編。先用佔位，欄位預留 `clip_id, city, slot, tags` |
| 一天每段的任務、時長 | 共四段：早晨、中午、傍晚、第四段（半夜或清晨，待試）；任務文字待組員寫。全放設定檔，暫代並標示 |
| 抵達的一刻（即時鏡頭拼貼化） | 決定先做出來試效果；可行性未知。備案＝預錄拼貼化片段；即時鏡頭放第二階段，需 iPhone 真機測 |
| 手勢卡具體手勢 | 形式保留（放牌／抓取）；輸入層做成可替換（滑鼠／觸控／鏡頭手勢） |
| 阿姆斯特丹端能拍什麼、人數、網路、展演時長 | 向組員確認 |

## 3. 先讀順序
以根目錄 `README.md` 的「實行流程」為準，順序如下：
1. `00_docs/HANDOFF.md`（交接說明：做了什麼、玩法、必須保留的條件、誰管什麼）
2. `00_docs/STATUS.md`（已定、未定、進行中事項、已知問題與自我檢查）
3. `00_docs/proposal/spec-v6/spec.md` 與 `spec-v6.1.md`（規格；有出入以 spec-v6.1 為準）
4. `00_docs/proposal/script-v1/script.md`（一天四段劇本與備援路徑）
5. 流程圖 v9.2：`00_docs/flowcharts/v9-2/index.html`（簡易版 `simple/`、與前版差異 `CHANGES.md`）與對照表 `00_docs/proposal/script-v1/flow-script-map.md`；畫法：`00_docs/flowcharts/method/`
6. 本檔（協作規則、授權規則）
之後依需要再讀：
- `00_docs/proposal/handoff-v3.md`（舊工作區路徑的交接單；能先做什麼、驗收、第一句指令）
- `00_docs/proposal/concept-v1/concept-anchor.md`（保留／不採／偏離原企劃書之處）、`00_docs/proposal/meaning-v1/`（示意圖，6 號＝抵達的一刻）
- `00_docs/research/`（技術查證：網路、鏡頭、費用、金鑰；`feasibility-checklist-8-tests.md`＝真機要測的 8 項）
- 美術：`00_docs/HANDOFF-ART.md`、`03_collage-render/avatar-kit/STYLE.md`
- 舊版整理結果：`00_docs/proposal/archive-candidates.md`；新檔放哪看 `00_docs/FILING-RULES.md`
## 4. 現況：哪些已是新版、哪些還是舊版
| 項目 | 狀態 |
|---|---|
| 規格 spec-v6、交接單 handoff-v3、概念錨點、示意圖、技術查證 | 新版（12/21） |
| 流程圖 | **v9.2（現行）：`00_docs/flowcharts/v9-2/index.html`**，依 spec-v6.1；玩法串仍在調整，之後會更新；v3–v8 舊版已刪（畫法見 `method/`） |
| 網頁原型 `01_proto-web/`（v11） | 新版，依 spec-v6；Chrome 桌機測過，真手機、真鏡頭、跨國連線都沒測 |
| 造型庫 `03_collage-render/avatar-kit/` | 大致可用；頭是地標替身，不是人臉，待美術決定 |
| 題庫 | 比手畫腳題庫與事件卡題庫都是舊玩法，已刪除，不要用 |

## 5. 跑原型 v11（依 spec-v6／v6.1 與流程圖 v9.2，現行）
- 在 repo 根目錄執行 `python3 01_proto-web/tools/server.py 8790`（只用標準庫，**埠 8790**）。
- 首頁 `http://localhost:8790/index.html`；大螢幕 `/stage.html`；組員手機 `/play.html?me=khh`（高雄）、`/play.html?me=ams`（阿姆斯特丹）；主持控台 `/host.html`；造型 `/costume.html`。手機用同一個 Wi-Fi，連終端機印出的 `http://<電腦IP>:8790/...`。
- **不開伺服器的單機模式**：`python3 -m http.server 8791` 在 `01_proto-web/` 底下執行，同一個瀏覽器開多個分頁（大螢幕＋兩個 play＋控台），用 BroadcastChannel 同步。也能放 GitHub Pages（只能單一瀏覽器示範）。
- 手機開鏡頭要 https 或 localhost；鏡頭失敗不影響玩。細節、已測與未測項、已知缺口：`01_proto-web/README.md`。
- 舊 v8（事件卡玩法）已刪除（git 歷史 `2e6d7cc`，摘要見 `05_prototypes-archive/README.md`）；MediaPipe 在 `01_proto-web/vendor/mp/`。
- 全部任務文字、牌、段數都是佔位，只改 `01_proto-web/data/content.json`。
- 新版下一步：真 iPhone／Android 實測、真鏡頭、跨城連線（PeerJS 或通道，未測）、組員決定牌內容與每格「為什麼這樣放」。

## 6. 路徑對照（交接單與規格寫的是專案工作區路徑，在本 repo 為）
| 文件裡的路徑 | 本 repo |
|---|---|
| proposal-v2/ | 00_docs/proposal/ |
| research/ | 00_docs/research/ |
| flowcharts-v3/、flowchart-method/ | 00_docs/flowcharts/、00_docs/flowcharts/method/ |
| gesture-proto/v9/ | 01_proto-web/ |
| gesture-proto/v1 到 v8、concept-ab | 已刪除（git 歷史 `2e6d7cc`；摘要 05_prototypes-archive/README.md） |
| collage-style/avatar-kit/ | 03_collage-render/avatar-kit/（v9 內另有一份 01_proto-web/assets/avatar-kit） |
| collage-style/refs、materials、images | 00_docs/art-direction/ |
| gesture-bank/ | 已刪除（舊玩法） |

## 7. 規則
- 不呼叫付費 API、不租主機、不買網域；公開頁面（GitHub Pages）不能放任何金鑰；預錄備案要能斷網跑完。
- 畫面不出現分數、成功、失敗、排名；不做計分欄位。所有範例數據、預錄內容標「示意」「預錄」。
- 每次更新，同步更新 00_docs 的規格、交接單、流程圖與 README 資料夾表；舊版在新版合併時直接刪除（git 歷史可還原），不再建 archive 資料夾。
- 資料夾與檔名英文小寫（既有中文檔名沿用）；單檔超過約 50 MB 才用 Git LFS（雲端推不了 LFS，需從維護者電腦推）。
- 介面語意色：藍＝高雄、橘＝阿姆斯特丹（形象服裝色另計）。

## 8. 協作規則（保護 repo；人與 AI agent 都要遵守）
- **不得直接推 `main`，不得強制推送、不得刪分支或改寫歷史。** `main` 有保護規則，直接推會被擋。
- 流程：從 `main` 開自己的分支（`名字/主題`，例如 `ming/day-config`）→ 在分支上改 → 開 Pull Request → 等 `@nidr3st` 審核合併。CI 會自動檢查。
- **唯讀（只能新增檔案，不能修改或刪除）**：`00_docs/proposal/spec-v6/`、`handoff-v3.md`、`concept-v1/`、`meaning-v1/`、`AGENTS.md`、`.github/`。規格要改，請在 PR 或 issue 寫建議，由 `@nidr3st` 改。
- **可以改（一般組員與維護者）**：`01_proto-web/`（新版原型）、`03_collage-render/`、`04_tools/`、`00_docs/flowcharts/`（新增版本，舊版不覆蓋）、`00_docs/data-sources/`、`00_docs/research/`。
- **美術接手者（`art/` 分支）的範圍較窄**：只改 `00_docs/HANDOFF-ART.md` 第 1 至 2 節列出的路徑（素材、`css/ui.css`、四支 `render/` 檔、`images/`、`03_collage-render/`、`00_docs/art-direction/`、`ASSETS.md`），其餘先在 PR 討論；`04_tools/check_art_scope.py` 會檢查。
- 想淘汰舊檔：在新版的 PR 裡直接刪除（git 歷史可還原）；受保護路徑下的既有檔不能動，請在 PR 提出，由擁有者處理。新檔位置與命名見 `00_docs/FILING-RULES.md`，PR 前跑 `python3 04_tools/check_layout.py origin/main`。
- 本機自檢：`python3 04_tools/check_protected.py origin/main`。
- 不要提交 `.env`、金鑰、組員個人資料（學號、電話、信箱）、他人作品的未授權圖片。
- 一個 PR 做一件事；說明寫「改了什麼、為什麼、有沒有動到待定項」。

## 9. 圖片與素材授權（務必遵守，repo 是公開的）
- **來源或授權查不到，一律不進 repo。** 每個放進 repo 的圖片、字型、影片、程式庫都要登記在 `ASSETS.md`（來源、作者、授權、可否公開、是否進成品），缺欄位的 PR 不得合併。
- 參考圖與測試照只供內部評估：只記網址與說明，**不放圖檔**。別人的作品（Canva、Wikimedia 非自由授權、遊戲截圖、品牌圖）不得放入。
- 組員提供的照片或影片，先確認對方有權提供、入鏡者同意；不放清楚人臉與車牌。
- 不貼 GPL 程式碼；第三方函式庫要記名稱與授權。已移出的素材清單見 `ASSETS.md` 第 2 節。

