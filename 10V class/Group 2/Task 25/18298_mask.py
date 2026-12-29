from fnmatch import fnmatch
from re import fullmatch

mask = '1592[02468]*6[0-9]8'

for n in range(1996, 10**10+1, 1996):
    if fullmatch(mask, str(n)):
        print(n, n // 1996)