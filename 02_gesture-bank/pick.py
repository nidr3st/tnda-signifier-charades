import sys; sys.path.insert(0,'/home/user/work')
import json, itertools, numpy as np, bank
r=json.load(open('res.json')); K=r['keys']; Dm=np.array(r['D'])
d=lambda a,b: Dm[K.index(a)][K.index(b)]
Q={'weather':('受不了這天氣',['hot','cold']),'meal':('吃飯',['chop','knife']),'rain':('下雨了',['umb','hood']),'boat':('划船',['dragon','canoe']),'toast':('乾杯',['toastH','toastL']),
   'shake':('搖手搖飲',['shake']),'skate':('溜冰',['skate']),'smash':('打羽球',['smash'])}
# 每題的「概念」對應動作；干擾選項只能從別題概念與通用題挑，且不可來自同一題
pool={'投籃':'shoot','游泳':'swim','拍照':'photo','揮手打招呼':'wave','搬箱子':'carry','釣魚':'fish'}
for q,(n,ks) in Q.items(): pool[n]=ks
out={}
use={}
for q,(n,ks) in Q.items():
    cands=[c for c in pool if c!=n]
    def worst(c): # 與答案各比法的最小距離
        ms=pool[c] if isinstance(pool[c],list) else [pool[c]]
        return min(d(k,m) for k in ks for m in ms)
    def minpair(trio):
        v=[]
        for a,b in itertools.combinations(trio,2):
            ma=pool[a] if isinstance(pool[a],list) else [pool[a]]; mb=pool[b] if isinstance(pool[b],list) else [pool[b]]
            v.append(min(d(x,y) for x in ma for y in mb))
        return min(v)
    best=max(itertools.combinations(cands,3),key=lambda t:min(min(worst(c) for c in t),minpair(t))-0.012*sum(use.get(c,0) for c in t))
    for c in best: use[c]=use.get(c,0)+1
    sc=min(min(worst(c) for c in best),minpair(best))
    out[q]=dict(concept=n,distractors=list(best),score=round(float(sc),3),contrast=round(float(d(ks[0],ks[1])),3) if len(ks)>1 else None)
    print(q,n,best,round(float(sc),3),out[q]['contrast'])
json.dump(out,open('picks.json','w'),ensure_ascii=False,indent=1)
