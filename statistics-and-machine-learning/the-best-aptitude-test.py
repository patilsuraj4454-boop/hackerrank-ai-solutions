# The Best Aptitude Test
# https://www.hackerrank.com/challenges/the-best-aptitude-test/problem
# Score: 15.0/15.0
import sys, math
data = list(map(float, sys.stdin.read().split()))
if data:
    it = iter(data)
    t = int(next(it))
    out = []
    for _ in range(t):
        n = int(next(it))
        gpa = [next(it) for _ in range(n)]
        tests = [[next(it) for _ in range(n)] for _ in range(5)]
        def corr(a, b):
            ma = sum(a)/len(a); mb = sum(b)/len(b)
            num = sum((x-ma)*(y-mb) for x, y in zip(a, b))
            den = math.sqrt(sum((x-ma)**2 for x in a) * sum((y-mb)**2 for y in b))
            return num/den if den else 0.0
        scores = [corr(gpa, test) for test in tests]
        out.append(str(scores.index(max(scores)) + 1))
    print('\n'.join(out))
