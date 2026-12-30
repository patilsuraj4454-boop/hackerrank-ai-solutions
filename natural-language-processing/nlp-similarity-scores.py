# Similarity Scores
# https://www.hackerrank.com/challenges/nlp-similarity-scores/problem
# Score: 10.0/10.0
import sys,math,re
from collections import Counter
docs=["I'd like an apple.","An apple a day keeps the doctor away.","Never compare an apple to an orange.","I prefer scikit-learn to orange."]
toks=[re.findall(r'[a-z]+',d.lower()) for d in docs]; df=Counter()
for t in toks:
    for w in set(t): df[w]+=1
def vec(t):
    c=Counter(t); return {w:c[w]*(math.log((1+4)/(1+df[w]))+1) for w in c}
vs=[vec(t) for t in toks]
def cos(a,b):
    return sum(a[w]*b.get(w,0) for w in a)/math.sqrt(sum(v*v for v in a.values())*sum(v*v for v in b.values()))
print(max(range(2,5),key=lambda i:cos(vs[0],vs[i-1])))
