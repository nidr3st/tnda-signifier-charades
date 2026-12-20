# 舊版整理清單（A 類已移到 archive/，B 類永久刪除尚待使用者確認）

> **狀態（12/21）**：A 類舊玩法檔已移到 `00_docs/proposal/archive/` 與 `05_prototypes-archive/`（只移不刪）。B 類「建議刪除」**還沒刪**，等使用者逐項回覆「刪」或「留」。下表仍用原始專案工作區路徑，對照見 AGENTS.md 第 6 節。
> 原則：玩法已被否決的東西，建議「移 archive」而非刪（保留思考紀錄）；只有重複或被完全取代的才建議刪。
> 現行唯一依據：proposal-v2/spec-v6/spec.md、handoff-v3.md、concept-v1/concept-anchor.md、meaning-v1/（1–6 號圖）。

## A. 建議移到 archive（玩法已否決，但有紀錄價值）
| 項目 | 是什麼 | 為什麼 |
|---|---|---|
| proposal-v2/spec-v5/（spec.md、patch-invite.md） | v5 事件卡＋全場貼紙規格、邀請手勢補丁 | 被規格 v6 取代、玩法已否決 |
| proposal-v2/handoff-v1.md、handoff-v2.md | 舊版交接單（比手畫腳 v5 原型；事件卡版） | 被 handoff-v3 取代 |
| proposal-v2/visitor-v1/ | 訪客事件卡版、邀請手勢版示意圖與短影片 | 已否決 |
| proposal-v2/city-rules-v1/ | 城市規則版（吊橋）與符號落差版示意圖、試玩單 | 已否決 |
| proposal-v2/translate-v1/、translate-v2/ | 翻譯版設計、互動模擬影片 | 翻譯版已否決；其中 translate-v2/feasibility-checklist.md 的真機測項仍有用，建議**抽出保留**到 research/ |
| proposal-v2/sensing-gif-v1/ | 方向 A／B／融合版示意 | 融合版已否決 |
| proposal-v2/minimal-v1/ | 極簡猜答版 | 已否決 |
| proposal-v2/moment-v1/ | 「同框的瞬間」短影片 | 與抵達的一刻概念相關，可留作參考；若不再用則 archive |
| proposal-v2/kahoot-diff-and-pacing.md（58 KB） | 與 Kahoot 差異、節奏、第 10–15 節各方案討論 | 全是被否決方案的討論；建議 archive，必要結論已進 gameplay 記錄 |
| proposal-v2/charades-spec.md 第 4、18、19、20、21 節 | 舊玩法各版（文件分頁 10 與 md 同步） | 建議整段移到新分頁「舊版玩法」，不要刪；本次我只在第 21 節加「舊版」標記、新增第 22 節 |
| gesture-proto/v1–v7、v8 | 舊玩法原型 | v8 是事件卡玩法；骨架與網路層、render 分層要留給新版沿用，其餘移 archive（repo 已有 05_prototypes-archive） |
| flowcharts-v3/ 的 v3–v7（drawio、png、index） | 舊玩法流程圖各版 | 流程圖依規格 v6 重畫後再 archive；**重畫前先留著當畫法範本** |
| collage-style/images/ v1–v4 | 美術探索各版圖 | 風格已定（avatar-kit/STYLE.md），可 archive；style-refs 與 refs 兩份重複見 C |
| 文件分頁 2–8（互動概念、互動模式提案、問題點、解決方式、網站文字版流程、裝置流程圖、網站流程圖） | 合作交流版舊內容 | 與現行玩法無關，建議移到「舊版」群組；**不刪**，因為其中「問題點」記載了對原企劃書的質疑 |

## B. 建議刪除（重複或完全被取代）
| 項目 | 理由 |
|---|---|
| proposal-v2/handoff-checklist.md | 內容是「分頁 10 比手畫腳」的交接，已被 handoff-v3 涵蓋 |
| collage-style/refs/（9 張 jpg） | 與 collage-style/avatar-kit/style-refs/ 完全同名同大小，是重複 |
| collage-style/src/（index.html、collage.js、motions.js、scenes.js、shot.sh） | 舊拼貼程式，已被 avatar-kit/src 與 runtime 取代（刪前請美術組員確認沒在用） |
| flowcharts-v3 根目錄的 png4、png5、png6、png7 與 v3-1_player_flow_draft1.png | 各版中間輸出，與各版資料夾內容重複（刪前再確認） |

## C. 建議保留
spec-v6、concept-v1、meaning-v1（1–6 號圖、trial-sheet）、research/、collage-style/avatar-kit/、gesture-bank/（題庫；**注意：比手畫腳題庫是否仍用於新玩法未定**，先保留）、flowchart-method/、audit/、proposal-v1/（整合版原文）、Google 文件分頁 0「總覽」與分頁 9「待確認」。

## D. 我沒把握的（請你決定）
- gesture-bank/ 與 gesture-proto/v5/clips（13 段預錄骨架）：新玩法的預錄可能沿用骨架片段，但題目不再是比手畫腳。
- 文件分頁 10 整個標題仍叫「現行方案：雙城比手畫腳」，與內容不符，建議使用者確認後改名為「現行方案（規格 v6）」。我這次**沒改標題**。
