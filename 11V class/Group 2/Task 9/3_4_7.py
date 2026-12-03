from statistics import mean

with open('3_4_7.csv') as file:
    cnt = 0
    for s in file:
        l = list(map(int, s.split()))
        l_rep_2 = [x for x in l if l.count(x) == 2]
        l_fr = [x for x in l if l.count(x) == 1]
        print(l_rep_2, l_fr)
        if len(set(l_rep_2)) == 2 and len(l_fr) == 3 and mean(l_rep_2) < mean(l):
            cnt += 1
print(cnt)

