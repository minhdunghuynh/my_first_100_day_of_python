from turtle import Turtle

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.digits = 0
        self.penup()
        self.hideturtle()
        self.goto(0, 280)
        self.pencolor("white")
        self.rewrite_scoreboard()

    def rewrite_scoreboard(self):
        self.clear()
        self.write(arg=f"Score: {self.digits}", move=False, align="center", font=("Arial", 15, "normal"))

    def game_over(self):
        self.goto(x=0, y=0)
        self.write(arg="GAME OVER", move=False, align="center", font=("Arial", 15, "bold"))



