# Repo 盤點與整理建議（2026-12-21）
> 用途：回答「repo 現在放了多少東西、哪些多餘、哪個才是現行版」。**本文件只是盤點，沒有刪除任何檔案。**
> 現行版索引另見 [VERSIONS.md](../VERSIONS.md)（每個 v 幾是什麼）與 [AGENTS.md](../AGENTS.md)。一頁圖：`overview-images/repo-inventory.png`。

## 1. 總量（main，commit 2e6d7cc）
- 檔案本體 160 MB、1,316 檔；GitHub 顯示整個 repo（含 .git 歷史）約 106 MB。
- 歷史只比現在多約 5 MB：git 對內容完全相同的檔只存一份，所以「重複檔」主要多佔的是**複製下來的工作資料夾**（約 34 MB、502 個重複檔），不是 .git。
- 副檔名：png 773 檔 97 MB、wasm 2 檔 28 MB、mp4 9 檔 14 MB、task 2 檔 12 MB，其餘（js、json、svg、html、drawio）合計不到 7 MB。
- 結論：106 MB 遠低於 GitHub 建議的 1 GB，**容量不是問題，難辨識才是**。

## 2. 各頂層資料夾
| 資料夾 | 容量 | 檔數 | 性質 |
|---|---|---|---|
| 00_docs | 69.7 MB | 467 | 文件；其中 flowcharts/archive 28.4 MB、proposal/archive 13.3 MB 是舊版 |
| 05_prototypes-archive | 56.8 MB | 519 | 舊原型，全是封存 |
| 01_proto-web | 27.6 MB | 170 | 現行原型 v9（vendor 20 MB 是辨識模型） |
| 03_collage-render | 5.4 MB | 129 | 造型庫 |
| 02_gesture-bank | 0.6 MB | 16 | 舊玩法題庫 |
| 04_tools、根目錄檔 | < 0.1 MB | — | — |

## 3. 最大的檔案
13.5 MB `vision_wasm_internal.wasm`（兩份）、5.6 MB `pose_lite.task`（兩份）、4.2 MB 流程圖 v8 `cam_raw.png`、3.2 MB 原型 v8 影片、2.0 MB 概念影片兩支、2.0 MB 原型 v6 影片。

## 4. 各 PR（#1–#19 全部已合併；檔案數＝GitHub 回報，MB＝這些檔現在的大小，為估計）
| PR | 檔數（新增／修改／移除／改名） | 約 MB | 內容 |
|---|---|---|---|
| #1 | 35（32/3/0/0） | 現已搬走 | 流程圖 v8 |
| #2 | 216（194/12/0/10） | 33.3 | 原型 v9，舊 v8 移 archive |
| #3 | 39（1/6/32/0） | 0 | 授權清理，移出 32 檔 |
| #4 | 73（35/6/32/0） | 2.5 | 美術風格評估、造型庫 |
| #13 | 282（66/4/0/212） | 40.9 | 流程圖 v9.1，舊版搬 archive（多為改名，不是新增） |
| #16 | 180（168/10/0/2） | 7.6 | 原型 v11 相關 |
| 其餘 | 各 ≤ 10 檔 | 各 < 1 | 文件、連線、範本 |
PR 的「新增容量」若算進改名，會重複計入；實際 repo 總量以第 1 節為準。

## 5. 多餘與難辨識
**重複（完全相同內容）**：`05_prototypes-archive/v3/mp` 與 `01_proto-web/vendor/mp` 20.1 MB；`v10` 與現行原型／造型庫的圖與 assets 約 12 MB；各版 demo 的 core/clips/render 檔，各約 1 MB 以下。
**舊玩法影片**：v5、v6、v7、v8、concept-ab 兩支、translate-v2 兩支，約 12 MB。
**舊流程圖**：archive 的 v3–v6 png 目錄與 html/drawio 約 8 MB。
**暫存檔**（.DS_Store、log、pyc）：未發現。**授權不明檔**：main 已清（見 ASSETS.md）；`cam_raw.png` 是自製拼貼，無疑慮。
**難辨識**：(1) 版本號各算各的，已有 VERSIONS.md，但 README 先前沒有直接連到「哪個是現行」；(2) 工作區有但 repo 沒有：原型 v10／v11 的連線頁、avatar-kit-v8、ux-review-v1（VERSIONS.md 已註明）；(3) 05_prototypes-archive 內 v 資料夾沒有逐一說明；(4) 中文檔名沿用，不影響功能。

## 6. 建議（永久刪除的部分只列出，等擁有者確認）
| 動作 | 項目 | 省下 |
|---|---|---|
| 保留 | spec-v6／v6.1、handoff-v3、流程圖 v9.1、原型 v9、造型庫、ASSETS.md | — |
| 已在 archive，不動 | 舊玩法文件、v1–v8 原型、舊題庫（當思考紀錄） | — |
| **建議永久刪除（待確認）** | ① `05_prototypes-archive/v3/mp`（與 vendor 相同，v3 的 live.html 改指向 vendor 即可）約 20 MB ② `05_prototypes-archive/v10` 的重複 images/assets 約 7 MB（保留 NETWORK.md、README）③ v5/v6/v7/concept-ab 舊 demo 影片約 8 MB（留 v8）④ 流程圖 archive v3–v6 的 png 目錄約 8 MB | 最多約 43 MB |
| 注意 | 受保護路徑（05_prototypes-archive、proposal/archive）依 AGENTS.md 只有擁有者能刪。刪除只縮小「現在的檔案」，**.git 歷史不會變小**，除非另做歷史重寫（需暫時關閉 main 保護，風險高，不建議，因為 .git 才 106 MB） | — |
