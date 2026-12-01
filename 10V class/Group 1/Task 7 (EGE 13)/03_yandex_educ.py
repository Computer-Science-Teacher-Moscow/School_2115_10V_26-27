# https://education.yandex.ru/ege/inf/task/946e0f2d-56db-4fe1-aa6a-94cd603ea823


from ipaddress import ip_network

net = ip_network('195.102.65.64/255.255.255.192', 0)

cnt = 0
for ip in net:
    ip = f'{ip:b}'
    if ip[-8:].count('1') == ip[-8:].count('0'):
        cnt +=1
print(cnt)


