# https://education.yandex.ru/ege/inf/task/ebdb9a1e-1e94-4af0-8ce6-003009385c7d

from ipaddress import ip_network, ip_address
ip_net = ip_address('172.16.8.0')
ip_host = ip_address('117.191.138.37')
mask = ip_address('255.255.252.0')
f = f'{mask:b}'
print(f)
# 16

