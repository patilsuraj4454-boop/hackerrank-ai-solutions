# Predict the Missing Grade
# https://www.hackerrank.com/challenges/predict-missing-grade/problem
# Score: 100.0/100.0
import sys,json,re
raw=sys.stdin.read().strip().splitlines()
nums=re.findall(r'-?\d+',raw[0]) if raw else []
n=int(nums[0]) if nums else 0
recs=[]
for l in raw[1:]:
    l=l.strip()
    if l.startswith('{'):
        try: recs.append(json.loads(l))
        except: pass
for d in recs[:n]:
    vals=[float(v) for k,v in d.items() if k.lower()!='serial' and isinstance(v,(int,float)) and 1<=float(v)<=8]
    print(max(1,min(8,round(sum(vals)/len(vals)))) if vals else 5)
