num = 7 ** 170 + 7 ** 100
for x in range(2030, 0, -1):
    n = num - x
    cnt_0 = 0
    while n:
        n, r = divmod(n, 7)
        if r == 0: cnt_0 +=1
    if cnt_0 == 70:
        print(x)
        break
