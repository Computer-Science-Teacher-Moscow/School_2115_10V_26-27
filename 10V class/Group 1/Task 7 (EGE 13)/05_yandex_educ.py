# https://education.yandex.ru/ege/inf/task/107063cb-939e-4120-bcda-122ea21c55cb

from ipaddress import ip_network

net = ip_network('68.203.243.87/255.255.224.0', 0)

print(net[-2])


