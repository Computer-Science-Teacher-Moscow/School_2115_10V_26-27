from itertools import permutations, combinations

with open('3_6_4.csv') as file:
    sm = 0
    for i, s in enumerate(file, 1):
        l = sorted(map(int, s.split()))
        l_rep_3 = [x for x in l if l.count(x) == 3]
        l_rep_2 = [x for x in l if l.count(x) == 2]
        if len(set(l_rep_3)) == 1 and len(set(l_rep_2)) == 2:
            print(l, l[:4])
            print(*(sum(pr) % 2 != 0 for pr in combinations(l[:4], 2)))
            if sum(sum(pr) % 2 != 0 for pr in combinations(l[:4], 2)) == 4:
                sm += sum(l)
print(sm)
