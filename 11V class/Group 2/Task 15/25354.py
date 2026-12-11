def f(x, y):
    return (78125 != y + 4 * x) or (A > x) and (A > y)

pairs = [(x, 78125 - 4 * x) for x in range(1, 20000) if  78125 - 4 * x > 0]
print(pairs)



for A in range(1, 100000):
    if all(f(x, y) for x, y in pairs):
        print(A)
        break
