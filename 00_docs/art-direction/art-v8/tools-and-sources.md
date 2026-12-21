# 美術工具與開源資料庫比較（2026-12-20）
「已實測」＝已實際呼叫或下載過；「未實測」＝依公開資訊判斷，採用前要再核對授權頁。

| 工具／來源 | 能做什麼 | 授權（要點） | 這階段適合嗎 | 狀態 |
|---|---|---|---|---|
| Canva 圖像生成（已連接） | 文字生圖，紙雕風構圖很好 | AI Product Terms：輸出歸使用者，不可移除 AI 標示；純 AI 圖著作權不確定 | 只當構圖參考；缺紙纖維與厚度，且授權待確認 | 已實測 |
| Figma 圖像／向量生成（已連接） | 生成可編輯向量、圖示 | Figma AI Terms：輸出歸客戶，客戶自負清除責任；耗 AI 點數 | 向量圖示可試；要使用者的 Figma 檔與點數 | 未實測（只讀條款） |
| Adobe（已連接）：向量化、去背、字體推薦 | 把點陣轉 SVG、去背、挑字體 | Adobe 條款＋字體授權另計 | 去背、向量化適合處理自繪或 CC0 素材；字體須用開源字體 | 未實測 |
| Met Museum Open Access API | 公有領域館藏圖＋API | CC0 | 適合剪紙形語言、荷蘭運河構圖參考；可進成品 | 已實測（refs/15） |
| Rijksmuseum 資料 API | 阿姆斯特丹相關館藏、IIIF 圖 | 多數公有領域／CC0，逐件看 | 阿姆斯特丹實景與版畫參考很對題 | 已確認可連線，尚未取圖 |
| ambientCG／Poly Haven 紙材貼圖 | 真實紙纖維、紙漿貼圖 | CC0（公開說明） | 最直接補「真實紙紋」；但本環境主機不在白名單，需放行或你下載 | 未實測（主機被擋） |
| Kenney／OpenGameArt／Openverse | 形狀包、圖示、素材搜尋 | Kenney＝CC0；OpenGameArt、Openverse 逐件不同 | 形狀可當零件，風格不一定搭；要逐件核對 | 未實測（主機被擋） |
| 本專案 paper_real.py（自製） | 程式剪紙＋纖維、厚度、毛邊、三層陰影 | 自己寫，可進成品 | 現階段主力；與 UI 色票、造型庫規格一致 | 已實測（versions/real_v2） |
| asset-gen（GPT-Image／Tripo／godogen_assets） | 生圖、3D | 付費 API 或本機 GPU | 本環境沒有金鑰與 GPU，走不通 | 已確認不可用 |
| 設計類 skill／外掛（design-thinking、Design Council、design-superpowers 等） | 評審、方向收斂、字型與配色流程 | 各自條款，Anthropic 目錄為社群上架 | 只做評審不做美術；design-thinking 已在用，其餘未裝 | 已搜尋，未安裝 |

## 建議組合（這階段）
1. 主力：paper_real 程式剪紙（自製，授權乾淨）＋Noto Serif TC（SIL OFL）。
2. 補真實感：CC0 紙貼圖（ambientCG／Poly Haven）當紙面底，需放行主機。
3. 形與構圖：Met／Rijksmuseum CC0 館藏當參考，Canva 生成圖只當構圖參考。
4. 處理：Adobe 去背、向量化只用在自繪或 CC0 素材。
