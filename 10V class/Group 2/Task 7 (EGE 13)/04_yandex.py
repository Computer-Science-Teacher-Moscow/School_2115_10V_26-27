# https://education.yandex.ru/ege/inf/task/40ae2f15-88f6-4fd8-9283-20dd6dea3d48

from ipaddress import ip_address, ip_network

net = ip_network('189.163.226.71/255.255.255.240', 0)
print(net[0])
# print(sum(int(x) for x in str(net[0]).split('.')))