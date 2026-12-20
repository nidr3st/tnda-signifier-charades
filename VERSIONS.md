# 版本對照表｜每個 v 幾是做什麼的
> 最後更新：2026-12-21。依實際檔案與各討論串紀錄整理；查不到的寫「未確認」。
> 位置寫法：**repo** ＝ GitHub 路徑；**工作區** ＝ 專案共用資料夾 `/mnt/project-files/`（尚未推上 GitHub 的會註明）。
> 先記一件事：**不同東西的 v 幾是各算各的**。例如「流程圖 v8」「原型 v9」「規格 v6」剛好都對應同一個玩法（規格 v6），但編號不相等。

## 一、現行版（只看這張）
| 類別 | 現行版 | 一句話 | 位置 |
|---|---|---|---|
| 規格 | **spec-v6＋v6.1** | v6＝1v1 訪客完成對方城市的一天，缺一不可的牌，不評比；**v6.1＝翻牌後改「兩人同框演 10 秒」，會合＋帶著物件進下一段**（有出入以 v6.1 為準） | repo `00_docs/proposal/spec-v6/spec.md`、`spec-v6.1.md` |
| 交接單 | **handoff-v3＋addendum** | 把 spec-v6 變成「先做什麼、怎麼驗收、失敗怎麼辦」；addendum 補 v6.1 的差異 | repo `00_docs/proposal/handoff-v3.md`、`handoff-v3-addendum.md` |
| 提案文件 | Google 文件「提案整合」分頁 10 第 22 節 | 同 spec-v6 的文件版，加「演變脈絡」 | Google 文件；repo `00_docs/proposal/charades-spec-full-history.md`（第 22 節現行，其餘標舊版） |
| 流程圖 | **v9.1** | 依 spec-v6.1（翻牌後兩人同框演 10 秒）的劇本式流程圖，21 頁加簡易 3 張，含失敗路徑；玩法串正在設計「人偶靠近操作」，之後還會更新 | repo `00_docs/flowcharts/v9-1/`；工作區 `flowcharts-v9-1/`。v3–v8 已移到 `00_docs/flowcharts/archive/` |
| 原型 | **v9**（repo）／**v10**（工作區） | v9＝依 spec-v6 的雙城一天；v10＝v9 加真正的 PeerJS 兩地連線與 `nettest.html` | v9：repo `01_proto-web/`；v10：工作區 `gesture-proto/v10/`，**尚未在 repo** |
| 造型庫 | **avatar-kit v1**（repo）；**avatar-kit-v8**（工作區，新） | v1＝程式畫的初稿；v8＝「紙雕光影」重做版（@2x） | v1：repo `03_collage-render/avatar-kit/`；v8：工作區 `art-v8/avatar-kit-v8/`，**尚未在 repo** |
| 美術方向 | **art-style-v7 選紙片拼貼 ＋ art-v8 紙雕光影** | v7 決定風格；v8 把質感做精 | repo `00_docs/art-direction/style-eval-v7/`；v8 在工作區 `art-v8/`，**尚未在 repo** |
| 題庫 | **card-bank-skeleton＋card-bank-tree** | 牌的骨架；tree 加兩層（基本牌＋依「帶著」標籤多加的牌），內容要組員寫（尚無內容） | repo `00_docs/proposal/spec-v6/` |
| 連線 | **v10 的 PeerJS（nettest）** | 免費總機＋直連，TURN 備援，最後預錄 | 工作區 `gesture-proto/v10/NETWORK.md`、`tech-explainer/`；研究在 repo `00_docs/research/` |
| 示意圖 | **meaning-v1 的 1–6 號** | 6 號＝抵達的一刻 | repo `00_docs/proposal/meaning-v1/` |
| UX 審查 | **ux-review-v1** | 審查流程圖 v8 與原型 v9 的操作與 UI，三份修改清單 | 工作區 `ux-review-v1/`，**尚未在 repo** |

