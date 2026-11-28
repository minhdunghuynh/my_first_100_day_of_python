from turtle import Turtle, Screen
somi = Turtle()
somi.shape("turtle")

for times in range(50):
    somi.pendown()
    somi.forward(10)
    somi.penup()
    somi.forward(10)

screen = Screen()
screen.exitonclick()