from ipaddress import ip_network
from time import process_time

net = ip_network('137.142.233.95/255.255.255.128', 0)
print(str(net[-2]).replace('.', ''))
