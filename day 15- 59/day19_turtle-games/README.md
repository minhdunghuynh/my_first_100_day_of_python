# Turtle Games 🐢

Two small Python games from Day 19 of **100 Days of Code**. Both use the built-in `turtle` module to make interactive graphics.

## What’s inside?

- `etch_a_sketch_turtle.py` — move a turtle around the screen to draw your own picture.
- `turtle_race_bet.py` — choose a color and watch six turtles race to the finish line.

## How to run

You need Python 3 and a computer that can open a graphics window. No extra packages are required. From this folder, run either program:

```bash
python etch_a_sketch_turtle.py
python turtle_race_bet.py
```

If `python` does not work on your system, try `python3`.

### Etch A Sketch controls

Click the Turtle window to focus it, then use:

| Key | Action |
| --- | --- |
| `W` / `S` | Move forward / backward |
| `A` / `D` | Turn left / right |
| `C` | Clear the drawing and reset the turtle |

### Turtle race

Enter one of the six colors shown in the prompt: `red`, `blue`, `yellow`, `green`, `black`, or `violet`. Each turtle moves a random distance on its turn. The winner and your bet result appear in the terminal. Click the Turtle window to close it after the race.

## What I practised

Using functions as keyboard callbacks, listening for key presses, working with Turtle objects and screen coordinates, and using random numbers to control movement.
