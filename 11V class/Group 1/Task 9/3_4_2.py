with open('3_4_2.txt') as file:
    cnt = 0
    for s in file:
        l = sorted(map(int, s.split()))
        if (l[-1] + l[0]) ** 2 > sum(x ** 2 for x in l[1:-1]):
            cnt += 1
print(cnt)