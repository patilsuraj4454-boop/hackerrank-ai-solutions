# Predicting House Prices
# https://www.hackerrank.com/challenges/predicting-house-prices/problem
# Score: 10.0/10.0
import sys
import numpy as np
d=list(map(float,sys.stdin.read().split()))
f,n=int(d[0]),int(d[1]); v=d[2:]
train=np.array(v[:n*(f+1)]).reshape(n,f+1); v=v[n*(f+1):]
t=int(v[0])
test=np.array(v[1:1+t*f]).reshape(t,f)
X=np.column_stack([np.ones(n),train[:,:f]]); y=train[:,f]
w,*_=np.linalg.lstsq(X,y,rcond=None)
Xt=np.column_stack([np.ones(t),test])
for p in Xt@w: print(f"{p:.2f}")
