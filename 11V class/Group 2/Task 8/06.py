from itertools import product, repeat

word = ''.join(sorted('АБГОЩ', reverse=True))
print(word)

for i, pr in enumerate(product(word, repeat=6), 1):
    w = ''.join(pr)
    if w == 'ОБЩАГА':
        print(i, w)
        break

