# Basic Statistics Warmup
# https://www.hackerrank.com/challenges/stat-warmup/problem
# Score: 10.0/10.0
import math
from collections import Counter

n = int(input())
x = list(map(int, input().split()))
mean = sum(x) / n
s = sorted(x)
median = s[n // 2] if n % 2 else (s[n // 2 - 1] + s[n // 2]) / 2
counts = Counter(x)
mode = min(counts, key=lambda v: (-counts[v], v))
sd = math.sqrt(sum((v - mean) ** 2 for v in x) / n)
margin = 1.96 * sd / math.sqrt(n)
print(f"{mean:.1f}")
print(f"{median:.1f}")
print(mode)
print(f"{sd:.1f}")
print(f"{mean - margin:.1f} {mean + margin:.1f}")
