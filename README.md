# SIGNIFIER City to City（高雄 × 阿姆斯特丹）
> repo 唯一入口。給組員與接手的 AI 工具。最後更新：2026-12-21。

## 專案是什麼
雙城互動網站，1v1 遠端：高雄與阿姆斯特丹各一位組員，訪客用虛擬化身完成對方城市的一天（一天四段；每段放一張牌、同框演 10 秒、定格貼海報；一天結束後解鎖「抵達的一刻」；換邊；輸出兩張海報）。不評比、不計分。視覺走紙片拼貼。
團隊 TERMINAL 5：PM 范佐羽、企劃 趙承恩、程式 廖禹涵、美術 蘇宥綺；合作企業：超維度。
展演：2027-01-13 壓力測試、2027-01-14 評圖；當天有組員在阿姆斯特丹遠端連線。形式為示意網站加預錄備案。

## 給接手 agent 的開工提示詞（整段複製貼上給你的 Claude）
```
你是這個 repo（SIGNIFIER City to City）的接手 agent。請依序做：
1. 讀 README.md 的「實行流程」第 1 步所列檔案（HANDOFF、STATUS、spec-v6 與 v6.1、script-v1、流程圖 v9-2、AGENTS），讀完用五句話回報：專案是什麼、現行玩法、已定與未定、我的角色該先做什麼、有哪些不能動。
2. 執行 README 第 2 步啟動原型，第 3 步跑自我檢查，回報結果。
3. 我的角色是【美術／程式／聲音／文件，擇一】。起手：
   - 美術：讀 00_docs/HANDOFF-ART.md 與 00_docs/art-direction/ART-FILE-MAP.md，從 art/主題 分支開始，只改可改範圍，先截改前圖。
   - 程式：讀 01_proto-web/README.md 與 NETWORK.md，開 nettest.html，對照 STATUS 的連線與跨國測試待辦。
   - 聲音：讀 01_proto-web/tech/sound-v1/ 與 04_tools/sound-v1/，聽待聽項，處理後方定位。
   - 文件：讀 00_docs/FILING-RULES.md 與 00_docs/flowcharts/method/，從流程圖 v9.3 與補頁待辦開始。
4. 動手前先列出你打算改的檔案與理由；待定項與受保護檔案先問我。每個 PR 只做一件事，登記 ASSETS.md，文字用中性措辭與「備援路徑」。不要把任何金鑰、帳號、密碼、個資寫進 repo。
```

## 實行流程（照順序做）

### 1. 讀（依序，約 30 分鐘）
| 順序 | 檔案 | 讀完要知道 |
|---|---|---|
| 1 | `00_docs/HANDOFF.md` | 做了什麼、玩法、必須保留的條件、誰管什麼、專案期望 |
| 2 | `00_docs/STATUS.md` | 已定、未定、進行中的事項與負責方；已知問題與自我檢查 |
| 3 | `00_docs/proposal/spec-v6/spec.md`、`00_docs/proposal/spec-v6/spec-v6.1.md` | 規格；兩者有出入以 spec-v6.1 為準 |
| 4 | `00_docs/proposal/script-v1/script.md` | 一天四段怎麼演、備援路徑 |
| 5 | `00_docs/flowcharts/v9-2/index.html`、`00_docs/proposal/script-v1/flow-script-map.md`、`fallback-table.md`（備援頁 F1–F8 對照） | 流程圖，以及它與劇本的逐頁對照 |
| 6 | `AGENTS.md` | 協作規則、授權規則、保護範圍 |
| 7 | 依角色（見第 4 步）的文件 | 自己的範圍 |
需要時再查：`00_docs/OVERVIEW-tech-and-flow.md`（技術總覽）、`00_docs/research/`（連線、手機、AR/3D 評估）、`VERSIONS.md`（哪個版本是現行）、`00_docs/README.md`（00_docs 主題索引）。

### 2. 啟動
在 repo 根目錄：`python3 01_proto-web/tools/server.py 8790`（只需 Python 3 標準庫）。
- 大螢幕 `http://localhost:8790/stage.html`；手機 `play.html?me=khh`（高雄）、`play.html?me=ams`（阿姆斯特丹）；主持控台 `host.html`；造型 `costume.html`；連線測試 `nettest.html`。
- 沒有伺服器時：在 `01_proto-web/` 執行 `python3 -m http.server 8791`，同一瀏覽器開多個分頁。
- 手機開鏡頭需要 https 或 localhost。

### 3. 自我檢查（改完、開 PR 前）
檢查腳本以 `origin/main` 為比較基準；若只 clone 了單一分支，先執行 `git fetch origin main`。
| 目的 | 指令 |
|---|---|
| 放檔位置 | `python3 04_tools/check_layout.py origin/main` |
| 受保護檔案 | `python3 04_tools/check_protected.py origin/main` |
| 美術範圍與造型庫（`art/` 分支） | `python3 04_tools/check_art_scope.py origin/main --force`、`python3 04_tools/check_art_assets.py` |
| 授權 | 新增圖、音、影、字型一律登記 `ASSETS.md` |

