# Technical Documentation - Retro Jokenpo

## 📚 Technical Overview

This document provides detailed information about the technical implementation of the Retro Jokenpo game.

## 🏗️ System Architecture

### Modular Structure

The game was developed following modular programming principles, with each function having a specific responsibility:

```
rock_paper_scissors.py
├── Configuration and Imports
├── Visual Interface Functions
│   ├── clear_screen()
│   ├── display_title_screen()
│   ├── display_game_rules()
│   └── display_battle_scene()
├── Game Logic Functions
│   ├── get_player_choice()
│   ├── get_computer_choice()
│   └── determine_winner()
├── Presentation Functions
│   ├── get_ascii_art()
│   ├── display_round_result()
│   ├── display_score()
│   └── display_final_results()
└── Main Function
    └── main()
```

## 🔧 Technical Implementation

### ANSI Color Management

```python
# Color codes used:
\033[1;36m  # Cyan (title and borders)
\033[1;33m  # Yellow (prompts and highlights)
\033[1;32m  # Green (player and success)
\033[1;31m  # Red (computer and error)
\033[1;35m  # Magenta (menus)
\033[1;34m  # Blue (information)
\033[0m     # Reset (back to default)
```

### Input Validation System

The `get_player_choice()` function implements robust validation:

- **Multiple accepted formats**: numbers, letters, full names
- **Automatic normalization**: conversion to lowercase and space removal
- **Immediate feedback**: clear error messages for invalid inputs
- **Validation loop**: continues until valid input

### Winner Determination Algorithm

```python
winning_combinations = {
    'rock': 'scissors',      # Rock beats Scissors
    'paper': 'rock',         # Paper beats Rock
    'scissors': 'paper'      # Scissors beats Paper
}
```

### Timing and Animation System

- **Strategic pauses**: `time.sleep()` to create suspense
- **Sequential animations**: controlled loops for visual effects
- **Responsive feedback**: pauses that allow comfortable reading

## 🎨 Interface Design

### Visual Design Principles

1. **Consistency**: Uniform border patterns and formatting
2. **Visual Hierarchy**: Use of colors to highlight important information
3. **Readability**: Adequate spacing and color contrast
4. **Immediate Feedback**: Clear visual responses to user actions

### ASCII Art System

Each choice has unique ASCII art:

- **Modularity**: Art separated in dedicated function
- **Scalability**: Easy addition of new visual representations
- **Consistency**: Standardized size for correct alignment

## 🔄 Data Flow

### Main Game Cycle

```
Start → Title Screen → Rules → Main Loop
                                     ↓
                              Player Input
                                     ↓
                              CPU Generation
                                     ↓
                              Visual Battle
                                     ↓
                              Winner Determination
                                     ↓
                              Score Update
                                     ↓
                              Result Display
                                     ↓
                              Continue? → Yes: ↑ Loop
                                     ↓
                                    No
                                     ↓
                              Final Results → End
```

### State Management

- **Persistent counters**: `player_wins`, `computer_wins`, `ties`
- **Screen state**: Automatic clearing between transitions
- **Continuous validation**: Input checking in each iteration

## 📊 Scoring System

### Progress Bar Algorithm

```python
if total_rounds > 0:
    player_percentage = (player_wins / total_rounds) * 20
    computer_percentage = (computer_wins / total_rounds) * 20

    player_bar = "█" * int(player_percentage) + "░" * (20 - int(player_percentage))
    computer_bar = "█" * int(computer_percentage) + "░" * (20 - int(computer_percentage))
```

### Calculated Metrics

- **Win percentage**: `(wins / total_rounds) * 100`
- **Visual representation**: Proportional 20-character bars
- **Real-time update**: Recalculation each round

## 🔧 Compatibility and Portability

### Cross-Platform Support

```python
os.system('cls' if os.name == 'nt' else 'clear')
```

- **Windows**: `cls` command
- **Unix/Linux/macOS**: `clear` command
- **Automatic detection**: Based on `os.name`

### Terminal Requirements

- **UTF-8 encoding**: For emojis and special characters
- **ANSI support**: For color codes
- **Minimum size**: 80 columns for best experience

## 🚀 Implemented Optimizations

### Performance

- **Minimal imports**: Only necessary modules
- **Efficient operations**: Use of dictionaries for O(1) lookup
- **Memory management**: No unnecessary data structures

### User Experience

- **Immediate feedback**: Instant input validation
- **Smooth transitions**: Coordinated screen clearing
- **Optimized timing**: Calibrated pauses for readability

## 🔍 Debugging and Maintenance

### Debug Structure

- **Isolated functions**: Easy individual component testing
- **Linear flow**: Clear logical execution sequence
- **Error handling**: Robust input validation

### Extension Points

1. **New visual themes**: Modification of display functions
2. **Alternative rules**: Extension of combination dictionary
3. **Game modes**: Addition of new gameplay loops
4. **Persistence**: Implementation of save/load statistics

## 📈 Code Metrics

- **Lines of code**: ~400 lines
- **Functions**: 10 main functions
- **Cyclomatic complexity**: Low (< 5 per function)
- **Comment coverage**: 100% of functions documented

## 🛡️ Security Considerations

### Input Validation

- **Sanitization**: Automatic cleaning of user input
- **Type limiting**: Only strings accepted as input
- **Injection prevention**: Safe use of system commands

### System Resources

- **CPU usage**: Minimal, only for pauses and basic processing
- **Memory usage**: Low, simple data structures
- **System access**: Limited to screen clearing

---

_This technical documentation was created to facilitate code maintenance and extension._