## 二、玩法方向的時間線（所有「舊版」都對應這條線）
| 玩法方向 | 做什麼 | 為什麼被取代 | 對應的版本 |
|---|---|---|---|
| ① 合作交流（符號卡傳話） | 兩人用符號卡傳話，猜中得分，沒猜中合成變體卡 | 使用者最新方向改為比手畫腳 | Google 文件原分頁 2–8（已刪，見 doc-status） |
| ② 比手畫腳 | 一端演動作、另一端猜四選一，速度計分 | 等於 Kahoot 套皮，玩家變表演者 | 流程圖 v3、原型 v3–v5、題庫 gesture-bank、handoff-v1（早期） |
| ③ 答案有後果、三幕加尾聲 | 答對推進距離條，拿掉個人排行 | 只加後果仍是套皮 | 流程圖 v4、原型 v6（暫停） |
| ④ 眾人蓋一天＋猜對岸 | 全場投票蓋對方城市，當地人揭曉落差 | 全場只是投票，且偏離 1v1 | 流程圖 v5 |
| ⑤ 兩城同時作答、同格對撞、落差分岔 | 貼紙從兩側飛到同一格堆疊 | 仍是投票問答，使用者要訪客完成對方的一天 | 流程圖 v6、原型 v7 |
| ⑥ 訪客完成一天（v5 事件卡＋全場貼紙） | 在地人丟事件卡，全場貼荒謬貼紙 | 題庫像智力測驗、事件寫死標準回應、貼紙沒增加趣味 | spec-v5、handoff-v2、流程圖 v7、原型 v8、題庫 visitor-bank-v1 |
| ⑦ 城市規則版、邀請卡版 | 吊橋一格；邀請卡 | 三層沒有融合，試玩前被否決 | proposal-v2/city-rules-v1、visitor-v1 |
| **⑧ 現行：缺一不可的牌＋抵達的一刻** | 四段、兩人牌互看不到、兩邊都放才成格；翻牌後（v6.1）兩人同框演 10 秒、會合＋帶著物件進下一段 | — | spec-v6＋v6.1、handoff-v3＋addendum、流程圖 v8（尚未依 v6.1 更新）、原型 v9／v10（同） |

## 三、各類別逐版說明
### 1. 規格
| 版本 | 一句話 | 狀態 | 位置 |
|---|---|---|---|
| 早期（比手畫腳到眾人蓋一天） | 寫在提案文件第 4、18–20 節，沒有獨立規格檔 | 舊，內文已從 Google 文件刪除 | repo `charades-spec-full-history.md`（歷史） |
| spec-v5 | 事件卡＋全場貼紙，不計分 | 舊，被否決 | repo `00_docs/proposal/archive/spec-v5/` |
| **spec-v6** | 見上表 | **現行** | repo `00_docs/proposal/spec-v6/` |
| **spec-v6.1** | 翻牌後兩人同框演 10 秒、會合＋帶著；取代 v6 的收尾部分 | **現行（補充檔，spec.md 沒改，因受保護）** | repo `…/spec-v6/spec-v6.1.md`；比較圖 `00_docs/proposal/after-flip-v1/` |

### 2. 交接單
| 版本 | 一句話 | 狀態 | 位置 |
|---|---|---|---|
| handoff-v1 | 比手畫腳原型 v5 的交接（內容後來隨玩法改過，各節新舊混在一起，未確認細節） | 舊 | repo `archive/handoff-v1.md` |
| handoff-v2 | spec-v5 事件卡版的交接 | 舊 | repo `archive/handoff-v2.md` |
| handoff-checklist | 比手畫腳分頁的交接清單 | 舊，建議刪（見 archive-candidates.md） | 工作區 `proposal-v2/handoff-checklist.md` |
| **handoff-v3** | spec-v6 版 | **現行** | repo `00_docs/proposal/handoff-v3.md` |
| **handoff-v3-addendum** | 補 spec-v6.1 的差異（同框 10 秒、`met`／`carry_tag`、第 2 層牌欄位） | **現行** | repo `00_docs/proposal/handoff-v3-addendum.md` |

### 3. 流程圖（編號與玩法對應）
| 版本 | 一句話 | 狀態 | 位置 |
|---|---|---|---|
| v1、v2 | 更早的流程圖，只存在 FigJam，內容未確認 | 舊 | FigJam（未確認連結） |
| v3 | 比手畫腳四選一（玩家體驗 9 頁＋資料流＋畫面流） | 舊 | repo `00_docs/flowcharts/` 根目錄、png/ |
| v4 | 答案有後果、三幕加尾聲、距離條 | 舊 | `v4/`、`png4/` |
| v5 | 眾人蓋一天＋猜對岸 | 舊 | `v5/`、`png5/` |
| v6 | 兩城同時作答、同格對撞、落差分岔 | 舊 | `v6/`、`png6/` |
| v7 | 訪客＋事件卡（spec-v5） | 舊，只當畫法範本 | `v7/`、`png7/` |
| **v8** | spec-v6 劇本式 17 頁（含 F1–F4 失敗路徑、3 張模擬圖） | **現行** | `v8/` |
畫法規則：repo `00_docs/flowcharts/method/`。

