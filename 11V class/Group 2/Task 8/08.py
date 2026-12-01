from itertools import product, repeat

word = ''.join(sorted('ФАВОРИТ', reverse=False))
print(word)

cnt = 0
for i, pr in enumerate(product(word, repeat=7), 1):
    w = ''.join(pr)
    if i % 2 and not w.startswith('ТРИО') and not w.endswith('ТРИО') and 'ТРИО' in w:
        cnt+=1

print(cnt)
