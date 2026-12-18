from turtle import *

tracer(0)
r = 20
screensize(5000, 5000)
lt(90)
pencolor('black')
pensize(4)
for _ in range(4):
    fd(28 * r)
    rt(90)
    fd(26 * r)
    rt(90)
up()
fd(8 * r)
rt(90)
fd(7 * r)
lt(90)
down()
pencolor('green')
for _ in range(4):
    fd(67 * r)
    rt(90)
    fd(98 * r)
    rt(90)

up()
for x in range(-50, 50):
    for y in range(-50, 50):
        goto(x * r, y * r)
        dot(5, 'pink')
update()
done()
