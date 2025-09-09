# Breakout Game

A classic Breakout game implementation in Python using Pygame, inspired by the original Atari Breakout game.

## Description

This is a faithful recreation of the classic Breakout video game where the player controls a paddle to bounce a ball and destroy all the bricks at the top of the screen. The game features:

- Classic Breakout gameplay mechanics
- Colorful brick layout with 8 rows and 10 columns
- Paddle physics with angle-based ball deflection
- Lives system (3 lives)
- Score tracking (10 points per brick)
- Win/lose conditions with restart functionality
- Smooth 60 FPS gameplay

## Game Features

### Core Mechanics
- **Paddle Control**: Move left and right using mouse or arrow keys
- **Ball Physics**: Realistic bouncing off walls, paddle, and bricks
- **Collision Detection**: Accurate collision between ball and all game objects
- **Brick Destruction**: Bricks disappear when hit and add to score

### Game Elements
- **Paddle**: Player-controlled white rectangle at the bottom
- **Ball**: White circle that bounces around the screen
- **Bricks**: Colorful rectangular blocks arranged in 8 rows
  - Red bricks (top 2 rows)
  - Orange bricks (next 2 rows)
  - Yellow bricks (next 2 rows)
  - Green bricks (bottom 2 rows)

### Game States
- **Playing**: Normal gameplay with paddle control and ball movement
- **Game Over**: When all lives are lost
- **Victory**: When all bricks are destroyed
- **Restart**: Press 'R' to restart after game over or victory

## Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### Setup Instructions

1. **Clone or download the project files**
   ```
   breakout.py
   requirements.txt
   README.md
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```
   
   Or install pygame directly:
   ```bash
   pip install pygame
   ```

3. **Run the game**
   ```bash
   python breakout.py
   ```

## Controls

### Mouse Controls (Primary)
- **Mouse Movement**: Move paddle left and right by moving the mouse horizontally
- The paddle follows your mouse cursor position for precise control

### Keyboard Controls (Alternative)
- **Left Arrow Key**: Move paddle left
- **Right Arrow Key**: Move paddle right

### General Controls
- **R Key**: Restart game (when game is over or won)
- **Close Window**: Quit the game

## Game Rules

1. **Objective**: Destroy all bricks by hitting them with the ball
2. **Lives**: You start with 3 lives
3. **Losing a Life**: Ball falls below the paddle
4. **Scoring**: Each brick destroyed gives 10 points
5. **Winning**: Destroy all bricks to win
6. **Game Over**: Lose all 3 lives

## Technical Details

### Game Configuration
- **Screen Size**: 800x600 pixels
- **Frame Rate**: 60 FPS
- **Paddle**: 100x15 pixels, speed 8 pixels/frame (keyboard), instant mouse following
- **Ball**: 15 pixel diameter, speed 3 pixels/frame (slower for better gameplay)
- **Bricks**: 75x20 pixels each, arranged in 8x10 grid

### Code Structure
- **Paddle Class**: Handles paddle movement and rendering
- **Ball Class**: Manages ball physics and collision boundaries
- **Brick Class**: Individual brick objects with destruction states
- **BreakoutGame Class**: Main game logic, collision detection, and game loop

### Advanced Features
- **Paddle Physics**: Ball angle changes based on where it hits the paddle
- **Collision Detection**: Uses pygame's rect collision system
- **Game State Management**: Proper handling of game over and win conditions
- **Visual Feedback**: Different colors for different brick rows
- **Restart Functionality**: Complete game reset capability

## Troubleshooting

### Common Issues

1. **Pygame not installed**
   ```
   ModuleNotFoundError: No module named 'pygame'
   ```
   **Solution**: Install pygame using `pip install pygame`

2. **Python not found**
   ```
   'python' is not recognized as an internal or external command
   ```
   **Solution**: Make sure Python is installed and added to your system PATH

3. **Game too fast/slow**
   - The game runs at 60 FPS. If performance issues occur, check system resources

### Performance Tips
- Close other applications for better performance
- Ensure graphics drivers are up to date
- Run in full-screen mode by modifying `pygame.FULLSCREEN` flag if needed

## License

This is a recreational implementation of the classic Breakout game for educational purposes.

## Credits

Based on the original Breakout game concept by Atari (1976).
Implementation inspired by the Wikipedia article: https://en.wikipedia.org/wiki/Breakout_(video_game)