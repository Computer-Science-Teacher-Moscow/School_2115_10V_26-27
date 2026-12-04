with open('3_5_1.csv') as file:
    cnt = 0
    for s in file:
        l = list(map(int, s.split()))
        if len(set(l)) == 1:
            cnt += 1
print(cnt)
