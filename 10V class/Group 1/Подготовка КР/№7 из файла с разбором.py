from ipaddress import ip_network, ip_address

ip_host1 = ip_address('167.77.194.47')
ip_host2 = ip_address('167.77.194.37')
ip_host3 = ip_address('167.77.200.25')


cnt = 0
for mask in range(33):
    net1 = ip_network(f'{ip_host1}/{mask}', 0)
    net2 = ip_network(f'{ip_host2}/{mask}', 0)
    net3 = ip_network(f'{ip_host3}/{mask}', 0)
    if net1 == net2 and net1 != net3 and net1[0] < ip_host1 < net1[-1] and net1[0] < ip_host2 < net1[-1] and net3[0] < ip_host3 < net3[-1]:
        print(net1.netmask)
        cnt += 1
print(' --- ' * 10)
print(cnt)



