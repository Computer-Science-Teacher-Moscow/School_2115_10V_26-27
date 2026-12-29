def get_divisors(n):
    divisors = set()
    for d in range(2, int(n ** 0.5) + 1):
        if n % d == 0:
            divisors.add(d)
            divisors.add(n // d)
    return divisors

for num in range(397438, 443521):
    even_divs = sorted(x for x in get_divisors(num) if x % 2 == 0)
    if len(even_divs) >= 142:
        print(len(even_divs), even_divs[-1])

