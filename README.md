# CSE Final Project — Snake

> Snake, but the round is sixty seconds and the clock is the boss.

A timed Snake game built with Pygame for my CSE final project. Instead of endless survival, every round is a fixed 60 seconds: score as much as you can, then the buzzer sounds and your run is measured against a high score that survives between sessions.

![Python](https://img.shields.io/badge/Python-3-blue) ![Pygame](https://img.shields.io/badge/Pygame-2.5-green)

## Run it

```bash
pip install -r requirements.txt
python main.py
```

Requires a Python 3 install with pygame, and a display — it opens an 800×500 window.

## How to play

| Key | Action |
|---|---|
| ↑ ↓ ← → | Steer the snake |

- Eat the fruit to grow: **100 points** each, and the snake gets faster every time.
- You have **60 seconds**. Survive to the buzzer and you get a **200-point** completion bonus.
- Running into a wall or into your own body ends the round immediately, with no bonus.
- The HUD shows the high score, your current score, and the countdown.

The high score lives in `score.txt` next to `main.py`. It's read on launch and only rewritten when you beat it — so the file is also the save data, and deleting it resets the record.

## How it's built

One `SnakeGame` class, with the game loop split into single-purpose steps so each rule lives in exactly one place:

| Method | Responsibility |
|---|---|
| `handle_events` | Quit, and arrow-key direction input |
| `update_direction` | Applies the requested turn, refusing 180° reversals |
| `move_snake` | Advances the head by one cell in the current direction |
| `update_snake_body` | Fruit collision → grow, score, speed up; otherwise drop the tail |
| `spawn_fruit` | Picks a new fruit cell after one is eaten |
| `draw` | Renders snake, fruit, HUD; returns whether the round timer expired |
| `check_collision` | Wall and self collision |
| `game_over` | Time-up or collision screen, high-score comparison, restart |

Two decisions worth calling out:

- **The timer is a return value, not a global.** `draw()` reports whether time expired, and the loop treats that as a game over with its own "Time Up!" screen — so the end condition can't drift out of sync with the clock on screen.
- **Direction changes are queued, not applied.** `change_to` is set by input and only committed in `update_direction` if it isn't the reverse of the current heading, which is what stops the snake folding into itself on a fast double-tap.

## Files

| File | What it is |
|---|---|
| `main.py` | The whole game — 334 lines |
| `score.txt` | Persistent high score (plain integer) |
| `requirements.txt` | `pygame` |
| `snake-dance-194344.mp3` | Default background music |
| `gigachad-phonk-full-song.mp3`, `skibidi-toilet-song.mp3` | Alternate tracks, picked at random per run |
| `mixkit-game-level-completed-2059.wav` | Buzzer / round-complete sting |
| `mixkit-arcade-retro-game-over-213.wav` | Collision sting |
| `eatingsfxwav-14588.mp3` | Fruit sound |
| `ttsmaker-file-2024-11-28-13-3-36.mp3` | Voice clip near the end of the round |

## Troubleshooting

| Symptom | Cause |
|---|---|
| `ModuleNotFoundError: No module named 'pygame'` | `pip install -r requirements.txt` (and check you're in the same Python environment you run with) |
| Window opens then closes instantly | A sound file is missing — the game loads all of them by filename at startup. Run it from this folder. |
| `FileNotFoundError: score.txt` | Restore the file (any integer, e.g. `0`) — it's both the high score and the save state |
| No sound | pygame's mixer failed to initialise; the game still runs, silently |

## Audio

The sound effects are from Mixkit and a text-to-speech generator. The three music tracks in this folder are third-party recordings that the original coursework build referenced by filename; they are included only so the game runs as submitted, and **no licence is granted for them here**. Swap in your own tracks (keep the filenames, or edit `run()`) if you reuse this code.

## License

Coursework, shared as-is. Code is mine; the audio is not.
