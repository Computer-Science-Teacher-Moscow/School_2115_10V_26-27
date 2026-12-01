# https://education.yandex.ru/ege/inf/task/b80ac3ae-dc8c-4644-9546-9ee95de32b59


from ipaddress import ip_network

net = ip_network('168.24.71.19/255.255.252.0', 0)
print(net[0])

