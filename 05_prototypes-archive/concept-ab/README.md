# concept-ab：方向 A 與融合版（A 演動作＋B 對方挑道具）模擬影片
規格：`../../proposal-v2/sensing-gif-v1/directions.md`（第 3 節方向 A、第 8 節融合版）。全部是示意動畫，動作、道具、百分比都是假設，感測未實測。
- `demo/concept_A_身體演出變拼貼GIF.mp4`（38 秒）：一回合＋一局結果
- `demo/concept_融合版_A演動作加B對方挑道具.mp4`（41 秒）：一回合（約 29 秒）＋一局結果
- 頁面：`directionA.html`、`directionF.html`，畫面只由時間 t 決定（`window.draw(t)`）。跑法：在此資料夾 `python3 -m http.server 8768`，用 `demo/render_frames.js` 逐格輸出再用 ffmpeg 合成。
- 動作用 13 段骨架片段＋現有拼貼素材；不動 v7。
## 已知
- 1 秒左右的轉場（相機視窗變貼紙）兩張貼紙會短暫交疊。
- 道具候選以「同動作換不同道具」的小貼紙示意，沒有專屬道具素材（只用現有 9 種道具）。
- 觀眾投票與玩家手游標都是假動作；MediaPipe Hands 未測。
