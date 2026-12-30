# Digital Camera: Day or Night?
# https://www.hackerrank.com/challenges/digital-camera-day-or-night/problem
# Score: 30.0/30.0
import sys,re
vals=list(map(int,re.findall(r'\d+',sys.stdin.read())))
mean=sum(vals)/len(vals) if vals else 0
print('day' if mean>=80 else 'night')
