# README｜SIGNIFIER City to City（高雄 × 阿姆斯特丹）

> 用途：雙城互動作品的 repo 簡介與資料夾說明
> 最後更新：2026-12-21

## 1. 簡介
團隊 TERMINAL 5：PM 范佐羽、企劃 趙承恩、程式 廖禹涵、美術 蘇宥綺；合作企業：超維度。

現行玩法（規格 v6，未試玩）：1v1，訪客用虛擬化身完成對方城市的一天；每段時段補一格，一天完成後解鎖「抵達的一刻」（對岸即時鏡頭拼貼化）；換邊；輸出兩張城市一天海報；不評比。視覺走拼貼。
展演日期：2027-01-13 壓力測試、2027-01-14 評圖；當天有組員在阿姆斯特丹遠端連線。展演形式：示意網站加預錄備案（連線不穩時改用預錄）。

**給 AI 工具與接手組員：先讀 AGENTS.md，再讀 [技術與流程總覽](00_docs/OVERVIEW-tech-and-flow.md)（用了哪些技術、為什麼、現行流程、檔案地圖、待辦；附一頁圖）。** 版本號太多時看 [VERSIONS.md](VERSIONS.md)（每個 v 幾是做什麼、哪個是現行）。**新增檔案前先看 [放檔規則](00_docs/FILING-RULES.md)；接手先讀 [交接總說明](00_docs/HANDOFF.md)，美術再看 [美術接手說明](00_docs/HANDOFF-ART.md)**。

## 現行版一覽（只看這張；完整版本史見 VERSIONS.md）
| 項目 | 現行版 | 位置 |
|---|---|---|
| 規格 | spec-v6＋v6.1 | `00_docs/proposal/spec-v6/` |
| 交接單 | handoff-v3＋addendum | `00_docs/proposal/handoff-v3.md` |
| 劇本 | script-v1（一天四段） | `00_docs/proposal/script-v1/` |
| 流程圖 | v9.2 | `00_docs/flowcharts/v9-2/index.html` |
| 網頁原型 | v11（含連線測試頁） | `01_proto-web/` |
| 美術 | 紙片拼貼；造型庫 avatar-kit | `03_collage-render/avatar-kit/STYLE.md` |
| 連線與額度 | PeerJS＋TURN 備援 | `00_docs/research/network-quota.md` |
| 舊東西 | 已刪或只留摘要，可從 git 歷史（commit 2e6d7cc）還原 | `05_prototypes-archive/README.md` |

## 2. 資料夾
| 資料夾 | 內容 |
|---|---|
| 00_docs/OVERVIEW-tech-and-flow.md | **技術與流程總覽**（接手第一份讀；一頁圖在 overview-images/） |
| 00_docs/proposal/ | 現行：spec-v6、handoff-v3、concept-v1、meaning-v1（示意圖）、archive-candidates.md（整理結果）；舊版只留 archive/ 內少數文字紀錄，其餘在 git 歷史 |
| 00_docs/research/ | 技術查證（網路、鏡頭、費用）、真機測項 |
| 00_docs/flowcharts/ | v9-2 流程圖（現行）；method/ 畫法（v3–v8 舊版已刪，見 git 歷史） |
| 00_docs/data-sources/、art-direction/ | 資料來源；美術方向與參考圖 |
| 01_proto-web/ | 網頁原型 v11（依 spec-v6／v6.1；埠 8790；另有連線測試頁） |
| 03_collage-render/ | 拼貼渲染程式與造型庫 avatar-kit/ |
| 04_tools/ | 輔助腳本：檢查（`check_*.py`）、照片重建（`photo-to-model/`）、聲音（`sound-v1/`）、概覽圖產生等 |
| 05_prototypes-archive/ | 只剩一頁摘要 README（舊原型已刪，可從 git 歷史還原） |

## 3. 執行方式
在 repo 根目錄 `python3 01_proto-web/tools/server.py 8790`，細節見 AGENTS.md 第 5 節。

## 4. 圖片與素材授權
repo 是公開的。所有圖片、字型、影片、程式庫都登記在 `ASSETS.md`；來源或授權不明的不得放入，參考圖只記網址不放圖檔。規則細節見 AGENTS.md 第 9 節。

