# A Text Processing Warmup
# https://www.hackerrank.com/challenges/a-text-processing-warmup/problem
# Score: 10.0/10.0
import sys,re
lines=sys.stdin.read().splitlines(); t=int(lines[0]); frags=[l for l in lines[1:] if l.strip()]
months='january|february|march|april|may|june|july|august|september|october|november|december|jan|feb|mar|apr|jun|jul|aug|sep|sept|oct|nov|dec'
for s in frags:
    ws=re.findall(r'[A-Za-z]+',s.lower())
    print(ws.count('a')); print(ws.count('an')); print(ws.count('the'))
    pats=[r'\b\d{1,2}(?:st|nd|rd|th)?\s+(?:of\s+)?(?:'+months+r')\b',r'\b(?:'+months+r')\.?\s+\d{1,2}(?:st|nd|rd|th)?,?\s+\d{2,4}\b',r'\b\d{1,2}[/-]\d{1,2}[/-]\d{2,4}\b',r'\b\d{4}[/-]\d{1,2}[/-]\d{1,2}\b']
    found=[]
    for p in pats:
        for m in re.finditer(p,s.lower()): found.append((m.start(),m.end()))
    found.sort(); cnt=0; last=-1
    for a,b in found:
        if a>=last: cnt+=1; last=b
    print(cnt)
