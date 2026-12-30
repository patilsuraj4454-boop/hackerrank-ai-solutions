# The Trigram
# https://www.hackerrank.com/challenges/the-trigram/problem
# Score: 10.0/10.0
import sys, re
from collections import Counter
text = sys.stdin.read()
counts = Counter()
order = {}
for sentence in text.split('.'):
    words = re.findall(r"[A-Za-z']+", sentence.lower())
    for i in range(len(words) - 2):
        tri = ' '.join(words[i:i+3])
        if tri not in order:
            order[tri] = len(order)
        counts[tri] += 1
if counts:
    print(max(counts, key=lambda t: (counts[t], -order[t])))
