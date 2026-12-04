with open('3_5_2.csv') as file:
    cnt = 0
    for s in file:
        l = sorted(map(int, s.split()))
        if l[0] ** 3 > 3 * l[1] * l[2]:
            cnt += 1
print(cnt)
