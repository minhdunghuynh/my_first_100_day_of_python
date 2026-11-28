from turtle import Turtle, Screen
from random import randint

turtle = Turtle()
screen = Screen()
screen.colormode(255)
turtle.shape("turtle")
side = 3

while side <= 10:

    red_coordinate = randint(0, 255)
    green_coordinate = randint(0, 255)
    blue_coordinate = randint(0, 255)
    turtle.pencolor((red_coordinate, green_coordinate, blue_coordinate))

    for time in range(side):
        turtle.right(360 / side)
        turtle.forward(100)
    side += 1

screen = Screen()
screen.exitonclick()