# def is_prime(n: int) -> bool:
#     return n > 1 and all(n % d != 0 for d in range(2, int(n ** 0.5) + 1))
#
#
# def get_divisors(n: int):
#     divisors = set()
#     # divisors = {1, n}
#     for d in range(2, int(n ** .5) + 1):
#         if not n % d:  # это эквивалентно if n % d == 0:
#             divisors.add(d)
#             divisors.add(n // d)
#             # divisors =  divisors | {d, n // d}
#     return divisors
#
def fact(n: int, p=2):
    for d in range(p, int(n ** 0.5) + 1):
        if not n % d:
            return [d] + fact(n // d, d)
    return [n]

def fact1(n: int, p=2):
    for d in range(p, int(n ** 0.5) + 1):
        if not n % d:
            return {d} | fact1(n // d, d)
    return {n}


print(fact(34534534))
# print(get_divisors(17))

# cnt = 0
# for num in range(11_780_293_335, 10 ** 20):
#     prime_divisors = sorted(x for x in get_divisors(num) if is_prime(x))
#     if len(prime_divisors) > 1:
#         M = prime_divisors[0] + prime_divisors[-1]
#         if M > 85_000 and is_prime(M) and str(M).count('67') == 1:
#             print(num, M)
#             cnt += 1
#     if cnt == 5:
#         break

# cnt = 0
# for num in range(11_780_293_335, 10 ** 20):
#     prime_divisors = sorted(fact(num))
#     if len(prime_divisors) > 1:
#         M = prime_divisors[0] + prime_divisors[-1]
#         if M > 85_000 and len(fact(M)) == 1 and str(M).count('67') == 1:
#             print(num, M)
#             cnt += 1
#     if cnt == 5:
#         break