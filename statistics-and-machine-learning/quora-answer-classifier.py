# Quora Answer Classifier
# https://www.hackerrank.com/challenges/quora-answer-classifier/problem
# Score: 86.2/100.0
import sys,math
import numpy as np
from sklearn.ensemble import HistGradientBoostingClassifier
lines=[l.strip() for l in sys.stdin if l.strip()]; n,m=map(int,lines[0].split())
def parse(l,train):
    p=l.split(); x=[0.0]*m
    for t in p[2 if train else 1:]:
        a,b=t.split(':'); x[int(a)-1]=float(b)
    return p[0],(1 if train and p[1]=='+1' else 0),x[1:]
tr=[parse(l,1) for l in lines[1:1+n]]; q=int(lines[1+n]); te=[parse(l,0) for l in lines[2+n:2+n+q]]
def feats(rows): return np.array([list(x)+[math.log1p(abs(v)) if v>=0 else -math.log1p(abs(v)) for v in x] for name,y,x in rows])
X=feats(tr); T=feats(te); y=np.array([r[1] for r in tr])
clf=HistGradientBoostingClassifier(max_iter=400,learning_rate=0.06,max_depth=3,min_samples_leaf=20,l2_regularization=0.1,random_state=1); clf.fit(X,y); p=clf.predict_proba(T)[:,1]
for (name,_,_),v in zip(te,p): print(name,'+1' if v>=0.5 else '-1')
