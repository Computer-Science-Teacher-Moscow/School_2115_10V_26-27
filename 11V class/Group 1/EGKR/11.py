from math import ceil, log2

n = 105
k = 10 + 2040
i = ceil(log2(k))
N =16_384
print(ceil(i * n / 8) * N // 1024)