# 現況盤點（12/20，唯讀，未改任何文件或 GitHub）

## 1. 各版互動模式
| 版本 | 一句話 | 狀態 |
|---|---|---|
| 事件卡版（spec-v5） | 訪客化身走對方城市一格，在地人丟事件卡，全場手機貼紙亂入，3 回合一天，無評比 | 12/20 曾採用；使用者後來批評像干擾、無目的。文件、流程圖 v7、原型 v8、GitHub 全停在這版 |
| 邀請卡版（patch-invite） | 在地人手勢邀請＋在地物件，貼紙分城市來源 | 已否決（三層沒融合、像智力測驗） |
| 城市規則版（吊橋一格） | 在地人用手勢操作城市，只寫可查證事實 | 已演變：貼紙拿掉；使用者再批評無關主軸，改「符號落差版」；又被批評看不出跟「完成對方一天」的關聯 |
| 兩邊化身到場＋拼貼真實照片＋只傳骨架 | 兩邊都看到對方化身疊在自己城市的拼貼照片，只傳骨架數值，斷線用預錄 | 尚未採用，使用者選「還想討論」，未畫圖 |
結論：目前沒有定案的互動模式。最後明確選的是 B 虛擬化身（v5 方向），但內容空泛，正在找替代。

## 2. 文件各自停在哪
| 文件 | 位置 | 停在 | 是否過時 |
|---|---|---|---|
| 提案文件（Google 文件） | 分頁 10 第 21 節為 v5；4、18、19、20 節標舊版 | v5 事件卡版 | 過時（未含城市規則、符號落差、兩邊到場） |
| spec.md | proposal-v2/spec-v5/ | v5，12/20 07:32 | 過時；使用者要求試玩前不動 |
| patch-invite.md | 同上 | 邀請版草稿，未併入 | 已否決，可標廢 |
| handoff-v2.md | proposal-v2/ | v5 | 過時 |
| 流程圖 v7 | flowcharts-v3/v7* | v5 事件卡版 | 過時 |
| 原型 v8 | gesture-proto/v8/ | v5，可跑 | 過時，但骨架網路、預錄、渲染可沿用 |
| 題庫 visitor-bank-v1 | gesture-bank/visitor-bank-v1/ | 48 張事件卡，每張帶固定應對（response） | 過時且使用者已否決寫法；只在工作區，GitHub 沒有 |
| 造型庫 avatar-kit＋STYLE.md | collage-style/avatar-kit/ | 美術 v1 | 大致可用（化身、場景分層與玩法無關）；頭是地標替身未定 |
| city-rules-v1 試玩單與示意圖 | proposal-v2/city-rules-v1/ | 吊橋一格與符號落差版 | 試玩單未實測；只在工作區，GitHub 沒有 |
| AGENTS.md、README | GitHub | 寫「現行玩法＝v5 訪客事件卡」 | 過時 |

## 3. GitHub（nidr3st/tnda-signifier-charades）
- 最新 commit：324c245（12/20 08:10 UTC），共 4 個 commit，788 個檔案。
- 內容＝v5：spec-v5/spec.md、handoff-v2、流程圖 v1–v7、原型 v8、avatar-kit、舊版原型 archive。
- 與工作區比對：spec.md、handoff-v2.md 內容一致；原型 v8 只差路徑改寫，無實質落差。
- 工作區有而 GitHub 沒有：patch-invite.md、city-rules-v1（試玩單、示意圖）、visitor-bank-v1 題庫、minimal-v1／sensing-gif-v1／translate／story-card-ref 的部分新圖（kahoot-diff 已在）。
- 最大落差：AGENTS.md 第 1 節會讓組員的 agent 照 v5 事件卡做，但使用者已不想要這個玩法。

## 4. 建議
1. 現在（只改 2 行，可隨時還原）：README 與 AGENTS.md 最上面加「此版本（v5）已非最新方向，互動模式討論中，勿照此開工」。
2. 暫不做：spec、handoff、流程圖、原型、題庫都等互動模式定案再一次更新，避免推兩次。
3. 定案後一次推：新 spec、handoff、流程圖、原型，舊的移 archive；把 city-rules 試玩紀錄與否決理由放進 00_docs/proposal/archive，避免組員重提已否決的點。
4. 先決定的事：互動模式（是否畫「兩邊到場」一格）、組員試玩吊橋的回報、計分與手勢卡角色要問組員。
