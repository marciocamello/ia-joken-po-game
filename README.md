# 🕹️ Retro Jokenpo

A classic Rock, Paper, Scissors game with nostalgic 80s/90s visual style, featuring ASCII art interface and retro animations.

## 📋 Description

This is an interactive Jokenpo (Rock, Paper, Scissors) game developed in Python, with a visual interface inspired by classic arcade games. The player faces the computer in epic battles, complete with animations, visual effects, and a comprehensive scoring system.

## 🎮 Features

### Retro Visual Interface

- **Title screen** with stylized ASCII art
- **Vibrant colors** inspired by classic arcades
- **Decorative borders** and elegant dialog boxes
- **Animations** and visual effects during gameplay

### Gameplay

- **Epic battles** between player and computer
- **Scoring system** with counters for wins, losses, and ties
- **Real-time visualization** of scoreboard with progress bars
- **Multiple input options** (numbers, letters, or full names)
- **Continuous play** until player decides to quit

### Technical Features

- **Automatic screen clearing** for smooth transitions
- **Dramatic pauses** to create suspense
- **Robust input validation** for user entries
- **Random generation** of computer moves
- **ANSI color system** for compatible terminals

## 🚀 How to Play

### Requirements

- Python 3.6 or higher
- Terminal compatible with ANSI color codes

### Installation and Execution

1. Clone or download the `rock_paper_scissors.py` file
2. Open terminal in the file directory
3. Execute the command:

```bash
python rock_paper_scissors.py
```

### Controls

During the game, you can choose:

- **1** or **R** or **rock** → Rock 🪨
- **2** or **P** or **paper** → Paper 📄
- **3** or **S** or **scissors** → Scissors ✂️
- **Q** or **quit** → Exit game 🚪

### Rules

- **Rock** destroys **Scissors**
- **Scissors** cuts **Paper**
- **Paper** covers **Rock**
- Same choices result in tie

## 🎨 Visual Elements

### Title Screen

```
╔════════════════════════════════════════════════════════════╗
║   ██████╗  ██████╗  ██████╗██╗  ██╗    ██████╗  █████╗     ║
║   ██╔══██╗██╔═══██╗██╔════╝██║ ██╔╝    ██╔══██╗██╔══██╗    ║
║   ██████╔╝██║   ██║██║     █████╔╝     ██████╔╝███████║    ║
║   ██╔══██╗██║   ██║██║     ██╔═██╗     ██╔═══╝ ██╔══██║    ║
║   ██║  ██║╚██████╔╝╚██████╗██║  ██╗    ██║     ██║  ██║    ║
║                     ⚡ RETRO EDITION ⚡                     ║
╚════════════════════════════════════════════════════════════╝
```

### ASCII Art for Choices

Each choice has its own unique visual representation in ASCII art.

### Visual Scoring System

```
╔════════════════════════════════════════════════════════════╗
║                       🏆 SCORE BOARD 🏆                    ║
║   👤 PLAYER:   05 victories                              ║
║   🤖 COMPUTER: 03 victories                              ║
║   🤝 TIES:     02 draws                                  ║
║   YOU:    [████████████░░░░░░░░]              ║
║   CPU:    [██████░░░░░░░░░░░░░░]              ║
╚════════════════════════════════════════════════════════════╝
```

## 📁 Code Structure

### Main Functions

- `display_title_screen()` - Shows opening screen
- `display_game_rules()` - Displays game rules
- `get_player_choice()` - Captures and validates player input
- `get_computer_choice()` - Generates random computer choice
- `display_battle_scene()` - Shows visual battle scene
- `determine_winner()` - Determines round winner
- `display_round_result()` - Shows result with animations
- `display_score()` - Displays current scoreboard
- `display_final_results()` - Final results screen
- `main()` - Main game loop

### Technical Features

- **Modularity**: Code organized in specific functions
- **Input validation**: Robust system for user input
- **Compatibility**: Works on Windows, Linux, and macOS
- **ANSI colors**: Support for terminals with color codes
- **Animations**: Visual effects with controlled timing

## 🛠️ Development

### Technologies Used

- **Python 3** - Main language
- **random module** - Random choice generation
- **time module** - Timing control and animations
- **os module** - Cross-platform screen clearing
- **ANSI codes** - Terminal colors and formatting

### Architecture

The game follows a simple functional architecture with clear separation of responsibilities:

- **Visual interface** separated from game logic
- **Input validation** isolated and reusable
- **Scoring system** independent
- **Animations and effects** modular

## 🎯 Project Objectives

This project was developed as a demonstration of:

- **Python programming** focused on user experience
- **Interface design** in terminal environment
- **Simple but effective game logic**
- **Visual programming** with ASCII art
- **Human-computer interaction** in command line

## 👥 Credits

**Developed with AI assistance:**

- **GitHub Copilot** - Programming assistant
- **Claude Sonnet 4** - Development and documentation

**Original Concept:**

- Based on the traditional Jokenpo (Rock, Paper, Scissors) game

## 📄 License

This project is open source and available for educational and personal use.

## 🔧 Troubleshooting

### Colors not showing?

Make sure your terminal supports ANSI color codes. Most modern terminals do.

### Screen not clearing properly?

The game automatically detects the operating system. If there are issues, check terminal permissions.

### Special characters not displaying?

Configure your terminal to use UTF-8 encoding for better compatibility with emojis and special characters.

## 🌟 Future Features

Possible future improvements:

- Variable difficulty system
- Local multiplayer mode
- Game history between sessions
- Alternative visual themes
- Achievement system
- Background music (ASCII beats)

---

_Have fun playing and exploring the code! 🎮_
