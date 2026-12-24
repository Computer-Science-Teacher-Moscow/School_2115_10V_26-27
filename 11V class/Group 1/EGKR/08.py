from itertools import product

last_i = 0
for i, pr in enumerate(product(sorted('КАЧЕЛИ'), repeat = 6), 1):
    w = ''.join(pr)
    if i % 2 == 0 and w[0] not in 'ЧЛ' and w.count('И') == 1 and w.count('Л') == 2:
        last_i = i
        print(i, w)
print('---' * 5)
print(last_i)

# 30834