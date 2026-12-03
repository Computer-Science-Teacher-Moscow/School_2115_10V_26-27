# https://education.yandex.ru/ege/inf/task/8af0031b-c7bb-4851-99fc-cb95c119f27e

from ipaddress import ip_address, ip_network

ip_1 = ip_address('242.190.196.159')

for mask in range(32, 1, -1):
    net = ip_network(f'{ip_1}/{mask}', 0)
    if ip_1 in net and ip_1 != net[-1]:
        print(mask)
        break