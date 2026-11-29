from turtle import Turtle, Screen
from random import randint

screen = Screen()
screen.setup(width=500,height=400)
user_bet = screen.textinput(title="Bet on your racer", prompt="Who would bet on? Enter a color: (red/ blue/ yellow/ green/ black/ violet)")

turtle_colors = ["red", "blue", "yellow", "green", "black", "violet"]
turtle_names = ["Ding_Ding", "Santeri", "Hannah", "Somi", "Tun_Tun", "Ti_Ti"]
turtle_list = []
y_starting_coordinate = [20, 60, 100, -20, -60, -100]

starting_line = Turtle()
starting_line.hideturtle()
starting_line.penup()
starting_line.goto(x=230,y=200)
starting_line.pendown()
starting_line.pencolor("black")
starting_line.pensize(10)
starting_line.setheading(270)
starting_line.goto(x=230, y=-200)

for turtle_index in range(0, 6):
    turtle = Turtle("turtle")
    turtle.color(turtle_colors[turtle_index])
    turtle.recognition = turtle_colors[turtle_index]
    turtle.name = turtle_names[turtle_index]
    turtle_list.append(turtle)
    turtle.penup()
    turtle.goto(x=-230, y=y_starting_coordinate[turtle_index])

race_on = True

while race_on:
    for each_turtle in turtle_list:
        x_moving_speed = randint(0, 15)
        each_turtle.forward(x_moving_speed)
        if each_turtle.xcor() >= 230:
            print(f"The winner of the Turtle Race is {each_turtle.name} with {each_turtle.recognition} color.")
            if user_bet.lower().strip() == each_turtle.recognition:
                print("You win the bet.")
            else:
                print("You lost your bet")
            race_on = False

screen.exitonclick()
