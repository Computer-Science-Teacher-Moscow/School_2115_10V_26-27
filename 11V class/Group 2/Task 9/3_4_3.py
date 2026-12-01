with open('3_4_3.csv') as file:
    cnt = 0
    for s in file:
        l = sorted(int(x) for x in s.split())
        if l[-1] < sum(l[:-1]) and l[0] + l[-1] == l[1] + l[2]:
            cnt +=1
            print(*l)
print('-' * 10)
print(cnt)
