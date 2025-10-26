# Teeko Game

This is an implementation of the Teeko board game, featuring an AI opponent using the minimax algorithm with alpha-beta pruning.

## Game Description

Teeko is a two-player abstract strategy game invented by John Scarne in 1945. The game is played on a 5x5 board, and each player has four pieces of their color (black or red).

## Game Rules

1. The game consists of two phases:
   - Drop Phase: Players take turns placing their pieces on empty spaces
   - Move Phase: Players take turns moving one of their pieces to an adjacent empty space

2. Win Conditions:
   - Four pieces of the same color in a row (horizontally, vertically, or diagonally)
   - Four pieces of the same color forming a square (2x2)

## How to Run

1. Make sure you have Python installed on your system
2. Run the game using:
```
python game.py
```

## How to Play

1. The game randomly assigns you either red ('r') or black ('b') pieces
2. Input format is a letter (A-E) followed by a number (0-4), e.g., "B3"

### Drop Phase
- Simply enter the position where you want to place your piece
- Example: "B3" places your piece at column B, row 3

### Move Phase
- First enter the position of the piece you want to move ("Move from")
- Then enter the position where you want to move it to ("Move to")
- You can only move to adjacent squares (including diagonals)

### Additional Commands
- Enter 'q' at any prompt to quit the game

## Board Layout
```
   A B C D E
0: . . . . .
1: . . . . .
2: . . . . .
3: . . . . .
4: . . . . .
```

## Features

- AI opponent using minimax algorithm
- Time-limited move calculation (4.9 seconds)
- Input validation and error handling
- User-friendly interface
- Ability to quit at any time

## Error Handling

The game includes comprehensive error handling for:
- Invalid input formats
- Out of bounds moves
- Illegal moves (non-adjacent squares)
- Moving from empty squares
- Moving to occupied squares

## Implementation Details

The AI uses:
- Minimax algorithm with depth-limited search
- Heuristic evaluation for non-terminal states
- Time-limited computation to ensure reasonable response times