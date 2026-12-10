# from itertools import product
#
# cnt = 0
# for pr in product('0123456', repeat = 5):
#     w = ''.join(pr)
#     if w[0] != '0' and w.count('6') == 1 and '00' not in w and '11' not in w and '22' not in w and '33' not in w and '44' not in w and '55' not in w and '66' not in w:
#         cnt += 1
#         print(w)
# print('----' * 3)
# print(cnt)

from itertools import product

cnt = 0
for pr in product('0123456', repeat = 5):
    w = ''.join(pr)
    if w[0] != '0' and w.count('6') == 1 and all(x * 2 not in w for x in '0123456'):
        cnt += 1
        print(w)
print('----' * 3)
print(cnt)
