# https://education.yandex.ru/ege/inf/task/11ed12f4-9275-4ed0-814c-77afcfe165c4
from ipaddress import ip_address, ip_network

net = ip_network('123.206.97.128/255.255.255.224', 0)
cnt = 0
for ip in net:
    ip = f'{ip:b}'
    if ip[-3:] in ('101', '010'):
        cnt += 1
print(cnt)