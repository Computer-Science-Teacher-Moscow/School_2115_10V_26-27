with open('3_4_5.csv') as file:
    for s in file:
        l = sorted([int(x) for x in s.split()])
        l_rep_2 = [x for x in l if l.count(x) == 2]
        l_fr = [x for x in l if l.count(x) == 1]
        if len(set(l_rep_2)) == 2 and len(l_fr) == 3 and l[-1] not in l_rep_2:
            print(sum(l))
            break

