from turtle import Turtle, Screen

somi = Turtle()
screen = Screen()

def forward_10():
    return somi.forward(10)

def backward_10():
    return somi.backward(10)

def turn_left_10():
    return somi.left(10)

def turn_right_10():
    return somi.right(10)

def clear_screen():
    return somi.reset()

screen.listen()
screen.onkey(forward_10, "w")
screen.onkey(backward_10, "s")
screen.onkey(turn_left_10, "a")
screen.onkey(turn_right_10, "d")
screen.onkey(clear_screen, "c")

screen.exitonclick()