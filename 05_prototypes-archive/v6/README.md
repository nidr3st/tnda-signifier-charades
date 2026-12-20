# v6：答案有後果＋節奏變化（第一版，暫停中）
依據：提案文件第 18 節、proposal-v2/kahoot-diff-and-pacing.md 第 3、7 節、交接單第 0 節、flowcharts-v3 v4 流程圖。**不覆蓋 v5**（v5 仍是舊玩法）。
狀態：協調者通知玩法方向可能再大改（1v1 訪客／在地人、手勢當操作），**暫停改版**，以下是暫停前完成的部分。

## 跑起來
`python3 v6/tools/server.py 8766`（在 gesture-proto/ 上層），大螢幕開 `/v6/stage.html?bots=14`，手機開 `/v6/play.html`。空白鍵＝下一步，B＝模擬觀眾，A＝自動展示，R＝重置。沒有 server.py 時，同一瀏覽器開兩個分頁也能玩。
## 流程（core/game.js 的 PLAN）
- 一 Q03 Q01 Q07：阿姆斯特丹演、高雄猜四選一；二 Q08 Q06：高雄演，觀眾押「對岸猜得中嗎」（對岸答案暫為預錄，questions.json 的 opp 欄位）；三 Q02 Q04：兩城並排不標城市（中性灰化身），猜哪邊是高雄，揭曉才換上城市造型；尾聲 Q05：雙化身走近合演「乾杯」，手機出結果卡（可存 PNG，本機產生）。
- 每幕開頭 4 秒說明卡；拿掉個人排行與速度加分。答對率×20% 推進距離條，達標門檻 60% 才算「相遇」（可在 game.js 調 THRESH、MAXGAIN）；答對的人貼一片到共同海報。
## 檔案
`render/board_v6.js`（第三幕、尾聲畫面）、`render/skin_collage.js`（v5 皮膚，新增匯出與少量參數）、`render/collage_kit.js`（新增中性灰化身）、`demo/charades_demo_v6.mp4`（95 秒示意影片）、`images/`（自審截圖）。
## 未做／待確認
展演題數與時長、達標門檻與每題前進比例（目前自訂）、第二幕對岸沒真人時的預錄答案是假資料、站隊題與回應手勢卡未做、真人鏡頭與真實手機未實測、題目與荷蘭文仍是 draft-unverified。
