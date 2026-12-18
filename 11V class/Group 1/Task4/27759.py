from itertools import combinations, product, repeat


def fano(a: str, b: str) -> bool:
    return a[:len(b)] != b[:len(a)]

codes = {'Р': '1','Н': '01'}
free = [''.join(pr) for l in range(1, 6) for pr in product('01', repeat=l) if all(fano(a, ''.join(pr)) for a in codes.values())]

mn = float('inf')
# print(free)

for comb in combinations(free, 4):
    if all(fano(a, b) for a, b in combinations(comb, 2)):
        codes['К'],codes['И'],codes['С'],codes['А'] = comb
        sm = sum(len(codes[ch]) for ch in 'КАРАСИК')
        mn = min(mn, sm)
print(mn)
