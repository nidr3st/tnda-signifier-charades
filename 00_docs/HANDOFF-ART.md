# 美術接手說明（一頁版）：這次的範圍是美術
> 總說明見 [HANDOFF.md](HANDOFF.md)。
> 給接手的美術組員與使用的 AI 工具。**這次接手的範圍是美術（圖、配色、字體、畫法）；玩法、流程、連線、牌與任務文字已定稿，若想調整請先在 PR 留言討論。** 最後更新：2026-12-21。
> 一頁 PNG 總覽：`overview-images/handoff-art.png`。不知道每個檔案是什麼、該先看哪個？先讀 根目錄 README。目前進度見 [STATUS.md](STATUS.md)。完成後請用 [回報單](ART-REPORT.md) 回報。

## 1. 範圍一覽
| 美術範圍（可直接修改） | 已定稿範圍（需先討論；PR 動到時 CI 會提醒） |
|---|---|
| `01_proto-web/assets/`（造型庫圖檔） | `00_docs/proposal/`（規格 spec-v6.1、劇本、交接單、概念） |
| `01_proto-web/css/ui.css`（配色、字體） | `00_docs/flowcharts/`（流程圖） |
| `01_proto-web/render/` 四支畫圖檔：`skin_collage.js`、`collage_kit.js`、`scene.js`、`doll.js` | `01_proto-web/render/` 其餘：`avatar.js`、`playview.js`、`edgeglow.js`（人偶接口、同框畫面、紙線提示） |
| `01_proto-web/images/`（示意截圖） | `01_proto-web/core/`（連線、鏡頭、骨架） |
| `03_collage-render/`、`00_docs/art-direction/` | `01_proto-web/data/content.json`（牌、任務、時段文字：內容由組員寫） |
| `ASSETS.md`（新素材一定要登記） | `01_proto-web/*.html`、`clips/`、`vendor/`、`tools/`；`04_tools/`、`.github/`、`AGENTS.md`、`VERSIONS.md` |

想調整已定稿範圍的東西？請在 PR 留言寫「想改什麼、為什麼」，維護者 @nidr3st 回覆後再一起處理。

## 2. 美術可以換的點（怎麼換）
| 要換什麼 | 檔案與命名（請維持檔名） | 規格 | 怎麼換 |
|---|---|---|---|
| 人物部件 | `assets/avatar-kit/parts/{khh,ams}/{slot}_{編號}.png`；slot＝head 5、hat 4、torso 5、upperarm 4、forearm 4、hand 4、thigh 4、shin 4、foot 4；`parts/shared/prop_1~6.png` | 透明底 PNG；錨點在 `anchors.json` | 同名覆蓋；改尺寸或錨點要同步改 `anchors.json` |
| 場景 | `assets/avatar-kit/scenes/{khh,ams}_morning_{far,mid,near}.png` | 1920×1080；人物腳線 y=900；`far` 可不透明，其餘透明 | 同名覆蓋 |
| 貼紙 | `assets/avatar-kit/stickers/{umbrella,wind,crowd,dragon,tulip,coffee}.png` | 256×256 透明 | 同名覆蓋 |
| 事件圖示 | `assets/avatar-kit/icons/events/*.png`（對照 `manifest.json`） | 512×512 透明 | 同名覆蓋 |
| 介面配色 | `css/ui.css` 第 2 行 `:root` 的變數 | 手機正文不小於 16px；字體寫在 `font-family` | 只改色碼與字體名 |
| 拼貼畫法、紙張材質 | `render/skin_collage.js`、`collage_kit.js`（程式畫的部分） | 不改函式名稱與參數（`Board.draw(ctx, st)`、`kit()` 等接口） | 只改畫法 |
| 新一版造型庫（紙雕光影 v8／v9） | v8 在 `03_collage-render/avatar-kit-v8/`，v9（2 倍）在 `avatar-kit-v9/`，說明見 `00_docs/art-direction/art-v8/README.md`；尚未接入原型 | @2x 大圖，錨點不同 | 先和 @nidr3st 說，由他放進 `assets/` 後你再微調 |

**語意色請維持原本的意思**：藍＝高雄、橘＝阿姆斯特丹、綠＝可輸入／已完成、紅＝錯誤或「預錄」、灰＝停用。色相可以微調，但請不要拿來代表別的意思。畫面不出現分數、成功／失敗、排名。**兩人之間不畫任何連接線**（紙線、拉線、打結、虛線都不要），靠近靠距離、轉頭與同框表現；完整「不要」清單見 `03_collage-render/avatar-kit/STYLE.md`。

