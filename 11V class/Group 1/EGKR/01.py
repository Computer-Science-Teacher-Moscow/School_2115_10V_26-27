from itertools import permutations

table = '1238 214 3167 4258 547 6378 7356 8146'
graph = 'AEF BDHG CFG DEFB EADH FADC GHBC HEBG'

print(*'12345678')
graph = {x[0]: set(x[1:]) for x in graph.split()}

for per in permutations('ABCDEFGH'):
    new_graph = table
    for x, y in zip('12345678', per):
        new_graph = new_graph.replace(x, y)
    new_graph = {x[0]: set(x[1:]) for x in new_graph.split()}
    if new_graph == graph:
        print(*per)
# 26