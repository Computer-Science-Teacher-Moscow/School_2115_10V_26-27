# https://education.yandex.ru/ege/inf/task/7f880fb9-5b2c-4eed-9111-2b82c26da194

from ipaddress import ip_network

net = ip_network('10.112.0.0/255.248.0.0', 0)

cnt = 0
for ip in net:
    ip = f'{ip:b}'
    if ip.count('1') % 3 == 0:
        cnt += 1
print(cnt)


