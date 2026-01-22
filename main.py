import turtle
from random import *
import sys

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
    

while True:
    # print('1.Grow flower - 1\n2.Exit - 0\n->: ')
    answer = input('1.Grow flower - 1\n2.Exit - 0\n->: ')
    if answer == '1':
        xandy = input('Write the coordinates of the flower separated by a space.\n->: ')
        xandy_2 = xandy.split()
        ln = input('Write down the growth of the flower.\n->: ')
        color = input('Write the color of the flower in words or HEX.\n->: ')
        create_flower(int(xandy_2[0]), int(xandy_2[1]), int(ln), color)
    if answer == '0':
        sys.exit()
        