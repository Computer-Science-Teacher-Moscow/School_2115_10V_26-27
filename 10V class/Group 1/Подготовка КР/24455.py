# from itertools import product
#
# word = ''.join(sorted('ТВОРИЛКА'))
#
# sm = 0
# for i, pr in enumerate(product(word, repeat=6), 1):
#     w = ''.join(pr)
#     if w in ('КИРИЛЛ', 'ВИКТОР'):
#         sm += i
# print(sm)

from itertools import product

word = ''.join(sorted('ТВОРИЛКА'))

sm = 0
i = 0
for pr in product(word, repeat=6):
    w = ''.join(pr)
    i += 1
    if w in ('КИРИЛЛ', 'ВИКТОР'):
        sm += i
print(sm)