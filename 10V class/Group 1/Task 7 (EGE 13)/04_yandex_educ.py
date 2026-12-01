# https://education.yandex.ru/ege/inf/task/107063cb-939e-4120-bcda-122ea21c55cb


from ipaddress import ip_network

net = ip_network('129.87.65.133/255.255.255.192', 0)

print(net.num_addresses - 3)


