def get_divisors(n):
    divisors = set()
    for d in range(2, int(n ** 0.5) + 1):
        if not n % d:
            divisors.add(d)
            divisors.add(n // d)
    return divisors

cnt = 0
for num in range(1_350_051, 10**10):
    divs_end11 = sorted(x for x in get_divisors(num) if x != 11 and x % 100 == 11)
    if divs_end11:
        print(num, divs_end11[0])
        cnt += 1
    if cnt == 5:
        break