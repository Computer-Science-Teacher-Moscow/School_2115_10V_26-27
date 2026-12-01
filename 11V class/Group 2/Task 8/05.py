from itertools import product, repeat

word = ''.join(sorted('АОУ', reverse=True))
print(word)

for i, pr in enumerate(product(word, repeat=5), 1):
    w = ''.join(pr)
    if i == 240:
        print(i, w)
        break

