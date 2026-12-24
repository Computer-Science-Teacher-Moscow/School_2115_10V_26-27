from string import printable as alf

alf = alf[:23].upper()

for x in alf:
    if (expr:=int(f'14353{x}17', 23) + int(f'137{x}21', 23)) % 22 == 0:
        print(expr // 22)
        break