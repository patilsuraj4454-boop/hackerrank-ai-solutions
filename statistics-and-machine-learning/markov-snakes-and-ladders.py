# Markov's Snakes and Ladders
# https://www.hackerrank.com/challenges/markov-snakes-and-ladders/problem
# Score: 40.0/40.0
import sys
lines=[l.strip() for l in sys.stdin if l.strip()]; t=int(lines[0]); idx=1
for _ in range(t):
    p=list(map(float,lines[idx].split(','))); idx+=1
    jump={}
    for line in lines[idx+2:idx+4]:
        for pair in line.split():
            a,b=map(int,pair.split(',')); jump[a]=b
    idx+=4; dist=[0.0]*101; dist[1]=1.0; total=0.0; mass=0.0
    for roll in range(1,1001):
        nd=[0.0]*101; done=0.0
        for s in range(1,100):
            if dist[s]==0: continue
            for d in range(1,7):
                ns=s+d
                if ns>100: ns=s
                elif ns<100: ns=jump.get(ns,ns)
                if ns==100: done+=dist[s]*p[d-1]
                else: nd[ns]+=dist[s]*p[d-1]
        total+=roll*done; mass+=done; dist=nd
        if mass>0.999999: break
    print(int(round(total/mass if mass else 1000)))
