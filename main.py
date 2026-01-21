import turtle
from random import *

t = turtle.Turtle()
t.screen.bgcolor('green')
t.screen.title("Grow_flowers!")                    
t.screen.setup(width=1000, height=700)   
k = 21
t.hideturtle()
t.speed(0)
def create_flower(x, y, ln, color):
    green = '#186318'
    yellow = '#ffff00'
    def pixel(x, y, color):
        t.color(color)
        t.shape('square')
        t.up()
        t.goto(x, y)
        t.down()
        t.stamp()
    for _ in range(ln):
        pixel(x, y, green)
        y += k
    pixel(x, y, color)
    y += k
    pixel(x, y, yellow)
    y += k
    pixel(x, y, color)
    y -= k
    x += k
    pixel(x, y, color)
    x -= (k*2)
    pixel(x, y, color)
    


# create_flower(0, 0, 5, '#ff0000')
# create_flower(-100, 0, 3, "#ee00ff")
# create_flower(100, -20, 9, "#00c8ff")
# create_flower(-100, 0, 1, "#3b2342")


for _ in range(50):
    create_flower(randint(-400, 400), randint(-350, 350), randint(2, 10), '#ff0000')
turtle.done()