### 4. 原型（網頁）
| 版本 | 一句話 | 狀態 | 位置 |
|---|---|---|---|
| v1、v2 | 骨架到化身的靜態示範頁（sheet.html），細節未確認 | 舊 | repo `05_prototypes-archive/v1`、`v2` |
| v3 | 比手畫腳：MediaPipe 鏡頭骨架→高雄／阿姆斯特丹化身（live.html） | 舊，鏡頭未實測 | `…/v3` |
| v4 | 錄 5 秒骨架、預錄題庫、大螢幕＋手機選卡 | 舊 | `…/v4` |
| v5 | 拼貼皮膚＋8 題題庫（第一版交付） | 舊 | `…/v5` |
| v6 | 答案有後果＋節奏變化 | 舊，暫停 | `…/v6` |
| v7 | 眾人蓋一天（兩城同時作答、同格對撞、落差分岔），含示意影片 | 舊 | `…/v7` |
| v8 | 訪客＋事件卡（spec-v5），技術底子可沿用 | 舊 | `…/v8` |
| **v9** | spec-v6：四段、接法 B、抵達的一刻、斷線預錄；Chrome 桌機測過 | **現行（repo）** | repo `01_proto-web/` |
| **v10** | v9＋PeerJS 兩地連線、`nettest.html`、控台修正 | **現行（工作區），未進 repo** | 工作區 `gesture-proto/v10/` |
| concept-ab | 方向 A、融合版的示意影片，不是可玩原型 | 舊 | repo `05_prototypes-archive/concept-ab/` |

### 5. 美術
| 版本 | 一句話 | 狀態 | 位置 |
|---|---|---|---|
| avatar-kit v1（collage-style） | spec-v5 時的造型庫：部件、場景、事件圖示、貼紙；程式畫的替身 | 可用但偏醜；事件圖示、貼紙屬舊玩法 | repo `03_collage-render/avatar-kit/` |
| art-v6 | 頭像地標替身 v1–v3、抵達的一刻拼貼化 v1–v2、片段卡外觀 | 舊（被 v8 取代） | repo `00_docs/art-direction/avatar-update-v6/`；工作區 `art-v6/` |
| art-style-v7 | 比較六種風格，選「紙片拼貼」 | 風格結論現行 | repo `00_docs/art-direction/style-eval-v7/` |
| **art-v8 紙雕光影** | 兩層陰影、單一光源、5 層同色系紙的鏡頭拼貼化；人偶與場景程式自畫 | **現行，未進 repo，組員未看過** | 工作區 `art-v8/` |

### 6. 題庫與牌
| 版本 | 一句話 | 狀態 | 位置 |
|---|---|---|---|
| gesture-bank v1 | 比手畫腳 8 題（兩城演法） | 舊 | repo `02_gesture-bank/` |
| visitor-bank-v1 | spec-v5 事件卡，含固定應對 | 舊 | repo `05_prototypes-archive/visitor-bank-v1-event-cards/` |
| **card-bank-skeleton** | v6 的牌：骨架欄位，內容待組員寫 | **現行（只有骨架）** | repo `00_docs/proposal/spec-v6/` |

### 7. 連線與技術
| 版本 | 一句話 | 狀態 | 位置 |
|---|---|---|---|
| 區網伺服器＋BroadcastChannel（原型 v4–v9） | 同場、同瀏覽器分頁同步，不跨城 | 現行的「保底」模式 | `01_proto-web/tools/server.py` |
| **v10 PeerJS＋nettest** | 兩地真連線，三層保底（直連→TURN→預錄） | **現行，真機與跨國未測** | 工作區 `gesture-proto/v10/` |
| 技術查證 | 網路、鏡頭、費用、金鑰 | 現行 | repo `00_docs/research/`；白話版工作區 `tech-explainer/` |

### 8. 其他
| 項目 | 一句話 | 位置 |
|---|---|---|
| concept-v1（概念錨點） | 保留什麼、不採什麼、偏離原企劃書之處 | repo `00_docs/proposal/concept-v1/` |
| identity-v1 | 觀眾怎麼分辨誰是誰；規則待使用者選三件 | 工作區 `proposal-v2/identity-v1/`，**尚未在 repo** |
| 舊示意圖資料夾 | translate-v1／v2、sensing-gif-v1、moment-v1、minimal-v1、visitor-v1、city-rules-v1：各是被否決方向的示意 | repo `00_docs/proposal/archive/` |

## 四、未確認／已知落差
- **流程圖 v8 與原型 v9／v10 還沒依 spec-v6.1 更新**（流程圖 S4/S5、原型的收尾仍是舊的「走去會合」）。
- 原型 v10、美術 v8、ux-review-v1、identity-v1 都還沒進 GitHub（截至 PR #5 合併後的 main）。進 repo 後要更新本表。
- 原型 v1、v2、流程圖 v1、v2 內容未查證，只能照檔名描述。
- handoff-v1 隨玩法被改過，混有多個玩法，內容未逐段確認。
- 本表隨每次打包更新：新增版本時，在「現行版」那張表改版號，舊版移到各類別表。

- **聲音小樣 sound-v1（v3，2026-12-20）**：`01_proto-web/tech/sound-v1/`（試聽頁＋mp3）、`04_tools/sound-v1/`（合成與自審）。試作，待使用者聽過再決定是否採用。
