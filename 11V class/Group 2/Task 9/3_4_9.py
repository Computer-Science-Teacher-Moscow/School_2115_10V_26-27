from statistics import mean

with open('3_4_9.csv') as file:
    last_i = 0
    for i,s in enumerate(file, 1):
        l = list(map(int, s.split()))
        l_rep_3 = [x for x in l if l.count(x) == 3]
        l_fr = [x for x in l if l.count(x) == 1]
        if len(set(l_rep_3)) == 1 and len(l_fr) == 3 and l_rep_3[0] > mean(l_fr):
            last_i = i
print(last_i)

