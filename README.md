# Overview of Pong Game

A classic two-player Pong game built with Python and Arcade framework.

## Description

This is a recreation of the classic Pong arcade game where two players control paddles to bounce a ball back and forth. The game features:

- Two-player competitive gameplay
- Score tracking
- Sound effects
- Save/load game functionality
- Smooth paddle and ball physics

{Provide a link to your YouTube demonstration.  It should be a 4-5 minute demo of the game being played and a walkthrough of the code.}

[Software Demo Video](http://youtube.link.goes.here)

## Requirements

- Python 3.7+
- Arcade library
- See requirements.txt for dependencies

## Installation

1. Install the required dependencies:
```bash
pip install -r requirements.txt
```

2. Run the game:
```bash
python pong_game.py
```

## How to Play

### Controls
- **Player 1 (Left Paddle):**
  - W: Move up
  - Z: Move down

- **Player 2 (Right Paddle):**
  - Up Arrow: Move up
  - Down Arrow: Move down

- **Game Controls:**
  - Space: Start/Pause game
  - R: Reset game
  - S: Save game
  - L: Load game
  - ESC: Exit game

### Game Rules
- First player to reach 5 points wins
- Ball speeds up slightly with each paddle hit
- Game saves automatically when you press S
- Load your previous game state with L

## Features

### Core Features
- **Graphics:** Visual paddles, ball, and score display
- **User Input:** Keyboard controls for both players
- **Movable Objects:** Smooth paddle movement and ball physics

### Additional Features
- **Save/Load System:** Save and load game progress including scores and ball position
- **Sound Effects:** Audio feedback for paddle hits and scoring

## Game Structure

The game is built using Arcade's sprite system with the following main components:

- `PongGame`: Main game class managing game state and logic
- `Paddle`: Sprite class for player paddles
- `Ball`: Sprite class for the game ball with physics

## File Structure

```
pong_game/
├── pong_game.py          # Main game file
├── requirements.txt      # Python dependencies
├── README.md             # This file
└── game_save.json        # Saved game state (created when saving)
```

## Troubleshooting

If you encounter issues:

1. Make sure all dependencies are installed correctly
2. Check that your Python version is 3.7 or higher
3. Ensure you're running from the correct directory

# Useful Websites

{Make a list of websites that you found helpful in this project}
* [Arcade Documentation](https://api.arcade.academy/)
* [Python Arcade Tutorial](https://arcade.academy/examples/index.html)
* [Pygame vs Arcade Comparison](https://www.reddit.com/r/Python/comments/8z5q7q/pygame_vs_arcade/)

# Future Work

{Make a list of things that you need to fix, improve, and add in the future.}
* Add sound effects for paddle hits and scoring
* Implement AI opponent for single-player mode
* Add power-ups (multi-ball, speed boost, paddle size change)
* Improve graphics with better visual effects
* Add difficulty levels
* Implement online multiplayer functionality
* Add high score tracking system
* Create menu system with settings

