# https://education.yandex.ru/ege/inf/task/5cdf6ce1-f623-4b16-b55c-e7b0b4b6cb59

from ipaddress import ip_address, ip_network

net = ip_network('205.99.68.249/255.255.248.0', 0)
print(net[-2])
# print(sum(int(x) for x in str(net[0]).split('.')))