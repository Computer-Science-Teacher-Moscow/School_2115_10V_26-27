from turtle import *

tracer(0)
r = 50
lt(90)
screensize(5000, 5000)

for _ in ra

up()
for x in range(-50,50):
    for y in range(-50,50):
        goto(x * r, y * r)
        dot(5, 'blue')
update()
done()