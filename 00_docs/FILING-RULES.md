# 放檔規則（新檔放哪、叫什麼、要更新什麼索引）
> 目的：repo 一直保持有條理。人與 AI agent 開 PR 前都先看這一頁。最後更新：2026-12-21。
> 自檢：`python3 04_tools/check_layout.py origin/main`（檢查放檔位置，不用懂技術，跑完看 ✗ 與 ⚠ 即可）。

## 1. 最終架構（A、B、C 三個整理 PR 合併後）
```
README.md        入口：簡介＋現行版一覽表＋資料夾說明
AGENTS.md        給 AI 與組員的接手規則（受保護，只有擁有者改）
VERSIONS.md      每個 v 幾是什麼＋玩法時間線（改現行版時更新）
ASSETS.md        所有圖／音／影片／字型／程式庫的來源與授權登記
00_docs/         文件
  README.md        目錄（想知道什麼→去哪）      OVERVIEW-tech-and-flow.md  導讀
  proposal/        規格 spec-v6、交接單、劇本 script-v1、概念、示意圖、翻牌後方案
  research/        技術查證、連線額度、測試手冊（README.md 是索引）
  flowcharts/      v9-1（現行）、method/（畫法）
  art-direction/   風格評估、素材來源建議
  data-sources/    資料來源與真假標註
  overview-images/ 導讀用的圖
01_proto-web/    現行網頁原型（可直接開的頁面、程式、組員要試的東西）
03_collage-render/ 造型庫與拼貼渲染（avatar-kit）
04_tools/        腳本與檢查工具（不是給人玩的）
05_prototypes-archive/ 只剩 1 頁摘要；舊版用 git 歷史還原，不再放新檔
.github/         CI、PR 範本、CODEOWNERS（受保護）
```
（編號 02 已空出，不補號，避免連結亂掉。）

## 2. 每種東西放哪
| 要放的東西 | 放這裡 | 同時更新 |
|---|---|---|
| 規格、交接單、劇本、概念、示意圖 | `00_docs/proposal/`（用子資料夾＋版本，如 `script-v2/`） | `00_docs/README.md`、`VERSIONS.md` 現行表 |
| 技術查證、連線、測試、費用報告 | `00_docs/research/`（多檔的主題開子資料夾，如 `net-backup/`） | `00_docs/research/README.md` |
| 流程圖新版 | `00_docs/flowcharts/v9-2/` 等，**同時只留一個現行版**；舊的直接刪（git 還原） | `VERSIONS.md`、`00_docs/README.md` |
| 美術風格評估、素材來源建議 | `00_docs/art-direction/` | `00_docs/README.md` |
| 可以開來玩／測的網頁、遊戲程式 | `01_proto-web/`（測試用的小頁放 `01_proto-web/tech/<名稱>/`，並在 `01_proto-web/README.md` 加一行） | `01_proto-web/README.md`、`VERSIONS.md` |
| 造型庫部件、場景、拼貼渲染 | `03_collage-render/` | `03_collage-render/avatar-kit/README.md` |
| 產生圖／音檔的腳本、壓力測試、檢查工具 | `04_tools/<名稱>/` | `04_tools` 內該資料夾的 README |
| 圖、音檔、影片、字型、程式庫 | 跟著用它的資料夾放 | **一定要在 `ASSETS.md` 加一列（來源、授權）** |
| 舊版、已不採用的東西 | **不放**。刪掉即可，歷史在 git；想留理由，只在 `VERSIONS.md` 時間線寫一行 | `VERSIONS.md` |

## 3. 命名規則
- 資料夾：英文小寫＋連字號＋版本，如 `sound-v1`、`net-backup`、`script-v1`。不用空格。
- 文件檔：英文小寫連字號為主（`network-quota.md`）；既有中文檔名不用改。示意圖可用「編號-中文主題.png」。
- 版本號各算各的，**只在資料夾名或檔名裡出現一次**，不要 `final`、`new`、`copy`、`最終版`。
- 一個資料夾要有一個 README.md（一句話說明＋裡面每個檔是什麼），資料夾裡超過 5 個檔就一定要有。

## 4. 現行與舊版怎麼分
- **不再建 archive 資料夾。** 新版做好、合併後，舊版在同一個 PR 刪除；要找回用 `git checkout <commit> -- 路徑`。
- 整理前的完整舊檔在 commit `2e6d7cc`。
- 現行版是哪個，只看兩處：根目錄 README「現行版一覽」與 `VERSIONS.md`。換現行版時兩處都要改。

## 5. 開 PR 前自己檢查（也是 PR 範本該有的提醒）
1. 新檔放在上表對的資料夾，沒有新增頂層資料夾。
2. 該更新的索引更新了（README／VERSIONS／research README）。
3. 新增的圖、音、影片、字型、程式庫都登記在 `ASSETS.md`，來源不明的不放。
4. 沒有重複的檔案（例如把 `01_proto-web` 裡的檔又複製一份到別處）。
5. 跑 `python3 04_tools/check_layout.py origin/main` 與 `python3 04_tools/check_protected.py origin/main`。
6. 措辭自查：文件、PR 說明、程式註解與檢查訊息用中性、協作的說法，寫事實、範圍與流程；個人偏好、情緒或內部顧慮放在不對外分享的專案筆記，repo 只留結論與依據（PR 範本第 9 節有勾選項）。

## 6. 建議（需要擁有者同意才生效，因為 `.github/` 受保護）
- `.github/workflows/check.yml` 加一個步驟：`python3 04_tools/check_layout.py "origin/${{ github.base_ref }}"`。
- `.github/pull_request_template.md` 加一個區塊「放檔檢查」，列上面第 5 節的五項核取方塊。
- `AGENTS.md` 第 8 節加一句「新檔位置依 `00_docs/FILING-RULES.md`」。
