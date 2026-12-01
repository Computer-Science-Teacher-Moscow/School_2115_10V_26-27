from itertools import product, repeat

word = ''.join(sorted('СОЛНЦЕ'))
print(word)

for i, pr in enumerate(product(word, repeat=6), 1):
    w = ''.join(pr)
    if i % 2 and w[0] not in 'ЦН' and w.count('Ц') == 1  and w.count('Н') == 1:
        print(i, w)

