with open('3_4_2.txt') as file:
    cnt = 0
    for s in file:
        l = sorted(int(x) for x in s. split())
        if (l[0] + l[-1]) ** 2 > sum(x ** 2 for x in l[1:-1]):
            cnt += 1
print(cnt)