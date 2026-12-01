# https://education.yandex.ru/ege/inf/task/7716d47e-5ae1-40c3-b574-1890959a779e

from ipaddress import ip_network, ip_address

ip_host = ip_address('10.15.179.18')
net = ip_network(f'{ip_host}/255.255.254.0', 0)
print(net[-2])
print(sum(int(x) for x in str(net[-2]).split('.'))) # Как вариатн для ответа

