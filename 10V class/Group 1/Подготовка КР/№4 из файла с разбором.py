from ipaddress import ip_network, ip_address

ip_host1 = ip_address('200.154.190.12')
ip_host2 = ip_address('200.154.184.0')

for mask in range(33):
    net1 = ip_network(f'{ip_host1}/{mask}', 0)
    net2 = ip_network(f'{ip_host2}/{mask}', 0)
    if net2 == net1 and net1[0] < ip_host1 < net1[-1] and net1[0] < ip_host2 < net1[-1]:
        print(net1, mask)



