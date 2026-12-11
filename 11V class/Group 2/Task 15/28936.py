def f(x, y):
    return (x * y < A) or (5 * x < y) or (486 <= x)

for A in range(1176100, 2000000, 1):
    if all(f(x, y) for x in range(0, 1000) for y in range(0, 10000)):
        print(A)
        break
