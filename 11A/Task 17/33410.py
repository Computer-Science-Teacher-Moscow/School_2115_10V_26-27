def is_4(n: int) -> bool:
    return 999 < abs(n) < 10000 and abs(n) % 10 == 4

with open('17_33410.txt') as file:
    a = list(map(int, file))
max_el_4zn_end4 = max(x for x in a if is_4(x))
print(a)
res = []
for tr in zip(a, a[1:], a[2:]):
    if sum(is_4(x) for x in tr) == 1 and (sm:=sum(tr)) > max_el_4zn_end4:
        res.append(sm)
print(len(res), max(res))
