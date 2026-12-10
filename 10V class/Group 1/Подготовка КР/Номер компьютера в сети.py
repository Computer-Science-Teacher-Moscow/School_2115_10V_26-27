# from ipaddress import ip_network, ip_address
#
# net = ip_network('156.132.15.138/255.255.252.0',0)
# ip_host = ip_address('156.132.15.138')
#
# for i, ip in enumerate(net):
#     if ip_host == ip:
#         print(i)
#         break

from ipaddress import *
num=0
net=ip_network('156.132.15.138/255.255.252.0',0)
for ip in net:

    print(num,ip)
    num+=1