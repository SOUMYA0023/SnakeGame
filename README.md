# Snake Game

A classic Snake game implemented in Python using the curses library for terminal-based gameplay.

## Features

- Terminal-based gameplay with colorful interface
- Snake movement using arrow keys
- Random food generation
- Score tracking
- Game over detection with restart option
- Border collision detection
- Self-collision detection

## Requirements

- Python 3.x
- curses library (included in standard Python library)

## How to Play

1. Run the game using Python:
   ```
   python3 snake_game.py
   ```

2. Controls:
   - Arrow keys: Change snake direction
   - Q: Quit the game
   - R: Restart after game over

3. Gameplay:
   - Eat food (*) to grow and increase your score
   - Avoid hitting the walls or yourself
   - Try to achieve the highest score possible!

## Game Elements

- O: Snake head
- o: Snake body
- *: Food
- |, -: Border

## Implementation Details

The game is implemented using object-oriented programming with a `SnakeGame` class that handles:
- Game initialization and setup
- Drawing game elements
- Handling user input
- Updating game state
- Collision detection
- Score tracking

## Terminal Requirements

The game requires a terminal with a minimum size of 20x10 characters.