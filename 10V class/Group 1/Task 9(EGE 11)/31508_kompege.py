from math import ceil, log2

n = 157
N = 12_450
V = 955 * 2 ** 10
for k in range(2, 100000):
    i = ceil(log2(k))
    v = ceil(i * n / 8)
    if v * N <= V:
        print(k)
