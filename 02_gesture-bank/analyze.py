import sys; sys.path.insert(0,'/home/user/work')
import numpy as np, bank, json
K=bank.KEYS; n=len(K)
Dm=np.zeros((n,n))
for i in range(n):
    for j in range(i+1,n): Dm[i,j]=Dm[j,i]=bank.dist(K[i],K[j])
# 雜訊辨識測試：用「最近樣板」分類，雜訊模擬 MediaPipe 抖動(σ=0.02)、時間位移、縮放±10%
rng=np.random.default_rng(1)
tmpl={k:bank.vec(bank.sample(k)) for k in K}
def classify(V):
    best=None;bd=1e9
    for k in K:
        A=tmpl[k]
        for s in range(0,30,2):
            d=np.linalg.norm(V-np.roll(A,s,axis=0),axis=2).mean()
            if d<bd:bd=d;best=k
    return best
acc={};conf={}
for k in K:
    ok=0
    for _ in range(40):
        V=bank.vec(bank.sample(k,shift=rng.random()))*rng.uniform(.8,1.2)+rng.normal(0,.05,(30,len(bank.USE),2))
        c=classify(V)
        ok+=c==k
        if c!=k: conf[(k,c)]=conf.get((k,c),0)+1
    acc[k]=ok/40
res={'keys':K,'D':Dm.round(3).tolist(),'acc':acc,'conf':{f'{a}->{b}':v for (a,b),v in sorted(conf.items(),key=lambda x:-x[1])},'energy':{k:[round(float(x),3) for x in bank.energy(k)] for k in K}}
json.dump(res,open('/home/user/work/res.json','w'),ensure_ascii=False,indent=1)
for k in K: print(k, bank.M[k][0], 'acc',acc[k], 'energy',res['energy'][k])
print(res['conf'])
def d(a,b): return Dm[K.index(a)][K.index(b)]
for a,b in [('hot','cold'),('chop','knife'),('umb','hood'),('dragon','canoe'),('toastH','toastL'),('moto','bike')]: print(a,b,round(d(a,b),3))
