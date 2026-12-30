def fact(n, p=2):
    for d in range(p, int(n ** 0.5) + 1):
        if not n % d:
            return [d] + fact(n // d, d)
    return [n]


# print(fact(17))
res = []
cnt = 0
for num in range(5_123_999, 0, -1):
    prime_divs = fact(num)
    if len(prime_divs) > 1:
        S = sum(set(prime_divs))
        if S > 1_000_000 and S % 1000 == 319:
            res.append((num, S))
            cnt += 1
    if cnt == 5:
        break
res.sort()
for r in res:
    print(*r)

