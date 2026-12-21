# 版本對照表｜每個 v 幾是做什麼的
> 最後更新：2026-12-21（12/21 整理後精簡版）。**不同東西的 v 幾是各算各的**（流程圖 v9.2、原型 v9／v10、規格 v6.1 對應同一個玩法，但編號不相等）。
> 位置：**repo**＝GitHub 路徑；**工作區**＝專案共用資料夾 `/mnt/project-files/`（尚未進 repo 的會註明）。舊版檔案已在 12/21 整理時刪除，只留 git 歷史（整理前 commit `2e6d7cc`），還原方式見 `05_prototypes-archive/README.md`。

## 一、現行版
| 類別 | 現行版 | 一句話 | 位置 |
|---|---|---|---|
| 規格 | **spec-v6＋v6.1** | 1v1 訪客完成對方城市的一天，缺一不可的牌，不評比；v6.1＝翻牌後兩人同框演 10 秒、會合＋帶著（有出入以 v6.1 為準） | repo `00_docs/proposal/spec-v6/` |
| 交接單 | **handoff-v3＋addendum** | 先做什麼、怎麼驗收、失敗怎麼辦；addendum 補 v6.1 與連線 | repo `00_docs/proposal/handoff-v3.md`、`handoff-v3-addendum.md` |
| 劇本 | **script-v1** | 一天四段怎麼演、牌守則 | repo `00_docs/proposal/script-v1/` |
| 流程圖 | **v9.2**（手指拖曳＋伸手遞接；v9.1 已被取代並刪除） | 劇本式 22 頁＋簡易 3 張，含備援路徑 | repo `00_docs/flowcharts/v9-2/` |
| 原型 | **v11**（PR #16 已進 repo；v9＝spec-v6 雙城一天、v10＝加 PeerJS 兩地連線，v11＝依 UX 審查改介面與段落順序） | 真手機、真鏡頭、跨國連線都沒測 | repo `01_proto-web/` |
| 造型庫 | **avatar-kit v1**（原型現用）；v8、v9 紙雕光影候選已在 repo | v1＝程式畫的初稿 | repo `03_collage-render/avatar-kit/`、`avatar-kit-v8/`、`avatar-kit-v9/` |
| 美術方向 | **紙片拼貼**（art-style-v7 選定；v8 把質感做精） | 風格結論現行 | repo `00_docs/art-direction/style-eval-v7/` |
| 牌 | **card-bank-skeleton＋tree** | 只有骨架，內容待組員寫 | repo `00_docs/proposal/spec-v6/` |
| 連線 | **PeerJS＋nettest**（直連→TURN→預錄） | 真機與跨國未測 | repo `01_proto-web/NETWORK.md`、`00_docs/research/` |
| 示意圖 | **meaning-v1 的 1–6 號** | 6 號＝抵達的一刻 | repo `00_docs/proposal/meaning-v1/` |
| UX 審查／identity-v1／聲音 | ux-review-v1、identity-v1、sound-v1 | 審查清單、身分辨識規則（待選）、聲音小樣 | ux-review-v1、sound-v1 已進 repo（`00_docs/research/ux-review-v1/`、`01_proto-web/tech/sound-v1/`）；identity-v1 仍在工作區 |

## 二、玩法方向時間線（舊版都屬這條線；對應檔案已刪）
| # | 玩法 | 為什麼被取代 |
|---|---|---|
| ① | 合作交流（符號卡傳話） | 改方向為比手畫腳 |
| ② | 比手畫腳（一端演、另一端猜四選一） | 與既有問答遊戲形式太接近，玩家變成表演者（流程圖 v3、原型 v3–v5） |
| ③ | 答案有後果、三幕加尾聲 | 只加後果仍與問答遊戲形式接近（流程圖 v4、原型 v6） |
| ④ | 眾人蓋一天＋猜對岸 | 全場只是投票，偏離 1v1（流程圖 v5） |
| ⑤ | 兩城同時作答、同格對撞 | 仍是投票問答（流程圖 v6、原型 v7） |
| ⑥ | 訪客事件卡＋全場貼紙（spec-v5） | 題庫像智力測驗、事件寫死標準回應（流程圖 v7、原型 v8） |
| ⑦ | 城市規則版、邀請卡版、翻譯版、極簡猜答等 | 三層沒融合，試玩前改採其他方向 |
| **⑧** | **現行：缺一不可的牌＋抵達的一刻**，v6.1 翻牌後同框演 10 秒 | — |

## 三、已知落差
- 流程圖 v9.2 之後玩法串仍在調整（人偶靠近操作、時差主視覺）；identity-v1 還沒進 GitHub（其餘已進），進 repo 後更新本表。
- 本表隨每次打包更新：新增版本時改「現行版」表，舊版只在第二節留一行理由，檔案不留。
- **聲音小樣 sound-v1（v4，2026-12-20）**：`01_proto-web/tech/sound-v1/`（試聽頁＋mp3）、`04_tools/sound-v1/`（合成與自審）。試作，待使用者聽過再決定是否採用。
