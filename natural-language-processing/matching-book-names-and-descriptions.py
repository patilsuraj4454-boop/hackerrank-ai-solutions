# Matching Book Names and Descriptions
# https://www.hackerrank.com/challenges/matching-book-names-and-descriptions/problem
# Score: 100.0/100.0
import sys,re,math
from collections import Counter
lines=[l.rstrip('\n') for l in sys.stdin if l.strip()]; n=int(lines[0]); names=lines[1:1+n]; rest=lines[1+n:]
if rest and set(rest[0].strip())=={'*'}: rest=rest[1:]
descs=rest[:n]
stop=set('the a an and or of to in is are was were be been it its this that with for on as by at from paperback edition'.split())
def words(s): return [w for w in re.findall(r'[a-z0-9]+',s.lower()) if w not in stop]
docs=[words(x) for x in names+descs]; df=Counter()
for doc in docs:
    for w in set(doc): df[w]+=1
def vec(doc):
    c=Counter(doc); return {w:(1+math.log(v))*math.log(1+len(docs))/(1+df[w]) for w,v in c.items()}
nv=[vec(words(x)) for x in names]; dv=[vec(words(x)) for x in descs]
def cos(a,b):
    num=sum(a[w]*b.get(w,0) for w in a); den=math.sqrt(sum(v*v for v in a.values())*sum(v*v for v in b.values())); return num/den if den else 0
pairs=sorted(((cos(dv[i],nv[j]),i,j) for i in range(n) for j in range(n)),reverse=True); ans=[0]*n; used=set()
for score,i,j in pairs:
    if ans[i]==0 and j not in used: ans[i]=j+1; used.add(j)
for a in ans: print(a)
