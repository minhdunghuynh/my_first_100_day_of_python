# Snake Game 🐍

A Snake game built with Python Turtle for Days 20–21 of **100 Days of Code**. I worked through the two days' project through code challenges alongside the lead instructor’s source code. Some of the classes and concepts were new to me, so I did not build the whole game on my own. For example, importing and using the time class to delay the frame transition and update the frame using screen.update().

## How to play

Use the arrow keys to move the snake and collect food. Each piece of food increases your score and makes the snake longer. The game ends if the snake hits a wall or itself.

## Run it

From this folder, run:

```bash
python3 main.py
```

Python 3 is required. No extra packages are needed.

## What I learned

- Inheritance: `Food` and `Scoreboard` extend Turtle classes.
- List slicing: the game checks `python.container[1:]` for collisions with the snake’s body.
- Using `time.sleep()` to control the game’s pace.
