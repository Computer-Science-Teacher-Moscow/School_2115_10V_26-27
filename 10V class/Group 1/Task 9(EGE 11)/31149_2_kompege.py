from math import ceil, log2

n = 440
N = 1_892_412
V = 305_726 * 1024
for k in range(2, 100000):
    i = ceil(log2(k))
    v = ceil(n * i / 8)
    if v * N >= V:
        print(k)
        break
