# https://education.yandex.ru/ege/inf/task/1ccbbaa1-306e-40fd-938a-5a219f70f4b2

from ipaddress import ip_network, ip_address

ip_host1 = ip_address('118.187.59.255')
ip_host2 = ip_address('118.187.65.115')
for mask in range(32, 0, -1):
    # net1 = ip_network(f'{ip_host1}/{mask}', 0)
    net1 = ip_network(f'118.187.59.255/{mask}', 0)
    # net2 = ip_network(f'{ip_host2}/{mask}', 0)
    net2 = ip_network(f'118.187.65.115/{mask}', 0)
    if net1 != net2 and net1[0] < ip_host1 < net1[-1] and net2[0] < ip_host2 < net2[-1]:
        print(mask)
        # break

# 118.187.59.255/255.255.240.0
# 118.187.59.255/20


