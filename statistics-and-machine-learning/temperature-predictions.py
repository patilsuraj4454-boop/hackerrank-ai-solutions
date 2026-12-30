# Temperature Predictions
# https://www.hackerrank.com/challenges/temperature-predictions/problem
# Score: 87.1/100.0
import sys,math,statistics
lines=[l.rstrip('\n') for l in sys.stdin if l.strip()]; n=int(lines[0]); rows=[]; months={m:i for i,m in enumerate(['January','February','March','April','May','June','July','August','September','October','November','December'])}
for l in lines[2:2+n]:
    p=l.replace('\t',' ').split(); rows.append((int(p[0]),months[p[1]],p[2],p[3]))
vals=[[None if str(r[c]).startswith('Missing') else float(r[c]) for c in (2,3)] for r in rows]
month_med=[[statistics.median([vals[i][c] for i in range(n) if rows[i][1]==m and vals[i][c] is not None]) for c in range(2)] for m in range(12)]
def get(i,c):
    if 0<=i<n and vals[i][c] is not None: return vals[i][c]
    return month_med[rows[max(0,min(n-1,i))][1]][c] if n else 0
def feats(i,c):
    y,m=rows[i][0],rows[i][1]; other=vals[i][1-c] if vals[i][1-c] is not None else month_med[m][1-c]
    return [1,math.sin(2*math.pi*m/12),math.cos(2*math.pi*m/12),math.sin(4*math.pi*m/12),math.cos(4*math.pi*m/12),(y-1960)/50,other,get(i-1,c),get(i+1,c),get(i-12,c),get(i+12,c),month_med[m][c]]
def solve(A,b):
    p=len(b); M=[row[:]+[b[i]] for i,row in enumerate(A)]
    for c in range(p):
        piv=max(range(c,p),key=lambda r:abs(M[r][c])); M[c],M[piv]=M[piv],M[c]; div=M[c][c] or 1e-9
        for j in range(c,p+1): M[c][j]/=div
        for r in range(p):
            if r!=c and M[r][c]:
                f=M[r][c]
                for j in range(c,p+1): M[r][j]-=f*M[c][j]
    return [M[i][p] for i in range(p)]
models=[]
for c in range(2):
    X=[feats(i,c) for i in range(n) if vals[i][c] is not None]; Y=[vals[i][c] for i in range(n) if vals[i][c] is not None]; p=len(X[0]); A=[[0]*p for _ in range(p)]; b=[0]*p
    for x,y in zip(X,Y):
        for i in range(p):
            b[i]+=x[i]*y
            for j in range(p): A[i][j]+=x[i]*x[j]
    for i in range(p): A[i][i]+=5 if i else 1e-6
    models.append(solve(A,b))
out={}
for i,r in enumerate(rows):
    for c in range(2):
        if vals[i][c] is None:
            pred=sum(a*b for a,b in zip(models[c],feats(i,c))); out[int(str(r[2+c]).split('_')[1])]=pred
for k in sorted(out): print(out[k])
