from statistics import mean

with open('3_5_5.csv') as file:
    cnt = 0
    for s in file:
        l = sorted(map(int, s.split()))
        l_rep_2 = [x for x in l if l.count(x) == 2]
        l_fr = [x for x in l if l.count(x) == 1]
        if len(set(l_rep_2)) == 2 and len(l_fr) == 2 and mean((l[0], l[-1])) > mean(l[1:-1]):
            cnt += 1
print(cnt)
