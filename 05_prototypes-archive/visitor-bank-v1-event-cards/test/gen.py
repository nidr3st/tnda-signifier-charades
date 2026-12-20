import sys,json,copy; sys.path.insert(0,'/home/user/vb')
from data import *
base=json.load(open('/mnt/project-files/gesture-proto/v8/data/content.json'))
OUT='/mnt/project-files/gesture-bank/visitor-bank-v1/'
events={}; scen=[]
for s in SC:
    ids=[]; types=set()
    for suf,typ,label,title,resp,basis,src in s['cards']:
        assert typ not in types,(s['id'],typ); types.add(typ)
        eid=f"{s['id']}_{suf}"; ids.append(eid)
        events[eid]=dict(type=typ,label=label,title=title,dur=DUR[typ],response=resp,basis=basis,src=src)
    scen.append(dict(id=s['id'],city=s['city'],tod=s['tod'],goal=s['goal'],goalLabel=s['goalLabel'],prop=s['prop'],cards=ids,titles=s['titles'],stickerFit=s['fit']))
DRAW={
 'rounds':3,'slots':['早上','中午','晚上'],'cardsPerRound':3,
 'rules':[
  '回合數 3；時段固定依序 早上→中午→晚上（一天的順序，不隨機排序）',
  '起始城市隨機（或傳入 startCity）；之後每回合換城市，訪客＝場景城市的對岸組員，所以城市為 X、Y、X',
  '同城同時段有 2 個場景，隨機抽 1 個',
  '每個場景有 4 張事件卡，隨機抽 3 張給在地人',
  '一天內不重複同一張卡；同一種 type 最多出現 2 次（抽不到就重抽，最多 50 次，之後放寬）',
  '標題備選：場景 titles ＋ 已丟事件的 title ＋ 貼紙標題，去重取 3 個',
  '可傳 seed 重現同一天；傳 fixedRounds 可鎖定示範用的三回合']}
D=copy.deepcopy(base)
D['meta']=dict(fake=True,version='visitor-bank-v1',status='初版、待兩邊組員確認',note='全部內容為假設。basis：S＝有網路來源（見 sources）、C＝一般常識、G＝推測，需當地組員確認；全部未實測、未試玩。')
D['events']=events; D['scenarios']=scen; D['draw']=DRAW
D['stickers']=[dict(id=i,label=l,effect=e,status=st) for i,l,e,st in STICKERS]
D['stickersProposed']=[dict(id=i,label=l,effect=e,status=st) for i,l,e,st in PROPOSED_STICKERS]
D['eventsProposed']=[dict(id=i,label=l,fallback=f,city=c,note=n) for i,l,f,c,n in PROPOSED_EVENTS]
D['avoid']=[dict(city=c,items=i,reason=r) for c,i,r in AVOID]
D['sources']={k:dict(text=t,url=u) for k,(t,u) in SRC.items()}
# 預設三回合（與 v8 原本同格式，不改 stage.html 也能跑）：高雄訪客去阿姆斯特丹早上、阿姆斯特丹訪客去高雄中午、高雄訪客去阿姆斯特丹晚上
by={s['id']:s for s in scen}
def rnd(sid):
    s=by[sid]; return dict(city=s['city'],visitor='khh' if s['city']=='ams' else 'ams',tod=s['tod'],goal=s['goal'],cards=s['cards'][:3],goalLabel=s['goalLabel'],prop=s['prop'],scenario=sid)
D['rounds']=[rnd('ams_m1'),rnd('khh_n1'),rnd('ams_e1')]
json.dump(D,open(OUT+'content.json','w'),ensure_ascii=False,indent=1)
print(len(events),'events',len(scen),'scenarios')
