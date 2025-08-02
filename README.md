# Rock Paper Scissors Game

A simple command-line Rock Paper Scissors game written in Python.

## How to Play

Run the game:
```bash
python3 game.py
```

Follow the prompts to:
1. Enter your choice (rock, paper, or scissors)
2. See the computer's choice and the result
3. Choose whether to play again

## Running Tests

To run the unit tests:

```bash
python3 test_game.py
```

For more verbose output:
```bash
python3 test_game.py -v
```

## Test Coverage

The test suite covers:
- All game logic scenarios (win/lose/tie)
- Input validation
- Random computer choice generation
- Case-insensitive user input
- Error handling for invalid inputs

## Game Rules

- Rock beats Scissors
- Paper beats Rock  
- Scissors beats Paper
- Same choices result in a tie
