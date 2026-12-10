from math import ceil, log2

n = 123
N = 65_536
V = 13.5 * 2 ** 20
for k in range(2, 10000000):
    i = ceil(log2(k))
    v = ceil(i * n / 8)
    if v * N>= V:
        print(k)
        break