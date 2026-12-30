# Dota 2 Game Prediction
# https://www.hackerrank.com/challenges/dota2prediction/problem
# Score: 70.2/100.0
import sys,math,random,itertools
lines=[l.strip() for l in sys.stdin if l.strip()]; k=int(lines[0]); tests=[l.split(',') for l in lines[1:1+k]]; train=[]; ids={}
def hid(h):
    if h not in ids: ids[h]=len(ids)
    return ids[h]
with open('trainingdata.txt',encoding='utf-8',errors='ignore') as f:
    for l in f:
        p=l.strip().split(',')
        if len(p)==11: train.append(([hid(h) for h in p[:10]],1 if p[10].strip()=='1' else 0))
tests=[[hid(h) for h in t[:10]] for t in tests]
def feats(a):
    t1,t2=a[:5],a[5:]; out=[(h,1) for h in t1]+[(h,-1) for h in t2]
    for x,y in itertools.combinations(sorted(t1),2): out.append((200+x*160+y,1))
    for x,y in itertools.combinations(sorted(t2),2): out.append((200+x*160+y,-1))
    for x in t1:
        for y in t2:
            if x<y: out.append((30000+x*160+y,1))
            else: out.append((30000+y*160+x,-1))
    return out
F=[feats(a) for a,y in train]; rng=random.Random(7); w=[0.0]*60000; idx=list(range(len(train)))
for ep in range(7):
    rng.shuffle(idx); lr=0.08/(1+ep*0.7)
    for ii in idx:
        fs=F[ii]; y=train[ii][1]; z=sum(w[f]*s for f,s in fs); p=1/(1+math.exp(-max(-30,min(30,z)))); e=p-y
        for f,s in fs: w[f]-=lr*(e*s+0.002*w[f])
for a in tests: print(1 if sum(w[f]*s for f,s in feats(a))>=0 else 2)
