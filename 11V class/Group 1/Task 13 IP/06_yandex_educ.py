# https://education.yandex.ru/ege/inf/task/6c7fa5a4-f36b-4599-bac5-09a8e7b2b360
from ipaddress import ip_network, ip_address

net = ip_network('190.202.83.62/255.255.252.0', 0)
print(net[1])
print(net[-2])
print(sum(int(x) for x in str(net[1]).split('.'))+ sum(int(x) for x in str(net[-2]).split('.')))

# 1202

