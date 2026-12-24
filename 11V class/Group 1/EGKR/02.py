from itertools import permutations, product

def f(x, y, w, z):
    return ((x or w) <= y) or (w == z) or y

for a1,a2,a3,a4 in product((0,1), repeat=4):
    table = ((1,0, a1, a2), (a3, 1,1,0), (1, a4,1,0))
    if len(set(table)) == 3:
        for per in permutations('xywz'):
            if [f(**dict(zip(per, row))) for row in table] == [0,0,0]:
                print(*per, sep='')
