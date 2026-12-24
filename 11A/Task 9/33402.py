with open('33402.txt') as file:
    cnt = 0
    for s in file:
        # l = sorted(map(int, s.split()))
        l = sorted(int(x) for x in s.split())
        l_rep_2 = [x for x in l if l.count(x) == 2]
        l_fr = [x for x in l if l.count(x) == 1]
        if len(set(l_rep_2)) == 2 and len(l_fr) == 3:
            if (l_fr[0] + l_fr[-1]) / 2 < l_rep_2[-1]:
                cnt += 1
                print(*l)
print('----' * 5)
print(cnt)