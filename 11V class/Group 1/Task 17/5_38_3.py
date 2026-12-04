with open('5_38_3.txt') as file:
    a = [int(x) for x in file]
max_el_4zn_end39 = max(x for x in a if 999 < abs(x) < 10000 and abs(x) % 100 == 39)
print(max_el_4zn_end39)
res = []
for pr in zip(a, a[1:]):
    if ((999 < abs(pr[0]) < 10000)^(999 < abs(pr[1]) < 10000)) and (sm:=sum(pr)) ** 2 <= max_el_4zn_end39 ** 2:
        print(pr)
        res.append(sm)
print(len(res), max(res))
