# https://education.yandex.ru/ege/inf/task/3666672f-e64c-45dd-ab32-2fcf7b75b083
from ipaddress import ip_address, ip_network

net = ip_network('112.208.0.0/255.255.128.0', 0)

cnt = 0
for ip in net:
    ip = f'{ip:b}'
    if ip.count('1') % 11 == 0:
        cnt += 1
print(cnt)

