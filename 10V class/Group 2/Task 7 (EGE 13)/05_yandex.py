# https://education.yandex.ru/ege/inf/task/0dcf0267-4db7-4ea9-a7bf-e658bf8bac3a
from ipaddress import ip_address, ip_network

net = ip_network('189.163.226.71/255.255.248.0', 0)
print(net.num_addresses-2)
# print(sum(int(x) for x in str(net[0]).split('.')))