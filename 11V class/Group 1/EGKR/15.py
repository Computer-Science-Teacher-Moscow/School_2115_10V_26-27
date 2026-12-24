def f(x):
    P = 42 <= x <= 69
    Q = 15 <= x <= 76
    A = a1 <= x <= a2
    return (not ((not P and Q) <= ((not A) <= P))) <= (not Q)


ox = [dx for x in (42, 69, 15, 76) for dx in (x - 0.0001, x, x + 0.0001)]

res = []
for a1 in ox:
    for a2 in ox:
        if a1 <= a2 and all(f(x) for x in ox):
            res.append(a2 - a1)
print(round(min(res)))
