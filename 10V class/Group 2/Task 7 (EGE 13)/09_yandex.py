# https://education.yandex.ru/ege/inf/task/8cabd46a-2193-441f-b07b-64a2bdf117a5
from ipaddress import ip_address, ip_network

net = ip_network('95.112.224.0/255.255.255.128', 0)
cnt = 0
for ip in net:
    ip = f'{ip:b}'
    if ip[-8:] == ip[-8:][::-1]:
        cnt += 1
print(cnt)

