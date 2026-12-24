n = 5 * 1296 ** 2021 - 4 * 216 ** 2022 + 3 * 36 ** 2023 - 2 * 6 ** 2024 - 2025
n = 3423345634
cnt_even = 0
while n:
    print(divmod(n, 36), n // 36, n % 36)
    n, r = divmod(n, 36)
    if r % 2 == 0: cnt_even +=1
print(cnt_even)

