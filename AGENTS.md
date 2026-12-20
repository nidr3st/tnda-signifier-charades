# AGENTS｜SIGNIFIER City to City（高雄 × 阿姆斯特丹）
> 用途：給接手的 AI 工具與組員，pull 下來讀完即可動工
> 最後更新：2026-12-21（台北時間）｜現行規格：spec-v6

## 0. 一定要先知道的三件事
1. **唯一規格依據：`00_docs/proposal/spec-v6/spec.md`。** 有出入以它為準。
2. **spec-v5（事件卡＋全場貼紙）以及更早的玩法（比手畫腳、眾人蓋一天、同格對撞、邀請卡、城市規則／吊橋、符號落差、翻譯、極簡猜答等）都已被使用者否決，不要照做。** 它們只在 `00_docs/proposal/archive/`、`05_prototypes-archive/` 當思考紀錄。
3. 規格裡標「待定」的地方不要自己補成定案：先做可抽換的「暫代版」，並在畫面上標「暫代」。

## 1. 現行玩法一句話（spec-v6，未試玩）
高雄一位、阿姆斯特丹一位，1v1。一天分時段（共四段：早晨、中午、傍晚、第四段（半夜／清晨，待試）），每段是一個「待補的格」加一個任務。在地人用自己城市的素材（組員真實拍的片段）放進格子，訪客用虛擬化身補上自己那一半，補滿＝完成；上一段結果帶進下一段。一天完成後解鎖「抵達的一刻」：海報紙片撕開，露出對岸組員當下的即時鏡頭（先拼貼化），訪客化身疊進去同框。換邊，另一人完成對方城市的一天。輸出兩張城市一天海報。**不評比、無分數、無排名、不判對錯**，只顯示完成與否與解鎖。

## 2. 待定項（卡人的，不要當成已定）
| 待定 | 現況與給 agent 的做法 |
|---|---|
| **每格「為什麼這樣放」** | 已選接法 B（缺一不可）：兩人手上拿不同的牌、看不到對方的，兩邊都放才成格，搭哪兩張沒有配對答案。內容待定。做可抽換介面 `cellInteraction`，畫面標「互動內容待定」。不要自創配對規則 |
| **卡牌實際內容與誰寫** | 互相給：每人手上是自己城市可給對方的牌。骨架見 `00_docs/proposal/spec-v6/card-bank-skeleton.md`；內容須是組員真實經驗，不由 AI 編。先用佔位，欄位預留 `clip_id, city, slot, tags` |
| 一天每段的任務、時長 | 共四段：早晨、中午、傍晚、第四段（半夜或清晨，待試）；任務文字待組員寫。全放設定檔，暫代並標示 |
| 抵達的一刻（即時鏡頭拼貼化） | 使用者決定先做出來試效果；可行性未知。備案＝預錄拼貼化片段；即時鏡頭放第二階段，需 iPhone 真機測 |
| 手勢卡具體手勢 | 形式保留（放牌／抓取）；輸入層做成可替換（滑鼠／觸控／鏡頭手勢） |
| 阿姆斯特丹端能拍什麼、人數、網路、展演時長 | 向組員確認 |

## 3. 先讀順序
1. `00_docs/proposal/spec-v6/spec.md`（規格）
2. `00_docs/proposal/handoff-v3.md`（交接單：能先做什麼、驗收、失敗路徑、第一句指令）
3. `00_docs/proposal/concept-v1/concept-anchor.md`（保留／不採／偏離原企劃書之處）
4. `00_docs/proposal/meaning-v1/`（1–6 號示意圖，6 號＝抵達的一刻）
5. `00_docs/research/`（技術查證：網路、鏡頭、費用、金鑰；`feasibility-checklist-8-tests.md`＝真機要測的 8 項，舊版寫的但仍有用）
6. 美術：`03_collage-render/avatar-kit/STYLE.md`、`README.md`
7. 流程圖 v8：`00_docs/flowcharts/v8/flow-script.md`；畫法：`00_docs/flowcharts/method/`（劇本式：誰→動作→系統→畫面變化；一頁一觸發；切換前後兩格；補失敗路徑）
8. 舊版處理建議：`00_docs/proposal/archive-candidates.md`

