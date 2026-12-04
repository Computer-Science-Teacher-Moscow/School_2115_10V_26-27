with open('3_5_6.csv') as file:
    cnt = 0
    for s in file:
        l = sorted(map(int, s.split()))
        l_rep_3 = [x for x in l if l.count(x) == 3]
        l_fr = [x for x in l if l.count(x) == 1]
        if len(set(l_rep_3)) == 1 and len(l_fr) == 3 and sum(x for x in l_rep_3) ** 2 > sum(x for x in l_fr) ** 2:
            cnt += 1
print(cnt)
