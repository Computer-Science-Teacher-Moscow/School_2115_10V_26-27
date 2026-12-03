with open('3_4_4.csv') as file:
    cnt = 0
    for s in file:
        l = sorted(map(int, s.split()))
        if len(set(l)) == len(l) and 2 * (l[0] + l[-1]) >= sum(l[1:-1]):
            cnt += 1
print(cnt)
