# Day 5: Computing the Correlation
# https://www.hackerrank.com/challenges/computing-the-correlation/problem
# Score: 20.0/20.0
import sys, math
d=list(map(float,sys.stdin.read().split())); n=int(d[0]); v=d[1:1+3*n]
cols=[v[i::3] for i in range(3)]
def corr(a,b):
    ma=sum(a)/n; mb=sum(b)/n
    num=sum((x-ma)*(y-mb) for x,y in zip(a,b))
    den=math.sqrt(sum((x-ma)**2 for x in a)*sum((y-mb)**2 for y in b))
    return num/den if den else 0
for i,j in [(0,1),(1,2),(2,0)]:
    print(f"{corr(cols[i],cols[j]):.2f}")
