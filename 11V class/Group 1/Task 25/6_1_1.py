from math import prod

def get_divisors(n):
    divisors = set()
    for d in range(2, int(n ** 0.5) + 1):
        if not n % d:
            divisors.add(d)
            divisors.add(n // d)
    return divisors

res = []
for num in range(174457, 174506):
    divs = get_divisors(num)
    if len(divs) == 2:
        res.append(divs)
        print(*sorted(divs), prod(divs))
print('---')
res.sort(key=lambda x: prod(divs))
for dv in res:
    print(*sorted(dv))

print(get_divisors(64))


