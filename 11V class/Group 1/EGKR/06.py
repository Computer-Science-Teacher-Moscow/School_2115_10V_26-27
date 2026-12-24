from turtle import *

lt(90)
tracer(0)
r = 20
for _ in range(8):
    fd(16 * r)
    rt(90)
    fd(21 * r)
    rt(90)
up()
fd(8 * r)
rt(90)
fd(8 * r)
lt(90)
down()
for _ in range(8):
    fd(53 * r)
    rt(90)
    fd(71 * r)
    rt(90)

up()
for x in range(-50, 50):
    for y in range(-50, 50):
        goto(x * r, y * r)
        dot(5, 'white')
update()
done()
# 104
