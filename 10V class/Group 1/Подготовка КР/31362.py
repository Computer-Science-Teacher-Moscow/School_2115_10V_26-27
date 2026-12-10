# from functools import lru_cache
#
#
# @lru_cache(10)
# def f(n):
#     if n == 1: return 1
#     return (n + 1) * f(n - 1)
#
#
# for i in range(1, 42039): f(i)
# print((f(42038) + 3 * f(42037)) / f(42036))


def f(n):
    if n == 42036: return 87687969876
    return (n + 1) * f(n - 1)


print((f(42038) + 3 * f(42037)) // f(42036))