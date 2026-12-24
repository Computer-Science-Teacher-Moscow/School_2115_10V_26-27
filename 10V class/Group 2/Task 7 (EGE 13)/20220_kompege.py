from   ipaddress import ip_network, ip_address

ip_host = ip_address('111.233.75.16')
ip_net = ip_address('111.233.75.0')

for mask in range(1, 33):
    net = ip_network(f'{ip_host}/{mask}', 0)
    if net[0] == ip_net and net[0] < ip_host < net[-1]:
        print(net.with_netmask, net.num_addresses)
