# CSE Final Project — Snake

A 60-second Snake game built with Pygame as my CSE final project. Timed rounds instead of endless survival, a persistent high score, and a soundtrack that changes between runs.

![Python](https://img.shields.io/badge/Python-3.10%2B-blue) ![Pygame](https://img.shields.io/badge/Pygame-2.5-green)

## Run it

```bash
pip install -r requirements.txt
python main.py
```

Requires a Python 3 install with pygame, and a display (it opens an 800×500 window).

## How to play

| Key | Action |
|---|---|
| ↑ ↓ ← → | Steer the snake |

Eat the fruit to grow and score **100 points** each, and the snake speeds up as it grows. You have **60 seconds** per round. Survive to the buzzer and you get a **200-point** completion bonus before your score is compared against the high score in `score.txt`. Running into the wall or into yourself ends the round early, with no bonus.

The HUD shows the current high score and your score, plus a countdown.

## What's in the code

`main.py` is one `SnakeGame` class with the game loop split into small steps (`handle_events`, `update_direction`, `move_snake`, `update_snake_body`, `spawn_fruit`, `draw`, `check_collision`), so each rule lives in one place. Notable details:

- **No 180° turns** — `update_direction` refuses the reverse of the current heading.
- **Timer-driven end condition** — `draw()` returns whether the round expired, and the loop treats that as a game over with its own "Time Up!" screen.
- **High score on disk** — `score.txt` is read on launch and rewritten only when beaten.
- **Random soundtrack** — each run picks background music (weighted toward the main track), with a voice clip cued as the timer runs low.

## Audio

The sound effects are from Mixkit and a text-to-speech generator. The three music tracks in this folder are third-party recordings that the original coursework build referenced by filename; they are included only so the game runs as submitted, and no licence is granted for them here. Swap in your own tracks (keep the filenames, or edit `run()`) if you reuse this code.
