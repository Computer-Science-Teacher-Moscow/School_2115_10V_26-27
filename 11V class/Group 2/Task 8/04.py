from itertools import product, repeat

word = ''.join(sorted('АКЛМНЯ'))
print(word)

cnt = 0
for i, pr in enumerate(product(word, repeat=5), 1):
    w = ''.join(pr)
    if w.startswith('МН'):
        print(i, w)
        cnt += 1
print('-------' * 5)
print(cnt - 2)

