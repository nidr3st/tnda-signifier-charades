# 雙城拼貼造型庫（依 spec v5：/mnt/project-files/proposal-v2/spec-v5/spec.md）
狀態：v1 可用、未經組員確認。圖中地標與頭像是程式畫的「照片替身」，真實版換實拍剪裁（見 ../materials/素材來源建議.md）。沒有任何分數、成功失敗文字。

## 內容
| 路徑 | 內容 |
|---|---|
| parts/khh、parts/ams | 部件 PNG（透明底）：head 5、hat 4、torso 5、upperarm 4、forearm 4、hand 4、thigh 4、shin 4、foot 4；檔名 `slot_編號.png` |
| parts/shared | 道具 prop_1~6：傘、麵包袋、咖啡杯、手機、背包、報紙（兩城共用） |
| anchors.json | 各部位格子大小、錨點、繪製順序、各款名稱 |
| scenes/ | 1920×1080 透明三層：`{ams,khh}_morning_{far,mid,near}.png`；人物腳線 y=900 |
| icons/events | 事件卡圖示 512×512：阿姆斯特丹 rain、tram、bikerush、market、bridgeup；高雄 rain、scooter、queue、sun、redlight；對照見 icons/manifest.json |
| stickers | 全場亂入貼紙 256×256：umbrella、wind、crowd、dragon、tulip、coffee |
| runtime/avatar.js | 把關節貼成形象的執行層（無相依），runtime/motions.js 是示範動作 |
| demo.html | 示範：`python3 -m http.server 8000` 後開 `http://localhost:8000/demo.html?scene=ams&motion=umb&t=0.5` |
| previews/ | 部件總覽、場景合成、事件圖示、貼紙、疊上形象的示範圖 |
| src/ | 繪製原始碼（kit.html#khh|ams|icons|stickers、scene:ams:far…，shotT.sh 用 headless Chrome 輸出透明 PNG） |

## 形象組裝
每位組員選一組：`{city, head, hat, torso, arm, leg, hand, foot, prop}`（編號 1 起；arm 對應 upperarm/forearm，leg 對應 thigh/shin）。
```js
const kit = await AvatarKit.load('./avatar-kit');
await kit.draw(ctx, joints, {city:'ams',head:1,hat:2,torso:2,arm:1,leg:1,hand:1,foot:1,prop:3}, {unit:1});
```
joints 為像素座標：head、neck、shL、elL、wrL、shR、elR、wrR、hipL、knL、anL、hipR、knR、anR。kitScale=400：身高約 360 px 時 unit=1；若形象縮放成 k 倍，關節座標也乘 k，並傳 `unit:k`。
spec 的 13 個關節若沒有 neck，用雙肩中點補。肢段依「兩端錨點」旋轉並縮放；手與頭依前一段角度旋轉；鞋與道具不旋轉。

## 場景使用
由後到前：far、mid、（人物）、near。目標地點：阿姆斯特丹＝右側咖啡亭（橋邊）；高雄＝右側早餐店（蛋餅）。事件卡圖示貼在畫面上方或事件發生處；貼紙是畫面效果，飛向形象或落在路上。

## 已知問題
- 沒有真人鏡頭實測；錨點只用示範動作（umb 等）驗證，沒測跳躍、蹲下等大動作，肢段在大彎曲時接縫可能露出。
- 道具固定握在右手腕，沒有隨手的角度旋轉。
- 高雄機車、阿姆斯特丹橋拱較簡略；運河屋依文字資料畫，缺實景參考。
- 無側面或背面形象；只有正面。
- 顏色語意：spec 寫橘＝阿姆斯特丹、藍＝高雄，本庫高雄偏粉青橘、阿姆斯特丹偏橘磚藍白，介面用色時以 spec 為準。
