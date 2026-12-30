# Byte the Correct Apple
# https://www.hackerrank.com/challenges/byte-the-correct-apple/problem
# Score: 94.0/100.0
import sys,re,math
from collections import Counter
def load(fn,fallback):
    try: return Counter(re.findall(r'[a-z]+',open(fn,errors='ignore').read().lower()))
    except: return Counter(fallback.split())
comp=load('apple-computers.txt','iphone ipad mac computer software company shares stock technology ios app store tim cook steve jobs')
fruit=load('apple-fruit.txt','fruit tree orchard eat taste sweet juice pie cider harvest seed cultivar')
ct=sum(comp.values()); ft=sum(fruit.values()); vocab=len(set(comp)|set(fruit))
lines=[l.rstrip('\n') for l in sys.stdin if l.strip()]; n=int(lines[0])
for s in lines[1:1+n]:
    ws=re.findall(r'[a-z]+',s.lower()); sc=sum(math.log((comp[w]+0.1)/(ct+0.1*vocab)) for w in ws); sf=sum(math.log((fruit[w]+0.1)/(ft+0.1*vocab)) for w in ws)
    print('computer-company' if sc>=sf else 'fruit')
