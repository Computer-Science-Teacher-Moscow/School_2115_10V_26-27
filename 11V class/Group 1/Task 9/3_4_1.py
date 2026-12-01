def is_tiangle(a, b, c):
    # a, b, c = sorted((a, b, c))
    return a + b > c and a + c > b and b + c > a
    # return a + b > c

with open('3_4_1.txt') as file:
    cnt = 0
    for s in file:
        a, b, c = map(int, s.split())  # Вариатн 1
        # a, b, c = [int(x) for x in s.split()] # Вариант 2
        if is_tiangle(a, b, c):
            cnt += 1
print(cnt)