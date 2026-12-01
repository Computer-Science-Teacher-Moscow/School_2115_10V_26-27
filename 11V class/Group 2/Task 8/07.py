from itertools import product, repeat
from itertools import permutations

word = ''.join(sorted('КОФЕ', reverse=False))
print(word)

for i, pr in enumerate(product(word, repeat=5), 1):
    w = ''.join(pr)
    if w.count('О') == 1 and all('О' + x[0] not in w and x[0] + 'О' not in w for x in permutations('КФ', 1)):
        print(i, w)


