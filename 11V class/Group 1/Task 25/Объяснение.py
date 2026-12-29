# Функция на проверку простоты числа
def is_prime(n:int) -> bool:
    return n > 1 and all(n % d != 0 for d in range(2, int(n ** 0.5) + 1))

# Функция находения делителей числа
def get_divisors(n:int) -> set:
    # divisors = {1, n} # когда нужны все делители, включая единицу и само чило
    divisors = set() # когда не нужны 1 и само чило, т.е. находим тривиальные делители.
    for d in range(2, int(n ** 0.5) + 1):
        if n % d == 0:
            divisors.add(d)
            divisors.add(n // d)
            # divisors | {d, n // d} # вариант добавить два делителя одной строкой
    return divisors

# Функция факторизации (раложения) числа на простые множители
def fact(n: int, p=2) -> list:
    for d in range(p, int(n ** 0.5) + 1):
        if n % d == 0:
            return [d] + fact(n // d, d)
    return [n]


print(fact(17))
print(fact(10))
print(fact(64))


# print(is_prime(17))
# print(is_prime(10))
# print(bool(get_divisors(17)))
# print(get_divisors(17))
# print(bool(sorted(get_divisors(64))))