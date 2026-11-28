# import colorgram
from turtle import Turtle, Screen
from random import choice

turtle = Turtle()
screen = Screen()


screen.colormode(255)
turtle.shape("turtle")
turtle.speed("fast")
# colors = colorgram.extract("painting.jpg", 30)
#
# rgb_turtle = []
# for color in colors:
#     red = color.rgb.r
#     green = color.rgb.g
#     blue = color.rgb.b
#     new_color = (red, green, blue)
#     rgb_turtle.append(new_color)

color_list = [(244, 238, 232), (221, 148, 84), (51, 105, 137), (245, 230, 235), (153, 83, 53), (215, 229, 237), (120, 162, 188), (233, 243, 238), (145, 65, 93), (220, 86, 58), (166, 152, 44), (206, 127, 154), (50, 124, 85), (199, 85, 117), (26, 51, 77), (73, 160, 121), (231, 201, 111), (40, 57, 108), (113, 181, 151), (51, 43, 30), (55, 37, 52), (121, 34, 56), (102, 119, 170), (243, 158, 182), (45, 160, 180), (26, 55, 41), (248, 167, 154), (7, 103, 77), (111, 43, 34), (143, 213, 224)]
screen.tracer(1)
square_side = 0
screen.screensize(1000, 1000)

while square_side < 10:
    for time in range(10):
        turtle.dot(20, choice(color_list))
        turtle.penup()
        turtle.forward(50)

    turtle.teleport(0, 0 + (50 * square_side))
    turtle.left(90)
    turtle.forward(50)
    turtle.right(90)
    turtle.pendown()
    square_side += 1

screen.exitonclick()
