# Matching Questions with their Answers
# https://www.hackerrank.com/challenges/matching-questions-answers/problem
# Score: 40.67/50.0
import sys,re,math
lines=[l.rstrip('\n') for l in sys.stdin if l.strip()]
para=lines[0]; qs=lines[1:6]; ans=[a.strip() for a in lines[6].split(';')]
stop=set('the a an and or of to in is are was were what which who whom whose where when why how do does did be been'.split())
def words(s): return set(w for w in re.findall(r'[a-z0-9]+',s.lower()) if w not in stop)
sents=re.split(r'(?<=[.!?])\s+',para)
def ctx(a):
    ss=[s for s in sents if a.lower() in s.lower()]
    return ' '.join(ss) if ss else a
score=[[len(words(q)&words(ctx(a))) for a in ans] for q in qs]
pairs=sorted(((score[i][j],i,j) for i in range(5) for j in range(len(ans))),reverse=True)
out=[None]*5; used=set()
for s,i,j in pairs:
    if out[i] is None and j not in used: out[i]=ans[j]; used.add(j)
for a in out: print(a)
