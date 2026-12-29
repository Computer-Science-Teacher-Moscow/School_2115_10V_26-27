from fnmatch import fnmatch

mask = '21?5846*?'

for n in range(2025, 10**10+1, 2025):
    if fnmatch(str(n), mask):
        print(n, n // 2025)