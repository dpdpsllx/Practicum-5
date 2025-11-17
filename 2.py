import turtle
import math
xc = float(input())
yc = float(input())
r = float(input())
x = float(input())
y = float(input())
d = math.sqrt((x - xc)**2 + (y - yc)**2)

if d == r:
    text = "Точка на окружности"
elif d < r:
    text = "Точка внутри окружности"
else:
    text = "Точка вне окружности"

turtle.speed(0)
turtle.hideturtle()
turtle.penup()
turtle.goto(xc, yc - r)
turtle.pendown()
turtle.circle(r)
turtle.penup()
turtle.goto(x, y)
turtle.dot(10, "red")
turtle.goto(xc, yc - r - 30)
turtle.color("red")
turtle.write(text)
turtle.done()
