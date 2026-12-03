# https://education.yandex.ru/ege/inf/task/87d3e706-da9a-4f6e-ad32-8522b8d0eb5b

from ipaddress import ip_network

net = ip_network('168.24.71.19/255.255.252.0', 0)

print(net[0])


