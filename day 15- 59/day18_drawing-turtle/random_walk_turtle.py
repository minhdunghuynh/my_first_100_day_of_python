from turtle import Turtle, Screen
from random import randint,choice

turtle = Turtle()
screen = Screen()
screen.colormode(255)
turtle.shape("turtle")
random_walk = True

left_or_right = [turtle.right, turtle.left]
forward_or_backward = [turtle.backward, turtle.forward]

while random_walk:
    red_coordinate = randint(0,255)
    green_coordinate = randint(0,255)
    blue_coordinate = randint(0,255)
    turtle.pencolor((red_coordinate, green_coordinate, blue_coordinate))
    turtle.pensize(randint(1,20))

    choice(left_or_right)(90)
    choice(forward_or_backward)(50)

screen = Screen()
screen.exitonclick()