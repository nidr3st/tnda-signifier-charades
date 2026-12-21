# 已知問題與自我檢查清單
給接手的組員與 AI 工具：先跑檢查，再對照已知問題，最後回報。進度與負責方見 `STATUS.md`。

## 一、自我檢查（都在 repo 根目錄執行）
| 目的 | 指令 | 看什麼 |
|---|---|---|
| 放檔位置 | `python3 04_tools/check_layout.py origin/main` | 新頂層資料夾、素材未登記 ASSETS.md 會提醒 |
| 受保護檔案 | `python3 04_tools/check_protected.py origin/main` | 受保護檔案只能新增，不能修改或刪除 |
| 美術範圍 | `python3 04_tools/check_art_scope.py origin/main --force` | 僅 `art/` 分支需要 |
| 造型庫檔名與透明度 | `python3 04_tools/check_art_assets.py` | 缺檔、檔名、透明底 |
| 授權登記 | 人工對照 `ASSETS.md` | 新增圖音影字型都要有來源、授權、可否公開 |
| 原型能跑 | `python3 01_proto-web/tools/server.py 8790` | 開 `http://localhost:8790/stage.html` 與 `play.html?me=khh`、`me=ams` |
| 連線 | 開 `01_proto-web/nettest.html`、`preflight.html` | 五層診斷第一個 ✘ 就是卡的地方 |

## 二、已知問題與限制
| 項目 | 現況 | 位置 |
|---|---|---|
| 聲音後方定位 | 前、左右可行，後方仍未解；音質持續調整 | `01_proto-web/tech/sound-v1/`、`04_tools/sound-v1/` |
| 跨國與長時間測試 | 未做：跨國實測、30 分鐘掛機 | `00_docs/research/testing.md`、`net-backup/cross-country-test-plan.md` |
| 備援連線帳號 | 未建立或未交接；帳號資訊不放 repo | `00_docs/research/net-backup/accounts-and-setup.md` |
| 備援路徑 | 流程圖 F1–F7 與劇本第 7 節；「判斷不到帶著」尚無流程圖頁 | `00_docs/proposal/script-v1/flow-script-map.md` |
| 流程圖圖片內嵌舊字樣 | 待 v9.3 重出 | `00_docs/STATUS.md` |
| 造型庫 v9 | 2 倍尺寸，錨點需同步放大，尚未接入原型 | `03_collage-render/avatar-kit-v9/` |
| 原型小問題 | 牌內容在公開訊息裡可讀、放牌不能撤回、中午與傍晚只換色調 | `01_proto-web/README.md` 已知缺口 |
| 文件舊稱 | 受保護檔 `handoff-v3.md`、`AGENTS.md` 仍有「失敗路徑」「v9」等舊稱 | 兩者同義；待可編輯時更新 |

## 三、文件優先序
1. `00_docs/proposal/spec-v6/spec.md` 與 `spec-v6.1.md`（有出入以 6.1 為準）。
2. `00_docs/STATUS.md`（已定、未定、進行中）。
3. `00_docs/HANDOFF.md`、`HANDOFF-ART.md`。
4. 舊稱或版本號不同處，以 `VERSIONS.md` 與本檔為準。
