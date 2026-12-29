def fact(n, p = 2):
    for d in range(p, int(n ** 0.5) + 1):
        if n % d == 0:
            return [d] + fact(n // d, d)
    return [n]

cnt = 0
for num in range(1_103_285_718, 10**10):
    factors = fact(num)
    if len(factors) == 2 and all(str(x).count('16') == 1 for x in factors):
        print(num, factors[0])
        cnt += 1
    if cnt == 5:
        break