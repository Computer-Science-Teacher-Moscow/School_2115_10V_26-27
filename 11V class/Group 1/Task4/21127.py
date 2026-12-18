from itertools import combinations, product, repeat


def fano(a: str, b: str) -> bool:
    return a[:len(b)] != b[:len(a)]


codes = {'Л': '11', 'А': '00'}
free = [''.join(pr) for l in range(1, 6) for pr in product('01', repeat=l) if all(fano(a, ''.join(pr)) for a in codes.values())]

mn = float('inf')
# print(free)

for comb in combinations(free, 5):
    print(comb)
    if all(fano(a, b) for a, b in combinations(comb, 2)):
        codes['К'], codes['У'], codes['Б'], codes['И'], codes['Н'] = comb
        sm = sum(len(codes[ch]) for ch in 'КЛУБНИКА')
        mn = min(mn, sm)
print(mn)
