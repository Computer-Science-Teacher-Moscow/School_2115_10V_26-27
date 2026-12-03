# https://education.yandex.ru/ege/inf/task/e87585de-16d3-4789-8f37-1bb225ea39b9
from ipaddress import ip_address, ip_network

net = ip_network('123.222.111.192/255.255.255.192', 0)
cnt = 0
for ip in net:
    ip = f'{ip:b}'
    if ip[-8:].count('1') % 3 != 0:
        cnt += 1
print(cnt)

