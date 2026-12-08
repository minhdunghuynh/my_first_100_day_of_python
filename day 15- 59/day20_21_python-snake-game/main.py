import time
from turtle import Screen
from scoreboard import Scoreboard
from food import Food
from snake import Snake


screen = Screen()

screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("Python The Snake Game")
screen.tracer(0)

python = Snake()
food = Food()
score = Scoreboard()
score.rewrite_scoreboard()


screen.listen()

screen.onkey(python.up, "Up")
screen.onkey(python.down, "Down")
screen.onkey(python.left, "Left")
screen.onkey(python.right, "Right")

game_on = True
while game_on:

    screen.update()
    time.sleep(0.1)
    python.move()

    if python.container[0].distance(food) < 15:
        food.refresh()
        score.digits += 1
        score.rewrite_scoreboard()
        python.extend_length()

    if python.container[0].xcor() > 290 or python.container[0].xcor() < -290 or python.container[0].ycor() < - 290 or python.container[0].ycor() > 290:
        score.game_over()
        game_on = False

    for part in python.container[1:]:
        if python.container[0].distance(part) < 10:
            game_on = False
            score.game_over()



screen.exitonclick()