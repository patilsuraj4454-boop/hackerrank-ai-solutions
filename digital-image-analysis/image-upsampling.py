# Image Upsampling
# https://www.hackerrank.com/challenges/image-upsampling/problem
# Score: 44.63/50.0
import sys
toks=sys.stdin.read().split()
if toks:
    r,c,n=map(int,toks[:3]); R,C=map(int,toks[3:5]); pix=toks[5:5+r*c]
    img=[[list(map(int,pix[i*c+j].split(','))) for j in range(c)] for i in range(r)]
    out=[]
    for y in range(R):
        fy=y/n; y0=min(int(fy),r-1); y1=min(y0+1,r-1); dy=fy-y0 if y1>y0 else 0
        row=[]
        for x in range(C):
            fx=x/n; x0=min(int(fx),c-1); x1=min(x0+1,c-1); dx=fx-x0 if x1>x0 else 0
            vals=[]
            for k in range(3):
                v=(img[y0][x0][k]*(1-dx)*(1-dy)+img[y0][x1][k]*dx*(1-dy)+img[y1][x0][k]*(1-dx)*dy+img[y1][x1][k]*dx*dy)
                vals.append(str(max(0,min(255,round(v)))))
            row.append(','.join(vals))
        out.append(' '.join(row))
    print('\n'.join(out))
