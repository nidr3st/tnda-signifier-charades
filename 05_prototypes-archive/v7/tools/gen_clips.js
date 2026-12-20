// 用 v3 的示範動作產生預錄骨架檔（佔位題庫）：node tools/gen_clips.js
const fs = require('fs'), vm = require('vm'), path = require('path');
const ctx = {}; vm.createContext(ctx);
vm.runInContext(fs.readFileSync(path.join(__dirname, '../../v3/motions.js'), 'utf8') + ';this.MOTIONS=MOTIONS;this.body=body;', ctx);
const JOINTS = ['head','neck','shL','elL','wrL','shR','elR','wrR','hipL','knL','anL','hipR','knR','anR'];
const out = path.join(__dirname, '../clips'); const index = [];
for (const id of Object.keys(ctx.MOTIONS)) {
  const m = ctx.MOTIONS[id], fps = 15, frames = [];
  for (let i = 0; i < fps * 5; i++) { const j = m.f(i / fps); frames.push(JOINTS.flatMap(n => [+j[n][0].toFixed(3), +j[n][1].toFixed(3)])); }
  fs.writeFileSync(path.join(out, id + '.json'), JSON.stringify({ id, label: m.name, fps, dur: 5, frames }));
  index.push({ id, label: m.name, file: id + '.json' });
}
fs.writeFileSync(path.join(out, 'index.json'), JSON.stringify(index, null, 1));
// 佔位題目：題庫由另一個討論串負責，格式維持 {clip, answer, distractors[3]} 即可替換
const pad = ['刷牙', '拍照', '打電話', '搭捷運'];
const qs = index.map((c, i) => ({ clip: c.id, answer: c.label, distractors: [index[(i + 1) % 5].label, pad[i % 4], pad[(i + 1) % 4]] }));
fs.writeFileSync(path.join(__dirname, '../questions.json'), JSON.stringify(qs, null, 1));
console.log(index.length, 'clips');
