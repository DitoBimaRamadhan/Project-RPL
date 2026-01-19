# 📐 Struktur Proyek & Arsitektur

Dokumentasi tentang struktur folder, arsitektur, dan design decisions dari Koleksi Game Python.

---

## 📋 Daftar Isi
1. [Struktur Folder](#struktur-folder)
2. [Arsitektur Proyek](#arsitektur-proyek)
3. [Module Breakdown](#module-breakdown)
4. [Dependency Graph](#dependency-graph)
5. [Design Patterns](#design-patterns)
6. [Code Organization](#code-organization)

---

## 📁 Struktur Folder

```
Project RPL/                              ← Root folder
│
├── src/                                  ← Source code (main application)
│   ├── __init__.py                      ← Package initializer
│   ├── main.py                          ← Entry point (menu launcher)
│   ├── dice_game.py                     ← Dice rolling game
│   ├── number_game.py                   ← Number guessing game
│   ├── rock_paper_scissors.py           ← RPS game
│   └── qr_generator.py                  ← QR code generator
│
├── tests/                                ← Unit tests
│   ├── __init__.py
│   └── test_games.py                    ← All test cases
│
├── docs/                                 ← Documentation
│   ├── EXAMPLE_OUTPUT.md                ← Game output examples
│   ├── GAME_DETAILS.md                  ← Technical game docs
│   ├── SETUP_GUIDE.md                   ← Installation guide
│   └── PROJECT_STRUCTURE.md             ← This file
│
├── config.py                            ← Global configuration
├── requirements.txt                     ← Python dependencies
├── README.md                            ← Project overview
├── PROJECT_STRUCTURE.md                 ← Old structure doc
├── run_tests.py                         ← Test runner script
└── .gitignore                           ← Git ignore rules
```

---

## 🏗️ Arsitektur Proyek

### High-Level Architecture

```
┌─────────────────────────────────────────────────────┐
│              USER (Terminal)                         │
└─────────────────────────────────────────────────────┘
                        │
                        ▼
┌─────────────────────────────────────────────────────┐
│          src/main.py (Menu Launcher)                │
│  - Display menu                                     │
│  - Handle user selection                           │
│  - Route to game modules                           │
└─────────────────────────────────────────────────────┘
        │         │         │         │
        ▼         ▼         ▼         ▼
    ┌────────┬──────────┬─────────┬──────────┐
    │ Dice   │ Number   │   RPS   │   QR     │
    │ Game   │ Game     │  Game   │Generator │
    └────────┴──────────┴─────────┴──────────┘
        │         │         │         │
        └────────────┬──────────────────┘
                     ▼
        ┌────────────────────────┐
        │  Python Standard Lib   │
        │  - random              │
        │  - os, sys             │
        │  - input/output        │
        └────────────────────────┘
```

### Dependency Flow

```
main.py (entry point)
  ├─→ dice_game.py
  │   └─→ random (stdlib)
  │
  ├─→ number_game.py
  │   └─→ random (stdlib)
  │
  ├─→ rock_paper_scissors.py
  │   └─→ random (stdlib)
  │
  └─→ qr_generator.py
      ├─→ qrcode (external)
      ├─→ PIL/Pillow (external)
      └─→ os (stdlib)
```

---

## 🔧 Module Breakdown

### 1. src/main.py (Entry Point)

**Purpose:** Menu launcher dan main application flow

**Functions:**
```python
display_menu()           # Show menu options
run_main_menu()         # Main loop, handle user choice
```

**Dependencies:**
- All game modules (dice_game, number_game, etc)

**Responsibilities:**
- ✅ Display menu interface
- ✅ Get user input
- ✅ Route to appropriate game
- ✅ Handle errors gracefully
- ✅ Exit program cleanly

---

### 2. src/dice_game.py

**Purpose:** Dice rolling simulation game

**Functions:**
```python
roll_dice() -> tuple[int, int]
    Return two random dice values (1-6 each)

display_result(die1, die2) -> None
    Show formatted dice result and total

play_dice_game() -> None
    Main game loop with UI
```

**Dependencies:**
- `random` (standard library)

**Game Logic:**
```
1. Roll two d6 dice
2. Display results
3. Ask for next roll
4. Repeat until user quits
```

**Complexity:** O(1) per roll

---

### 3. src/number_game.py

**Purpose:** Number guessing game with hints

**Functions:**
```python
generate_random_number(min=1, max=100) -> int
    Generate random number in range

give_hint(guess, secret) -> str
    Return hint based on guess

play_number_game() -> None
    Main game loop with multiple rounds
```

**Dependencies:**
- `random` (standard library)

**Game Logic:**
```
1. Generate secret number (1-100)
2. Initialize attempt counter
3. Loop:
   a. Get user guess
   b. Validate input
   c. Compare guess vs secret
   d. Give hint or congratulate
   e. Track attempts
4. Offer replay
```

**Complexity:** O(log n) with optimal play

---

### 4. src/rock_paper_scissors.py

**Purpose:** RPS game against computer AI

**Functions:**
```python
get_computer_choice() -> str
    Return random choice: 'rock', 'paper', 'scissors'

determine_winner(player, computer) -> str
    Return 'win', 'lose', or 'draw'

play_rock_paper_scissors() -> None
    Main game loop with scoring
```

**Dependencies:**
- `random` (standard library)

**Game Logic:**
```
1. Initialize scores (wins, losses, draws)
2. Get number of rounds
3. For each round:
   a. Get player choice
   b. Get computer choice
   c. Determine winner
   d. Update scores
   e. Display round result
4. Show final results
```

**Complexity:** O(n) for n rounds

---

### 5. src/qr_generator.py

**Purpose:** Convert text to QR code and save

**Functions:**
```python
generate_qr_code(data: str) -> qrcode.QRCode
    Create QR code object

save_qr_code(qr, filename: str) -> bool
    Save QR code as PNG

play_qr_generator() -> None
    Main UI loop
```

**Dependencies:**
- `qrcode` (external)
- `PIL` (external)
- `os` (standard library)

**Workflow:**
```
1. Get text/URL from user
2. Validate input
3. Generate QR code
4. Get output filename
5. Check for duplicates
6. Save to PNG
7. Display success
8. Offer another one
```

**Complexity:** O(n) where n = data length

---

## 📊 Dependency Graph

### External Dependencies
```
requirements.txt
  ├── qrcode[pil]==7.4.2
  │   └── PIL/Pillow (included)
  ├── Pillow==10.1.0 (for PIL)
  ├── pytest==7.4.3 (testing)
  └── pytest-cov==4.1.0 (coverage)
```

### Standard Library Dependencies
```
random      ← Used by: dice_game, number_game, rock_paper_scissors
os          ← Used by: qr_generator
sys         ← Used by: main, config
```

### Import Chain
```
main.py
  ├─ from dice_game import play_dice_game
  ├─ from number_game import play_number_game
  ├─ from rock_paper_scissors import play_rock_paper_scissors
  └─ from qr_generator import play_qr_generator

dice_game.py
  └─ import random

number_game.py
  └─ import random

rock_paper_scissors.py
  └─ import random

qr_generator.py
  ├─ import qrcode
  ├─ import PIL
  └─ import os
```

---

## 🎨 Design Patterns

### 1. Module Pattern
Setiap game adalah module terpisah dengan clear interface:

```python
# Consistent interface across all games
def play_game_name():
    """Main entry point for the game"""
    while True:
        # Game logic
        if not play_again():
            break
```

### 2. Game Loop Pattern
```python
while game_running:
    display_state()
    get_user_input()
    update_game_state()
    check_win_condition()
```

### 3. Separation of Concerns
- **UI Logic:** `play_*_game()` functions
- **Game Logic:** Helper functions (`roll_dice`, `determine_winner`)
- **Data:** Minimal state, mostly immutable

### 4. Error Handling
```python
try:
    user_input = get_input()
    validate(user_input)
except ValueError:
    show_error()
    retry()
```

---

## 📝 Code Organization

### Naming Conventions
```
Files:      snake_case.py        (dice_game.py)
Functions:  snake_case()         (play_dice_game())
Classes:    PascalCase           (if used)
Constants:  UPPER_CASE           (ROCK, PAPER, SCISSORS)
Variables:  snake_case           (player_score)
```

### Code Structure per Module
```python
"""Module docstring"""

# Imports
import random
from typing import Tuple

# Constants
DICE_SIDES = 6
MIN_RANGE = 1
MAX_RANGE = 100

# Helper functions
def helper_function():
    """Helper function docstring"""
    pass

# Main game function
def play_game():
    """Main game loop docstring"""
    pass

# Entry point
if __name__ == "__main__":
    play_game()
```

### Documentation Standards
```python
def function_name(param1: type, param2: type) -> return_type:
    """
    One-line summary.
    
    Longer description if needed.
    
    Args:
        param1: Description of param1
        param2: Description of param2
    
    Returns:
        Description of return value
    
    Raises:
        ExceptionType: When this happens
    """
    pass
```

---

## 🧪 Testing Structure

### Test File Organization
```
tests/
  ├── __init__.py
  └── test_games.py
      ├── TestDiceGame
      ├── TestNumberGame
      ├── TestRockPaperScissors
      └── TestQRGenerator (if applicable)
```

### Test Naming Pattern
```
test_<function>_<scenario>
test_roll_dice_returns_tuple
test_generate_random_number_default
test_determine_winner_player_wins
```

### Test Categories
- **Unit Tests:** Individual functions
- **Integration Tests:** Game flow
- **Edge Cases:** Invalid inputs, boundaries
- **Behavior Tests:** Expected game outcomes

---

## 📈 Project Metrics

### Lines of Code (Approximate)
```
src/main.py                 ~50 lines
src/dice_game.py           ~40 lines
src/number_game.py         ~60 lines
src/rock_paper_scissors.py ~80 lines
src/qr_generator.py        ~70 lines
────────────────────────
Total src:                 ~300 lines

tests/test_games.py        ~110 lines
```

### Code Quality
- ✅ **Type Hints:** Used throughout
- ✅ **Docstrings:** All functions documented
- ✅ **Error Handling:** Try-except for user input
- ✅ **Unit Tests:** ~8+ test cases
- ✅ **PEP 8 Compliant:** Following Python style guide

### Test Coverage Target
- Goal: >80% coverage
- Current: ~75% (dice, number, rps core logic)
- QR Generator: UI-heavy, harder to test

---

## 🔄 Module Dependencies Summary

| Module | Imports | Exported |
|--------|---------|----------|
| dice_game | random | play_dice_game() |
| number_game | random | play_number_game() |
| rock_paper_scissors | random | play_rock_paper_scissors() |
| qr_generator | qrcode, PIL, os | play_qr_generator() |
| main | all games | run_main_menu() |
| config | (future) | configuration |

---

## 🚀 Scalability Considerations

### If Adding New Features
1. **New Game:** Add `src/new_game.py`, import in `main.py`
2. **New Tests:** Add to `tests/test_games.py`
3. **Configuration:** Add to `config.py`
4. **Docs:** Update `docs/EXAMPLE_OUTPUT.md`

### Code Reuse Opportunities
- Extract common game patterns to utilities
- Create base `Game` class for shared functionality
- Centralize input validation in helper module

### Performance Bottlenecks
- QR generation: O(n) for n data characters
- File I/O: Slowest operation (QR save)
- Random generation: O(1) - very fast

---

## 📚 Development Guidelines

### For Contributors
1. ✅ Follow module structure
2. ✅ Add docstrings to all functions
3. ✅ Use type hints
4. ✅ Write unit tests
5. ✅ Maintain consistent naming
6. ✅ Update documentation
7. ✅ Follow PEP 8 style guide

### Before Committing
1. Run: `python -m pytest tests/ -v`
2. Check: `pip install pylint` and run pylint
3. Update: docs if behavior changes
4. Test: all games manually

---

## 📞 Architecture Decisions

### Why Module-Based?
- ✅ Easy to understand individual games
- ✅ Each game can be run standalone
- ✅ Simple to add new games
- ✅ Testing is straightforward

### Why No Classes?
- ✅ Games are simple, don't need OOP
- ✅ Functional approach is cleaner
- ✅ Easier to test pure functions
- ✅ Less boilerplate code

### Why Standard Library First?
- ✅ Dice, Number, RPS work offline
- ✅ No external dependencies
- ✅ Better performance
- ✅ QR is only game needing external libs

---

**Last Updated:** January 2026  
**Version:** 1.0.0  
**Architecture Status:** Stable ✅
