from ipaddress import ip_network, ip_address

ip_host = ip_address('221.142.14.0')
ip_net = ip_address('221.142.0.0')

cnt = 0
for mask in range(33):
    net = ip_network(f'{ip_host}/{mask}', 0)
    if ip_net == net[0] and net.num_addresses-2 > 8000:
        print(net.with_netmask, net.num_addresses-2)
        cnt +=1
print('---' * 5)
print(cnt)
