from statistics import mean

with open('3_5_7.csv') as file:
    last_i = 0
    for i, s in enumerate(file, 1):
        l = sorted(map(int, s.split()))
        l_rep_3 = [x for x in l if l.count(x) == 3]
        l_fr = [x for x in l if l.count(x) == 1]
        if len(set(l_rep_3)) == 2 and len(l_fr) == 1 and mean(l_rep_3) < l_fr[0]:
            last_i = i
print(last_i)
