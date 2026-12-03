# https://education.yandex.ru/ege/inf/task/11ed12f4-9275-4ed0-814c-77afcfe165c4
from ipaddress import ip_address, ip_network

net = ip_network('102.162.200.51/255.255.255.0', 0)
print(net[-2])

