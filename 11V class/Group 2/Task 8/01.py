from itertools import product, repeat

word = ''.join(sorted('ПРОБНИК'))
print(word)

for i, pr in enumerate(product(word, repeat=6), 1):
    w = ''.join(pr)
    if w.count('О') == 3 and len(set(w)) == 4:
        print(i, w)