## 4. 現況：哪些已是新版、哪些還是舊版
| 項目 | 狀態 |
|---|---|
| 規格 spec-v6、交接單 handoff-v3、概念錨點、示意圖、技術查證 | 新版（12/21） |
| 流程圖 | **v8（依 spec-v6，現行）：`00_docs/flowcharts/v8/index.html` 與 `flow-script.md`**；v3–v7 是舊玩法，只當畫法範本 |
| 網頁原型 `01_proto-web/`（v8） | **玩法層是舊的事件卡版，不要照做**。可沿用的底子：骨架與網路層、預錄機制、render 分層、控台。玩法層要依 handoff-v3 重寫 |
| 造型庫 `03_collage-render/avatar-kit/` | 大致可用；頭是地標替身，不是人臉，待美術決定 |
| 題庫 | 比手畫腳題庫（02_gesture-bank）與事件卡題庫（05_prototypes-archive/visitor-bank-v1-event-cards）都是舊玩法，不要用 |

## 5. 跑原型（舊玩法 v8，當技術底子看）
- 在 repo 根目錄執行 `python3 01_proto-web/tools/server.py 8769`（只用標準庫，埠 8769）。
- 大螢幕 `http://localhost:8769/01_proto-web/stage.html`（`?bots=14`、`?auto`），另有 `host.html`、`costume.html`、`visitor.html`、`local.html`、`play.html`。細節見 `01_proto-web/README.md`。
- 鏡頭用 `05_prototypes-archive/v3/mp/`（MediaPipe，本機運算）。iPhone 開鏡頭必須 https；區網 http 開不了。
- 新版第一版目標（見 handoff-v3 第 7 節）：單機、不開鏡頭、不連線，能走完 4 段暫代的一天＋抵達的一刻（預錄）＋換邊＋結尾海報。

## 6. 路徑對照（交接單與規格寫的是專案工作區路徑，在本 repo 為）
| 文件裡的路徑 | 本 repo |
|---|---|
| proposal-v2/ | 00_docs/proposal/（舊版在 archive/） |
| research/ | 00_docs/research/ |
| flowcharts-v3/、flowchart-method/ | 00_docs/flowcharts/、00_docs/flowcharts/method/ |
| gesture-proto/v8/ | 01_proto-web/ |
| gesture-proto/v1 到 v7、concept-ab | 05_prototypes-archive/ |
| collage-style/avatar-kit/ | 03_collage-render/avatar-kit/（v8 內另有一份 01_proto-web/assets/avatar-kit） |
| collage-style/refs、materials、images | 00_docs/art-direction/ |
| gesture-bank/ | 02_gesture-bank/（舊玩法） |

## 7. 規則
- 不呼叫付費 API、不租主機、不買網域；公開頁面（GitHub Pages）不能放任何金鑰；預錄備案要能斷網跑完。
- 畫面不出現分數、成功、失敗、排名；不做計分欄位。所有範例數據、預錄內容標「示意」「預錄」。
- 每次更新，同步更新 00_docs 的規格、交接單、流程圖與 README 資料夾表；舊版移 archive，不直接刪。
- 資料夾與檔名英文小寫（既有中文檔名沿用）；單檔超過約 50 MB 才用 Git LFS（雲端推不了 LFS，需從使用者電腦推）。
- 介面語意色：藍＝高雄、橘＝阿姆斯特丹（形象服裝色另計）。

## 8. 協作規則（保護 repo；人與 AI agent 都要遵守）
- **不得直接推 `main`，不得強制推送、不得刪分支或改寫歷史。** `main` 有保護規則，直接推會被擋。
- 流程：從 `main` 開自己的分支（`名字/主題`，例如 `ming/day-config`）→ 在分支上改 → 開 Pull Request → 等 `@nidr3st` 審核合併。CI 會自動檢查。
- **唯讀（只能新增檔案，不能修改或刪除）**：`00_docs/proposal/spec-v6/`、`handoff-v3.md`、`concept-v1/`、`meaning-v1/`、`archive/`、`05_prototypes-archive/`、`AGENTS.md`、`.github/`。規格要改，請在 PR 或 issue 寫建議，由 `@nidr3st` 改。
- **可以改**：`01_proto-web/`（新版原型）、`03_collage-render/`、`04_tools/`、`00_docs/flowcharts/`（新增版本，舊版不覆蓋）、`00_docs/data-sources/`、`00_docs/research/`。
- 想淘汰舊檔：移到 archive 資料夾放新檔，不要刪（受保護路徑下的既有檔不能動，請在 PR 提出，由擁有者處理）。
- 本機自檢：`python3 04_tools/check_protected.py origin/main`。
- 不要提交 `.env`、金鑰、組員個人資料（學號、電話、信箱）、他人作品的未授權圖片。
- 一個 PR 做一件事；說明寫「改了什麼、為什麼、有沒有動到待定項」。
