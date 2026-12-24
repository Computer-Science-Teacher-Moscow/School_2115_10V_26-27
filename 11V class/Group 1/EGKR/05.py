def get_r(n):
    r = f'{n:b}'
    if not r.count('1') % 2:
        r += '0'
        r = '11' + r[2:]
    else:
        r += '1'
        r = '10' + r[2:]
    return int(r, 2)

# print(get_r(9))
# print(get_r(8))

for N in range(1, 10000):
    if get_r(N) > 231:
        print(N)
        break
# 85