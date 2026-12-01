# https://education.yandex.ru/ege/inf/task/8d934235-8255-4347-b429-abc655c58790

from ipaddress import ip_network

net = ip_network('136.36.240.16/255.255.255.248')

cnt = 0
for ip in net:
    ip = f'{ip:b}'
    if '101' not in ip:
        cnt += 1
print(cnt)