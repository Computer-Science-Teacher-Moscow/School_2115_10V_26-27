from itertools import combinations, product


def fano(a, b):
    return a[:len(b)] != b[:len(a)]


codes = {'А': '00', 'К': '110', 'Т': '010'}
free = [''.join(pr) for l in range(1, 7) for pr in product('01', repeat=l) if all(fano(a, ''.join(pr)) for a in codes.values())]

mn = 10 ** 10
for comb  in combinations(free, 4):
    if all(fano(a, b) for a, b in combinations(comb, 2)):
        codes['М'],codes['Е'],codes['И'],codes['Я'] = comb
        sm  = sum(len(codes[ch]) for ch in 'МАТЕМАТИКА')
        mn = min(mn, sm)
print(mn)

# 26