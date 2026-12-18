from math import prod

def get_divisors(n):
    divisors = {1, n}
    for d in range(2, int(n ** 0.5) + 1):
        if not n % d:
            divisors.add(d)
            divisors.add(n // d)
    return divisors

res = []
for num in range(154026, 154044):
    divs = get_divisors(num)
    if len(divs) == 4:
        res.append(divs)
        print(*sorted(divs)[-2:])



