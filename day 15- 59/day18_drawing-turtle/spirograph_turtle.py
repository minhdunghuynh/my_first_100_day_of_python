from turtle import Turtle, Screen
from random import randint

turtle = Turtle()
screen = Screen()
screen.colormode(255)
turtle.shape("turtle")
turtle.speed("fastest")

heading_angle = 20
for number_of_circle in range(150):
    red_coordinate = randint(0, 255)
    green_coordinate = randint(0, 255)
    blue_coordinate = randint(0, 255)
    turtle.pencolor((red_coordinate, green_coordinate, blue_coordinate))

    turtle.circle(100)
    turtle.setheading(heading_angle)
    heading_angle += 3


screen.exitonclick()