# 用題庫串的動作定義（gesture-bank/bank.py）輸出 5 秒預錄骨架檔與 questions.json。
# 執行：python3 tools/gen_bank_clips.py   （需要 numpy；動作是編的，不是真人錄的）
import json, sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '../../../gesture-bank'))
import bank
J = ['head','neck','shL','elL','wrL','shR','elR','wrR','hipL','knL','anL','hipR','knR','anR']
FPS, DUR = 15, 5
def export(key):
    label, T, f = bank.M[key]
    cycles = max(1, round(DUR / T))   # 讓 5 秒剛好是整數個週期，循環播放不跳
    frames = []
    for i in range(FPS * DUR):
        t = i / (FPS * DUR) * cycles * T
        j = f(t); fr = []
        for n in J: fr += [round(float(j[n][0]), 3), round(float(j[n][1]), 3)]
        frames.append(fr)
    return {'id': key, 'label': label, 'fps': FPS, 'dur': DUR, 'frames': frames}
Q = json.load(open(os.path.join(HERE, '../../../gesture-bank/qbank-draft.json')))
SPEC = {  # 題目 -> 兩城動作、手上道具、線索貼紙（Dutch 字需阿姆斯特丹組員確認）
 'Q01': dict(clips={'khh': 'hot', 'ams': 'cold'}, props={'khh': 'fan', 'ams': None}, clue={'khh': '35度', 'ams': '3度'}),
 'Q02': dict(clips={'khh': 'chop', 'ams': 'knife'}, props={'khh': 'bowl', 'ams': 'fork'}, clue={'khh': '開動', 'ams': 'Smakelijk'}),
 'Q03': dict(clips={'khh': 'umb', 'ams': 'hood'}, props={'khh': 'umb', 'ams': 'hood'}, clue={'khh': '午後雷陣雨', 'ams': 'Regen'}),
 'Q04': dict(clips={'khh': 'dragon', 'ams': 'canoe'}, props={'khh': 'paddle', 'ams': 'paddle'}, clue={'khh': '愛河', 'ams': 'Grachten'}),
 'Q05': dict(clips={'khh': 'toastH', 'ams': 'toastL'}, props={'khh': 'cup', 'ams': 'cup'}, clue={'khh': '乾啦', 'ams': 'Proost'}),
 'Q06': dict(clips={'khh': 'shake'}, props={'khh': 'tea'}, clue={'khh': '半糖少冰'}, city='khh'),
 'Q07': dict(clips={'ams': 'skate'}, props={'ams': None}, clue={'ams': 'Schaatsen'}, city='ams'),
 'Q08': dict(clips={'khh': 'smash'}, props={'khh': 'racket'}, clue={'khh': '體育館'}, city='khh'),
}
ORDER = ['Q01', 'Q03', 'Q02', 'Q07', 'Q05', 'Q08', 'Q04', 'Q06']   # Q03 與 Q06 同局拉開
qs, used = [], set()
byid = {q['id']: q for q in Q}
for qid in ORDER:
    q = byid[qid]; s = SPEC[qid]; ans = q['options'][q['answer']]
    qs.append({'id': qid, 'type': q['type'], 'answer': ans, 'distractors': [o for i, o in enumerate(q['options']) if i != q['answer']],
               **s, 'clip': list(s['clips'].values())[0], 'status': q['status']})
    used |= set(s['clips'].values())
idx = []
for k in sorted(used):
    c = export(k); json.dump(c, open(os.path.join(HERE, '../clips', k + '.json'), 'w'), separators=(',', ':')); idx.append({'id': k, 'label': c['label'], 'file': k + '.json'})
json.dump(idx, open(os.path.join(HERE, '../clips/index.json'), 'w'), ensure_ascii=False, indent=1)
json.dump(qs, open(os.path.join(HERE, '../questions.json'), 'w'), ensure_ascii=False, indent=1)
print(len(idx), 'clips', len(qs), 'questions')
