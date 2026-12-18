# from functools import lru_cache
# from fractions import Fraction
#
# @lru_cache(5000)
# def f(n):
#     if n < 355: return 357 * n
#     return (n - 33) * f(n - 67)
#
# for i in range(354, 676768): f(i)
#
# # print(str((f(676767) // 61 - 67067 * f(676633)) // f(676566))[-10:])
# print((Fraction(f(676767) , 61) - 67067 * f(676633)) // f(676566))

# def f(n):
#     print(f'f({n})')
#     if n == 676566: return 27657676
#     return (n - 33) * f(n - 67)
#
# print((f(676767) // 61 - 67067 * f(676633)) // f(676566))