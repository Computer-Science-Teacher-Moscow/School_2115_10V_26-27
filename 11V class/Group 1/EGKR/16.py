from functools import lru_cache


@lru_cache(10)
def f(n):
    if n <= 2: return 2
    return f(n-1) +f(n-2) + n * (-1) ** n

for i in range(2, 2034): f(i)

print(f(2034) - f(2033) - f(2031) - f(2030))
