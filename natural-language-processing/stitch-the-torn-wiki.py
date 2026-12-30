# Stitch the Torn Wiki
# https://www.hackerrank.com/challenges/stitch-the-torn-wiki/problem
# Score: 100.0/100.0
import sys,re,math
from collections import Counter
lines=[l.rstrip('\n') for l in sys.stdin if l.strip()]; n=int(lines[0]); A=lines[1:1+n]; B=lines[2+n:2+2*n]
stop=set('the a an and or of to in is are was were be been it its this that with for on as by at from'.split())
def words(s): return [w for w in re.findall(r'[a-z0-9]+',s.lower()) if w not in stop]
docs=[words(x) for x in A+B]; df=Counter()
for d in docs:
    for w in set(d): df[w]+=1
def vec(d):
    c=Counter(d); return {w:(1+math.log(v))*math.log(1+len(docs))/(1+df[w]) for w,v in c.items()}
va=[vec(words(x)) for x in A]; vb=[vec(words(x)) for x in B]
def cos(a,b):
    num=sum(a[w]*b.get(w,0) for w in a); den=math.sqrt(sum(v*v for v in a.values())*sum(v*v for v in b.values())); return num/den if den else 0
pairs=sorted(((cos(va[i],vb[j]),i,j) for i in range(n) for j in range(n)),reverse=True); ans=[0]*n; used=set()
for s,i,j in pairs:
    if ans[i]==0 and j not in used: ans[i]=j+1; used.add(j)
for a in ans: print(a)
