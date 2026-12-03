# https://education.yandex.ru/ege/inf/task/0b191158-f1ee-4fb4-a2c3-bd4c0cf3e9ce

from ipaddress import ip_address, ip_network

net = ip_network('75.109.133.149/255.192.0.0', 0)
print(net[0])
print(sum(int(x) for x in str(net[0]).split('.')))