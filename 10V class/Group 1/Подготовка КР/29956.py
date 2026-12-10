def num_base3(n):
    res = []
    if n == 0: return '0'
    while n:
        r = n % 3
        res.append(str(r))
        n //= 3
    return ''.join(res[::-1])


# def num_base3_1(n):
#     s = ''
#     if n == 0: return '0'
#     while n:
#         s = str(n % 3) + s
#         n //= 3
#     return s

def get_r(n):
    r = num_base3(n)
    if n % 3 == 0:
        r = '1' + r + '02'
    else:
        r += num_base3((n % 3) * 5)
    return int(r, 3)

# print(get_r(11))
# print(get_r(12))

for N in range(1, 100000):
    R = get_r(N)
    if R >= 177:
        print(N)
        break
