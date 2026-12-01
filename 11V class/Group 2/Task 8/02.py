from itertools import product, repeat

word = ''.join(sorted('АКЦЕНТ'))
print(word)

for i, pr in enumerate(product(word, repeat=5), 1):
    w = ''.join(pr)
    if i % 2 == 0 and w[0] not in 'АКЕ' and w.count('Т') >= 1:
        print(i, w)
        break