## 3. 改了怎麼測（約 5 分鐘）
1. **檢查檔名與透明度**：`python3 04_tools/check_art_assets.py`（缺檔、改錯檔名、不是透明底會報 ✗；尺寸不同會提醒 ⚠）。
2. **檢查沒動到已定稿範圍**：`python3 04_tools/check_art_scope.py origin/main --force`。
3. **看畫面**：在 repo 根目錄 `python3 01_proto-web/tools/server.py 8790`，開 `http://localhost:8790/`：大螢幕 `stage.html`、高雄手機 `play.html?me=khh`、阿姆斯特丹手機 `play.html?me=ams`、造型頁 `costume.html`；各看一次，確認沒破圖、字看得清楚。
4. **截圖**：改前、改後各一張，貼在 PR。
5. **開 PR**：分支名用 `art/主題`（例 `art/khh-scene`），開 PR 時網址後面加 `?template=art.md` 使用美術範本。CI 會自動檢查你有沒有動到已定稿範圍。

## 4. 協作規則
- 請用 `art/` 開頭的分支；`main` 受保護，需經 PR；一個 PR 做一件事。
- **素材授權**：只用自畫、自己拍或掃描、CC0／公有領域、CC BY（要標示）。來源不明、他人作品、AI 生成圖（授權未查清）一律不進 repo；每個新素材都登記在 `ASSETS.md`。
- 新增資料夾或改檔名前請先討論；放檔規則見 [FILING-RULES.md](FILING-RULES.md)。
- 憑證、金鑰、個資不放進任何檔案。

## 5. 目前進度（哪些已定、哪些待補）
- **已定**：玩法（spec-v6＋v6.1：一天四段、缺一不可的牌、翻牌後兩人同框演 10 秒、抵達的一刻）、流程圖 v9.2、原型 v11（含 PeerJS 兩地連線、預錄備案）、授權與放檔規則。
- **連線與裝置測試**：真手機、真鏡頭、跨國連線的測試由維護者安排，美術不需處理。
- **等組員提供**：牌的內容、四段任務文字、第四段是半夜或清晨。畫面上標「暫代」的就是還沒定。
- **人物形象：造型版（不用拍照）**。具體造型還在討論，確定後會在這裡更新；在那之前請先用現有造型庫的結構（部件檔名與錨點）做，之後換造型時只需要換圖。
- **美術主線**：以 Blender 重建（以 2.5D 照片切層的技術為基礎，再重建幾何與重新打光）；驗收條件見第 6 節。重建流程與成果見 `00_docs/research/photo-to-model/`。完成前，現有的紙片拼貼＋紙雕光影（STYLE.md）作為過渡，造型庫結構與檔名不變。

## 6. 本案美術的基本條件（驗收時會檢查；措辭待確認）
1. **2.5D**：畫面由圖片或照片切成多層，有視差與深度感。
2. **3D 與 2.5D 能接合**：以 Blender 重建的 3D 內容，要能和 2.5D 切層銜接、混用（尺寸、光影方向、層次一致）。
3. **拼貼感**：紙片拼貼的層次、邊緣、厚度與材質（紙纖維、陰影、邊緣瑕疵）要保留。
這三點是美術的基本條件；其他部分（配色、造型細節、畫法）歡迎提出想法。若技術上有困難，請在 PR 留言一起討論。

## 7. 兩地時差的融合畫面：兩種做法可選（取決於最終美術風格）
兩位組員的影子延伸進對方畫面、在中間交會時，交會處怎麼呈現，目前有兩個選項：
| 選項 | 樣子 | 適合的風格 |
|---|---|---|
| **混色（漸層光）** | 兩邊的顏色與影子柔和地漸層融合，像光暈 | 偏數位、柔和、寫實光影 |
| **疊印（孔版／石版套色）** | 兩色重疊處產生第三色，帶網點與紙纖維，套印略有偏位 | 偏手作、印刷、拼貼感強 |
前後對照圖（概念示意，非最終美術）：`00_docs/art-direction/timediff/blend-vs-overprint.png`（上：混色，下：疊印）。選哪個會依最終美術風格決定，決定前兩種都可以試做，並在 PR 附圖。

## 8. 聲音（由聲音負責人處理，美術不需修改）
- 這個專案對聲音的品質要求很高，可能需要搭配耳機或其他播放效果；目前仍在研究是否能做到，結果出來前請把聲音視為「進行中」。
- 聲音檔與設計由聲音負責人統一處理，美術範圍不含音檔；畫面需要配合的地方（例如提示動畫的時間點），請在 PR 留言與聲音負責人討論。
- 靜音或不能出聲時畫面仍要完整表達，所以美術不依賴聲音傳達必要資訊。
