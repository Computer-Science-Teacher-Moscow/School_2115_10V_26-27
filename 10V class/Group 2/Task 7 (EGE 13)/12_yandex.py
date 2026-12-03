# https://education.yandex.ru/ege/inf/task/bc025b29-5204-4401-bee3-8b880a428d2b
from ipaddress import ip_address, ip_network

ip_host = ip_address('174.213.57.95')
ip_net = ip_address('174.213.0.0')


cnt = 0
for mask in range(2, 33, 2):
    net = ip_network(f'{ip_host}/{mask}', 0)
    print(net, mask)
    if net[0] == ip_net and net[0] < ip_host < net[-1]:
        cnt += 1
print(cnt)
