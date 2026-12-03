# https://education.yandex.ru/ege/inf/task/55eb6106-1cbb-48f9-a825-311059edcb77
from ipaddress import ip_address, ip_network

ip_host = ip_address('20.24.110.42')
ip_net = ip_address('20.24.96.0')


for mask in range(1, 33):
    net = ip_network(f'{ip_host}/{mask}', 0)
    print(net, mask)
    if net[0] == ip_net and net[0] < ip_host < net[-1]:
        print(mask)
        break
