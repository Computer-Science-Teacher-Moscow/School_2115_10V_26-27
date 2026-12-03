# https://education.yandex.ru/ege/inf/task/d8ca0667-b307-492b-902f-13aae0569d27

from ipaddress import ip_network

net = ip_network('128.224.31.192/255.255.255.192', 0)

cnt = 0
for ip in net:
    ip = f'{ip:b}'
    if (ip.count('0') ** 0.5).is_integer():
        cnt += 1
print(cnt)



