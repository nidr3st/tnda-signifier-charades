# 美術接手說明（一頁版）：只改美術，不動玩法
> 給接手的美術組員與他的 AI 工具。**你只負責「看起來怎樣」，玩法、流程、連線、牌與任務文字都已定，不要動。** 最後更新：2026-12-21。
> 使用者要自己測的清單在 [OWNER-TEST-CHECKLIST.md](OWNER-TEST-CHECKLIST.md)。一頁 PNG 總覽：`overview-images/handoff-art.png`。

## 1. 一眼看懂：能動／不能動
| 能動（美術可動區） | 不能動（鎖定區，改了 CI 會擋） |
|---|---|
| `01_proto-web/assets/`（造型庫圖檔） | `00_docs/proposal/`（規格 spec-v6.1、劇本、交接單、概念） |
| `01_proto-web/css/ui.css`（配色、字體） | `00_docs/flowcharts/`（流程圖） |
| `01_proto-web/render/` 四支畫圖檔：`skin_collage.js`、`collage_kit.js`、`scene.js`、`doll.js` | `01_proto-web/render/` 其餘：`avatar.js`、`playview.js`、`rope.js`（人偶接口、同框畫面、紙線提示） |
| `01_proto-web/images/`（示意截圖） | `01_proto-web/core/`（連線、鏡頭、骨架） |
| `03_collage-render/`、`00_docs/art-direction/` | `01_proto-web/data/content.json`（牌、任務、時段文字：內容由組員寫） |
| `ASSETS.md`（新素材一定要登記） | `01_proto-web/*.html`、`clips/`、`vendor/`、`tools/`；`04_tools/`、`.github/`、`AGENTS.md`、`VERSIONS.md` |

想改鎖定區的東西？**在 PR 留言寫「我想改什麼、為什麼」，等 @nidr3st 回覆，不要自己改。**

## 2. 美術可以換的點（怎麼換）
| 要換什麼 | 檔案與命名（不能改名） | 規格 | 怎麼換 |
|---|---|---|---|
| 人物部件 | `assets/avatar-kit/parts/{khh,ams}/{slot}_{編號}.png`；slot＝head 5、hat 4、torso 5、upperarm 4、forearm 4、hand 4、thigh 4、shin 4、foot 4；`parts/shared/prop_1~6.png` | 透明底 PNG；錨點在 `anchors.json` | 同名覆蓋；改尺寸或錨點要同步改 `anchors.json` |
| 場景 | `assets/avatar-kit/scenes/{khh,ams}_morning_{far,mid,near}.png` | 1920×1080；人物腳線 y=900；`far` 可不透明，其餘透明 | 同名覆蓋 |
| 貼紙 | `assets/avatar-kit/stickers/{umbrella,wind,crowd,dragon,tulip,coffee}.png` | 256×256 透明 | 同名覆蓋 |
| 事件圖示 | `assets/avatar-kit/icons/events/*.png`（對照 `manifest.json`） | 512×512 透明 | 同名覆蓋 |
| 介面配色 | `css/ui.css` 第 2 行 `:root` 的變數 | 手機正文不小於 16px；字體寫在 `font-family` | 只改色碼與字體名 |
| 拼貼畫法、紙張材質 | `render/skin_collage.js`、`collage_kit.js`（程式畫的部分） | 不改函式名稱與參數（`Board.draw(ctx, st)`、`kit()` 等接口） | 只改畫法 |
| 新一版造型庫（紙雕光影 v8／v9） | 在專案工作區 `art-v8/`，尚未進 repo | @2x 大圖，錨點不同 | 先和 @nidr3st 說，由他放進 `assets/` 後你再微調 |

**語意色不能改意思**：藍＝高雄、橘＝阿姆斯特丹、綠＝可輸入／已完成、紅＝錯誤或「預錄」、灰＝停用。色相可以微調，但不能拿來代表別的東西。畫面不出現分數、成功／失敗、排名。

## 3. 改了怎麼測（約 5 分鐘）
1. **檢查檔名與透明度**：`python3 04_tools/check_art_assets.py`（缺檔、改錯檔名、不是透明底會報 ✗；尺寸不同會提醒 ⚠）。
2. **檢查沒動到鎖定區**：`python3 04_tools/check_art_scope.py origin/main --force`。
3. **看畫面**：在 repo 根目錄 `python3 01_proto-web/tools/server.py 8790`，開 `http://localhost:8790/`：大螢幕 `stage.html`、高雄手機 `play.html?me=khh`、阿姆斯特丹手機 `play.html?me=ams`、造型頁 `costume.html`；各看一次，確認沒破圖、字看得清楚。
4. **截圖**：改前、改後各一張，貼在 PR。
5. **開 PR**：分支名用 `art/主題`（例 `art/khh-scene`），開 PR 時網址後面加 `?template=art.md` 使用美術範本。CI 會自動檢查你有沒有動到鎖定區。

## 4. 規則（照做就不會被擋）
- 只開 `art/` 開頭的分支；不能直接推 `main`；一個 PR 做一件事。
- **素材授權**：只用自畫、自己拍或掃描、CC0／公有領域、CC BY（要標示）。來源不明、他人作品、AI 生成圖（授權未查清）一律不進 repo；每個新素材都登記在 `ASSETS.md`。
- 不要新增資料夾、不要改檔名；放檔規則見 [FILING-RULES.md](FILING-RULES.md)。
- 憑證、金鑰、個資不放進任何檔案。

## 5. 現在做到哪（給接手的人知道哪些已定）
- **已定**：玩法（spec-v6＋v6.1：一天四段、缺一不可的牌、翻牌後兩人同框演 10 秒、抵達的一刻）、流程圖 v9.1、原型 v11（含 PeerJS 兩地連線、預錄備案）、授權與放檔規則。
- **未測（不是美術要處理的）**：真手機、真鏡頭、真跨國連線——由使用者測，見 OWNER-TEST-CHECKLIST。
- **等組員提供，不要自己補**：牌的內容、四段任務文字、第四段是半夜或清晨。畫面上標「暫代」的就是還沒定。
- **美術主線**：紙片拼貼＋紙雕光影（STYLE.md）。2.5D 真實照片分層、人物形象選造型或拍照，**還在等使用者決定**，不要先動。
