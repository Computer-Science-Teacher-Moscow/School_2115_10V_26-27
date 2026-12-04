with open('3_5_3.csv') as file:
    cnt = 0
    for s in file:
        l = sorted(map(int, s.split()))
        if l[-1] < sum(l[:-1]) and len(set(l)) == 3:
            cnt += 1
print(cnt)