### 4. 依角色的起手任務與可改範圍
| 角色 | 先讀 | 起手任務 | 可改範圍 |
|---|---|---|---|
| 美術 | `00_docs/HANDOFF-ART.md`（含改完怎麼測）、`00_docs/art-direction/ART-FILE-MAP.md`、`00_docs/research/photo-to-model/`（照片重建流程，腳本在 `04_tools/photo-to-model/`） | 跑原型，截 `stage.html` 與兩支 `play.html` 的改前圖（存自己的分支外，PR 時附）；選一個場景（建議阿姆斯特丹運河橋，已有第一版成果）試做「2.5D 切層與 3D 接合」，成果放 `00_docs/art-direction/`，並登記 `ASSETS.md` | `01_proto-web/assets/`、`css/ui.css`、四支 `render/`（skin_collage、collage_kit、scene、doll）、`images/`、`03_collage-render/`、`00_docs/art-direction/`、`ASSETS.md` |
| 程式 | `01_proto-web/README.md`（以「v11 變更」一節為準）、`01_proto-web/NETWORK.md` | 跑 `nettest.html`（沒有備援帳號時，直連診斷仍可做；中繼測試需維護者提供帳號）；對照 STATUS 的連線與跨國測試待辦 | `01_proto-web/`、`04_tools/`、`00_docs/research/` |
| 聲音 | `01_proto-web/tech/sound-v1/`、`04_tools/sound-v1/` | 聽測待聽項；處理後方定位 | `01_proto-web/tech/sound-v1/`、`04_tools/sound-v1/` |
| 文件、流程圖 | `00_docs/FILING-RULES.md`、`00_docs/flowcharts/method/` | 流程圖 v9.3 重出、補「判斷不到帶著」頁 | `00_docs/flowcharts/`（新增版本）、`00_docs/research/` |
| 牌內容（組員） | `00_docs/proposal/card-draft-v1/`、`script-v1/card-bank-guidelines.md` | 改寫牌草稿 | 只改 `01_proto-web/data/content.json` 的內容 |

### 5. 分支與 PR
- 不直接推 `main`，不強制推送。從 `main` 開分支：美術用 `art/主題`，其他用 `名字/主題`。
- 一個 PR 做一件事；說明寫「改了什麼、為什麼、有沒有動到待定項」，用 PR 範本（美術在網址後加 `?template=art.md`）。
- 受保護檔案只能新增，不能修改或刪除；要改請在 PR 留言說明，由維護者 `@nidr3st` 處理。刪舊檔只走 PR，說明理由。
- 文字一律用中性協作措辭；用「備援路徑」，不用「失敗路徑」。

### 6. 不確定時
- 已定或未定：看 `00_docs/STATUS.md`；待定項動手前先問維護者（廖禹涵）。
- 哪個版本是現行：`VERSIONS.md`。新檔放哪：`00_docs/FILING-RULES.md`。
- 規格與文件有出入：以 spec-v6.1 為準，並在 PR 說明回報出入處。

## 資料夾
| 資料夾 | 內容 |
|---|---|
| `00_docs/proposal/` | 規格 spec-v6／v6.1、劇本 script-v1、交接單 handoff-v3、牌草稿 |
| `00_docs/flowcharts/` | v9-2 現行流程圖（22 頁，WebP）；method/ 畫法 |
| `00_docs/art-direction/` | 風格評估、美術 v8、時差視覺、字型、美術檔案對照表 |
| `00_docs/research/` | 連線與額度、手機能力、AR/3D、照片重建、UX 審查 |
| `00_docs/data-sources/`、`overview-images/` | 資料來源；一頁圖總覽 |
| `01_proto-web/` | 網頁原型 v11（埠 8790），含連線測試頁與聲音小樣 |
| `03_collage-render/` | 造型庫 avatar-kit（現用）、v8、v9 |
| `04_tools/` | 檢查腳本、照片重建、聲音、概覽圖產生 |
| `05_prototypes-archive/` | 舊原型摘要（原檔已刪，可從 git 歷史還原，commit `2e6d7cc`） |

## 圖片與素材授權
repo 是公開的。所有圖片、字型、影片、程式庫都登記在 `ASSETS.md`；來源或授權不明的不得放入，參考圖只記網址不放圖檔。細節見 `AGENTS.md` 第 9 節。

## 網站網址
- 現在這一版（照片背景）：https://nidr3st.github.io/tnda-signifier-charades/01_proto-web/stage.html
- 初版（紙雕背景）：同一個網址後面加 `?bg=paper`
- 手機：`play.html?me=khh`（高雄）、`play.html?me=ams`（阿姆斯特丹）；連線方式與限制見 `00_docs/HANDOFF.md` 的 5.7 節。

## 名詞白話對照
| 名詞 | 白話 |
|---|---|
| 在線回報（程式裡叫 hb） | 每支手機每秒告訴大螢幕一次「我還在」。連續約 4 秒沒收到，就判定那支手機暫時離線 |
| PeerJS | 免費的牽線服務，只幫兩支手機找到彼此，找到後就退場，不經手遊戲資料 |
| WebRTC 直連 | 兩支手機之間直接傳資料，不經過伺服器，沒有流量額度 |
| NAT | 家用或手機網路的「大樓總機」，外面的人不能直接撥進來，所以有時直連打不通 |
| STUN | 免費的小服務，幫手機問出自己在大樓外面的位址 |
| TURN | 直連打不通時的中繼站，資料先送到它再轉給對方；這是唯一有流量額度的一環 |
| 預錄 | 事先錄好的畫面，對方離線時暫時代播，畫面會標「預錄」 |
