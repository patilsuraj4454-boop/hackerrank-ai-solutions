# Polynomial Regression: Office Prices
# https://www.hackerrank.com/challenges/predicting-office-space-price/problem
# Score: 10.0/10.0
import sys, itertools
import numpy as np

def expand(X):
    cols = [np.ones(len(X))]
    for d in range(1, 4):
        for combo in itertools.combinations_with_replacement(range(X.shape[1]), d):
            col = np.ones(len(X))
            for i in combo:
                col = col * X[:, i]
            cols.append(col)
    return np.column_stack(cols)

data = list(map(float, sys.stdin.read().split()))
F, N = int(data[0]), int(data[1])
vals = data[2:]
train = np.array(vals[:N * (F + 1)]).reshape(N, F + 1)
rest = vals[N * (F + 1):]
T = int(rest[0])
test = np.array(rest[1:1 + T * F]).reshape(T, F)
w, *_ = np.linalg.lstsq(expand(train[:, :F]), train[:, F], rcond=None)
for p in expand(test) @ w:
    print(f"{p:.2f}")
