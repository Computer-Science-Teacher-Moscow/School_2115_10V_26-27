# https://education.yandex.ru/ege/inf/task/5892806e-4cce-44f5-8031-b8b7be653bfe

from ipaddress import ip_network, ip_address

ip_host = ip_address('117.191.138.37')
ip_net = ip_address('117.191.136.0')
for mask in range(1, 33):
    net = ip_network(f'117.191.138.37/{mask}', 0)
    if net.network_address == ip_net:
        print(net.with_netmask)



