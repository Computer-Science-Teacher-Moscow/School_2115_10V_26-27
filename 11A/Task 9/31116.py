with open('9_31116.csv') as file:
    for s in file:
        # l = sorted(map(int, s.split()))
        l = sorted(int(x) for x in s.split())
        if len(set(l)) == 5 and 2 * (l[0] + l[-1]) > sum(l[1:-1]):
            print(sum(l))
            break