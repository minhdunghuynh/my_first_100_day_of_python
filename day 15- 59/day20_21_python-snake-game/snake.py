from turtle import Turtle

STARTING_COORDINATE = [(0, 0), (-20, 0), (-40, 0)]
MOVING_DISTANCE = 20
UP = 90
DOWN = 270
RIGHT = 0
LEFT = 180

class Snake:
    def __init__(self):
        self.container = []
        self.start_a_snake()


    def start_a_snake(self):
        for different_coord in STARTING_COORDINATE:
            part = Turtle("square")
            part.penup()
            part.color("white")
            part.setposition(different_coord)
            self.container.append(part)

    def extend_length(self):
        part = Turtle("square")
        part.penup()
        part.color("white")
        part.goto(self.container[-1].position())
        self.container.append(part)

    def move(self):
        for part_number in range(len(self.container) - 1, 0, -1):
            new_x = self.container[part_number - 1].xcor()
            new_y = self.container[part_number - 1].ycor()
            self.container[part_number].goto(new_x, new_y)
        self.container[0].forward(MOVING_DISTANCE)

    def up(self):
        if self.container[0].heading() != DOWN:
            self.container[0].setheading(UP)

    def down(self):
        if self.container[0].heading() != UP:
            self.container[0].setheading(DOWN)

    def left(self):
        if self.container[0].heading() != RIGHT:
            self.container[0].setheading(LEFT)

    def right(self):
        if self.container[0].heading() != LEFT:
            self.container[0].setheading(RIGHT)









