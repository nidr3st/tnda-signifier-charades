# 舊版原型摘要（已整理，只留這一頁）
> 12/21 整理：舊原型的程式與影片已刪除，**全部還在 git 歷史**（整理前的 commit：`2e6d7cc`）。現行原型只有 `../01_proto-web/`（v9），連線頁在 `../01_proto-web/nettest.html`。

| 版本 | 是什麼 | 為什麼不再用 |
|---|---|---|
| v1–v2 | 骨架到化身的靜態示範頁 | 被後面取代 |
| v3 | 比手畫腳＋MediaPipe 骨架（模型檔與 `01_proto-web/vendor/mp` 相同） | 玩法已不採用（與既有遊戲形式太接近） |
| v4–v6 | 比手畫腳、答案有後果（距離條）、三幕加尾聲 | 玩法已不採用 |
| v7 | 兩城同時作答、同格對撞 | 玩法已不採用 |
| v8 | 訪客事件卡＋全場貼紙（spec-v5） | 玩法已不採用，被 spec-v6 取代 |
| v10 | v9 加 PeerJS 兩地連線；其內容已併入 `01_proto-web/`（NETWORK.md、nettest） | 重複，已併入現行 |
| concept-ab、事件卡題庫、示意影片 | 方向 A／融合版示意、舊題庫、各版 demo mp4 | 舊玩法 |

**還原舊檔**：`git show 2e6d7cc:05_prototypes-archive/v8/README.md`，或 `git checkout 2e6d7cc -- 05_prototypes-archive/v8` 取回整個資料夾。各版演變理由見根目錄 `VERSIONS.md` 第二節。
