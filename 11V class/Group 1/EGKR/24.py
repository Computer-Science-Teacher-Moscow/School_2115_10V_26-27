# with open('24_33415.txt') as file:
#     s = file.readline()
# print((ls:=len(s)))
#
# r = l = cnt_BC = 0
#
# mn = 10000000
# for r in range(1, ls):
#     if s[r-1] + s[r] == 'BC': cnt_BC += 1
#     while cnt_BC >= 3000:
#         if s[l] + s[l+1] == 'BC': cnt_BC -= 1
#         l += 1
#         if cnt_BC == 3000:
#             mn = min(mn, r - l + 1)
# print(mn)

with open('24_33415.txt') as file:
    s = file.readline()
print((ls:=len(s)))

r = l = cnt_BC = 0
mn = 0
for r in range(1, ls):
    if s[r-1] + s[r] == 'BC': cnt_BC += 1
    while cnt_BC > 3000:
        if s[l] + s[l+1] == 'BC': cnt_BC -= 1
        l += 1
    if cnt_BC == 3000:
        mn = max(mn, r - l + 1)
print(mn)