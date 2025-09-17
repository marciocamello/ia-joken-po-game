"""
Retro Jokenpo Game

A classic Rock, Paper, Scissors game with nostalgic 80s/90s visual style.
Developed in Python with ASCII art interface and retro animations.

Features:
- Retro visual interface with ASCII art
- Complete scoring system
- Animations and visual effects
- Cross-platform compatibility

Developed with AI assistance:
- GitHub Copilot
- Claude Sonnet 4

Author: [Your Name]
Date: September 2025
Version: 1.0
"""

import random
import time
import os

def clear_screen():
    """
    Clear the terminal screen in a cross-platform compatible way.
    
    Uses 'cls' on Windows and 'clear' on Unix-like systems (Linux/macOS).
    """
    os.system('cls' if os.name == 'nt' else 'clear')

def display_title_screen():
    """
    Display the title screen with stylized ASCII art.
    
    Presents the game name in an impressive visual format,
    using ANSI colors to create a nostalgic experience
    reminiscent of classic 80s/90s arcade games.
    """
    clear_screen()
    print("\033[1;36m")  # Cyan color
    print("╔════════════════════════════════════════════════════════════╗")
    print("║                                                            ║")
    print("║   ██████╗  ██████╗  ██████╗██╗  ██╗    ██████╗  █████╗     ║")
    print("║   ██╔══██╗██╔═══██╗██╔════╝██║ ██╔╝    ██╔══██╗██╔══██╗    ║")
    print("║   ██████╔╝██║   ██║██║     █████╔╝     ██████╔╝███████║    ║")
    print("║   ██╔══██╗██║   ██║██║     ██╔═██╗     ██╔═══╝ ██╔══██║    ║")
    print("║   ██║  ██║╚██████╔╝╚██████╗██║  ██╗    ██║     ██║  ██║    ║")
    print("║   ╚═╝  ╚═╝ ╚═════╝  ╚═════╝╚═╝  ╚═╝    ╚═╝     ╚═╝  ╚═╝    ║")
    print("║                                                            ║")
    print("║        ██████╗ ███████╗██╗███████╗███████╗ ██████╗ ██████╗ ║")
    print("║       ██╔════╝ ██╔════╝██║██╔════╝██╔════╝██╔═══██╗██╔══██╗║")
    print("║       ██║  ███╗███████╗██║███████╗███████╗██║   ██║██████╔╝║")
    print("║       ██║   ██║╚════██║██║╚════██║╚════██║██║   ██║██╔══██╗║")
    print("║       ╚██████╔╝███████║██║███████║███████║╚██████╔╝██║  ██║║")
    print("║        ╚═════╝ ╚══════╝╚═╝╚══════╝╚══════╝ ╚═════╝ ╚═╝  ╚═╝║")
    print("║                                                            ║")
    print("║                     ⚡ RETRO EDITION ⚡                     ║")
    print("║                                                            ║")
    print("╚════════════════════════════════════════════════════════════╝")
    print("\033[1;33m")  # Yellow color
    print("               🕹️  Press ENTER to start your adventure! 🕹️")
    print("\033[0m")  # Reset color
    input()

def display_game_rules():
    """
    Display game rules in retro style.
    
    Presents the classic Jokenpo (Rock, Paper, Scissors) rules
    in an attractive visual interface with decorative borders
    and colorful formatting.
    """
    clear_screen()
    print("\033[1;32m")  # Green color
    print("╔════════════════════════════════════════════════════════════╗")
    print("║                        GAME RULES                         ║")
    print("╠════════════════════════════════════════════════════════════╣")
    print("║                                                            ║")
    print("║  🪨 ROCK destroys ✂️  SCISSORS                             ║")
    print("║                                                            ║")
    print("║  ✂️  SCISSORS cuts 📄 PAPER                                ║")
    print("║                                                            ║")
    print("║  📄 PAPER covers 🪨 ROCK                                   ║")
    print("║                                                            ║")
    print("║  Type 'quit' to return to your world...                   ║")
    print("║                                                            ║")
    print("╚════════════════════════════════════════════════════════════╝")
    print("\033[1;33m")
    print("                Press ENTER to continue...")
    print("\033[0m")
    input()

def get_player_choice():
    """
    Capture and validate player's choice with retro interface.
    
    Presents an attractive visual menu with multiple input options:
    - Numbers (1, 2, 3)
    - Letters (r, p, s)
    - Full names (rock, paper, scissors)
    - Exit command (q, quit)
    
    Returns:
        str: The validated player choice ('rock', 'paper', 'scissors', 'quit')
    """
    print("\033[1;35m")  # Magenta color
    print("╔════════════════════════════════════════════════════════════╗")
    print("║                     CHOOSE YOUR WEAPON!                   ║")
    print("╠════════════════════════════════════════════════════════════╣")
    print("║                                                            ║")
    print("║   [1] 🪨 ROCK     - The power of earth                     ║")
    print("║   [2] 📄 PAPER    - The wisdom of scrolls                  ║")
    print("║   [3] ✂️  SCISSORS - The sharpness of blades               ║")
    print("║   [Q] 🚪 QUIT     - Return to reality                      ║")
    print("║                                                            ║")
    print("╚════════════════════════════════════════════════════════════╝")
    print("\033[0m")
    
    while True:
        choice = input("\033[1;33m⚡ Enter your choice: \033[0m").lower().strip()
        
        if choice in ['q', 'quit']:
            return 'quit'
        elif choice in ['1', 'rock', 'r']:
            return 'rock'
        elif choice in ['2', 'paper', 'p']:
            return 'paper'
        elif choice in ['3', 'scissors', 's']:
            return 'scissors'
        else:
            print("\033[1;31m❌ Invalid command! Try again, warrior!\033[0m")
            time.sleep(1)

def get_computer_choice():
    """
    Generate computer's random choice with dramatic effect.
    
    Simulates the computer "thinking" with pauses and suspenseful dots,
    creating a more immersive experience before revealing the choice.
    
    Returns:
        str: A random choice from 'rock', 'paper', 'scissors'
    """
    choices = ['rock', 'paper', 'scissors']
    print("\033[1;31m")  # Red color
    print("🤖 THE COMPUTER IS THINKING...")
    print("\033[0m")
    
    # Dramatic pause with dots
    for i in range(3):
        time.sleep(0.8)
        print(".", end="", flush=True)
    print()
    
    return random.choice(choices)

def get_ascii_art(choice):
    """
    Return custom ASCII art for each game choice.
    
    Creates unique visual representations in ASCII art for:
    - Rock: Robust and solid design
    - Paper: Scroll format with texture
    - Scissors: Stylized blade format
    
    Args:
        choice (str): The choice to create art for ('rock', 'paper', 'scissors')
        
    Returns:
        list: List of strings representing the ASCII art lines
    """
    if choice == 'rock':
        return [
            "      ████████      ",
            "    ██        ██    ",
            "  ██            ██  ",
            " ██      🪨      ██ ",
            "██                ██",
            "██     R O C K    ██",
            "██                ██",
            " ██              ██ ",
            "  ██            ██  ",
            "    ██        ██    ",
            "      ████████      "
        ]
    elif choice == 'paper':
        return [
            "  ████████████████  ",
            " ██              ██ ",
            "██   📄 P A P E R ██",
            "██                ██",
            "██  ░░░░░░░░░░░░  ██",
            "██  ░░░░░░░░░░░░  ██",
            "██  ░░░░░░░░░░░░  ██",
            "██  ░░░░░░░░░░░░  ██",
            "██                ██",
            " ██              ██ ",
            "  ████████████████  "
        ]
    else:  # scissors
        return [
            "        ✂️           ",
            "      ██  ██        ",
            "    ██      ██      ",
            "  ██ SCISSORS ██    ",
            " ██            ██   ",
            "██    ████████   ██ ",
            " ██   ██    ██  ██  ",
            "  ██  ██    ██ ██   ",
            "   ██ ██    ████    ",
            "    ████    ██      ",
            "      ████████      "
        ]

def determine_winner(player_choice, computer_choice):
    """
    Determine the round winner based on classic rules.
    
    Implements traditional Jokenpo (Rock, Paper, Scissors) logic:
    - Rock beats Scissors
    - Scissors beats Paper  
    - Paper beats Rock
    - Same choices result in tie
    
    Args:
        player_choice (str): Player's choice
        computer_choice (str): Computer's choice
        
    Returns:
        str: Round result ('player', 'computer', 'tie')
    """
    if player_choice == computer_choice:
        return "tie"
    
    winning_combinations = {
        'rock': 'scissors',
        'paper': 'rock',
        'scissors': 'paper'
    }
    
    if winning_combinations[player_choice] == computer_choice:
        return "player"
    else:
        return "computer"

def display_battle_scene(player_choice, computer_choice):
    """
    Display an epic battle scene in classic arcade style.
    
    Presents the player and computer choices side by side
    using custom ASCII art, creating an immersive visual
    experience reminiscent of 80s/90s arcade games.
    
    Args:
        player_choice (str): Player's choice to display
        computer_choice (str): Computer's choice to display
    """
    clear_screen()
    
    print("\033[1;36m")
    print("╔════════════════════════════════════════════════════════════╗")
    print("║                        ⚔️  BATTLE! ⚔️                        ║")
    print("╚════════════════════════════════════════════════════════════╝")
    print("\033[0m")
    
    player_art = get_ascii_art(player_choice)
    computer_art = get_ascii_art(computer_choice)
    
    print("\033[1;34m     YOU                    VS                  COMPUTER\033[0m")
    print()
    
    # Display side by side ASCII art
    for i in range(len(player_art)):
        player_line = player_art[i] if i < len(player_art) else " " * 20
        computer_line = computer_art[i] if i < len(computer_art) else " " * 20
        print(f"\033[1;32m{player_line}\033[0m     \033[1;31m{computer_line}\033[0m")
    
    print()
    time.sleep(2)

def display_round_result(result, player_choice, computer_choice):
    """
    Display the round result with epic animations.
    
    Presents different result types with unique visuals:
    - Victory: Fireworks animation and heroic message
    - Defeat: Dramatic defeat screen with motivation
    - Tie: Balance message between warriors
    
    Args:
        result (str): Round result ('player', 'computer', 'tie')
        player_choice (str): Player's choice for context
        computer_choice (str): Computer's choice for context
    """
    if result == "tie":
        print("\033[1;33m")
        print("╔════════════════════════════════════════════════════════════╗")
        print("║                        🤝 TIE GAME! 🤝                     ║")
        print("║                                                            ║")
        print("║              Both warriors are equally matched!            ║")
        print("║                   The battle continues...                  ║")
        print("╚════════════════════════════════════════════════════════════╝")
        print("\033[0m")
    elif result == "player":
        print("\033[1;32m")
        print("╔════════════════════════════════════════════════════════════╗")
        print("║                    🎉 VICTORY IS YOURS! 🎉                 ║")
        print("║                                                            ║")
        print(f"║        {player_choice.upper()} defeats {computer_choice.upper()}!                              ║")
        print("║              You are the champion this round!              ║")
        print("╚════════════════════════════════════════════════════════════╝")
        print("\033[0m")
        # Victory animation
        for _ in range(3):
            print("    🎆✨🎆✨🎆✨🎆✨🎆✨🎆✨🎆✨🎆✨🎆")
            time.sleep(0.3)
            print("    ✨🎆✨🎆✨🎆✨🎆✨🎆✨🎆✨🎆✨🎆✨")
            time.sleep(0.3)
    else:
        print("\033[1;31m")
        print("╔════════════════════════════════════════════════════════════╗")
        print("║                   💀 DEFEAT... 💀                         ║")
        print("║                                                            ║")
        print(f"║        {computer_choice.upper()} crushes {player_choice.upper()}!                            ║")
        print("║              The computer wins this battle!                ║")
        print("║                 Train harder, warrior!                     ║")
        print("╚════════════════════════════════════════════════════════════╝")
        print("\033[0m")
    
    time.sleep(2)

def display_score(player_wins, computer_wins, ties):
    """
    Display the current score in retro arcade style.
    
    Presents a complete scoring panel with:
    - Counters for wins, losses, and ties
    - Proportional visual progress bars
    - Classic arcade formatting
    - Current round number
    
    Args:
        player_wins (int): Number of player victories
        computer_wins (int): Number of computer victories  
        ties (int): Number of ties
    """
    total_rounds = player_wins + computer_wins + ties
    
    print("\033[1;36m")
    print("╔════════════════════════════════════════════════════════════╗")
    print("║                       🏆 SCORE BOARD 🏆                    ║")
    print("╠════════════════════════════════════════════════════════════╣")
    print("║                                                            ║")
    print(f"║   ROUND: {total_rounds:02d}                                            ║")
    print("║                                                            ║")
    print(f"║   👤 PLAYER:   {player_wins:02d} victories                              ║")
    print(f"║   🤖 COMPUTER: {computer_wins:02d} victories                              ║")
    print(f"║   🤝 TIES:     {ties:02d} draws                                  ║")
    print("║                                                            ║")
    
    # Progress bar style display
    if total_rounds > 0:
        player_percentage = (player_wins / total_rounds) * 20
        computer_percentage = (computer_wins / total_rounds) * 20
        
        player_bar = "█" * int(player_percentage) + "░" * (20 - int(player_percentage))
        computer_bar = "█" * int(computer_percentage) + "░" * (20 - int(computer_percentage))
        
        print(f"║   YOU:    [{player_bar}]              ║")
        print(f"║   CPU:    [{computer_bar}]              ║")
    
    print("║                                                            ║")
    print("╚════════════════════════════════════════════════════════════╝")
    print("\033[0m")
    
    time.sleep(1)

def display_final_results(player_wins, computer_wins, ties):
    """
    Display epic final results screen.
    
    Presents a complete session summary with:
    - Detailed statistics from all rounds
    - Overall champion determination
    - Special animations based on result
    - Themed farewell message
    
    Args:
        player_wins (int): Total player victories
        computer_wins (int): Total computer victories
        ties (int): Total ties
    """
    clear_screen()
    total_rounds = player_wins + computer_wins + ties
    
    print("\033[1;35m")
    print("╔════════════════════════════════════════════════════════════╗")
    print("║                    🏁 FINAL RESULTS 🏁                     ║")
    print("╚════════════════════════════════════════════════════════════╝")
    print("\033[0m")
    
    time.sleep(1)
    
    print(f"\n\033[1;33mTotal battles fought: {total_rounds}\033[0m")
    print(f"\033[1;32mYour victories:       {player_wins}\033[0m")
    print(f"\033[1;31mComputer victories:   {computer_wins}\033[0m")
    print(f"\033[1;34mHonorable draws:      {ties}\033[0m")
    
    print("\n" + "="*60)
    
    if player_wins > computer_wins:
        print("\033[1;32m")
        print("╔════════════════════════════════════════════════════════════╗")
        print("║                                                            ║")
        print("║            🏆 ULTIMATE CHAMPION! 🏆                        ║")
        print("║                                                            ║")
        print("║         You have conquered the digital realm!             ║")
        print("║           The computer bows to your skill!                ║")
        print("║                                                            ║")
        print("║              🎮 GAME MASTER ACHIEVED 🎮                    ║")
        print("║                                                            ║")
        print("╚════════════════════════════════════════════════════════════╝")
        print("\033[0m")
        
        # Victory animation
        for _ in range(3):
            print("    🎆🎉🎆🎉🎆🎉🎆🎉🎆🎉🎆🎉🎆🎉🎆🎉🎆🎉🎆")
            time.sleep(0.5)
            print("    🎉🎆🎉🎆🎉🎆🎉🎆🎉🎆🎉🎆🎉🎆🎉🎆🎉🎆🎉")
            time.sleep(0.5)
            
    elif computer_wins > player_wins:
        print("\033[1;31m")
        print("╔════════════════════════════════════════════════════════════╗")
        print("║                                                            ║")
        print("║               💀 MACHINE DOMINANCE 💀                      ║")
        print("║                                                            ║")
        print("║          The computer has proven superior...               ║")
        print("║            But fear not, brave warrior!                   ║")
        print("║          Train harder and return stronger!                ║")
        print("║                                                            ║")
        print("╚════════════════════════════════════════════════════════════╝")
        print("\033[0m")
    else:
        print("\033[1;33m")
        print("╔════════════════════════════════════════════════════════════╗")
        print("║                                                            ║")
        print("║               ⚖️  PERFECT BALANCE ⚖️                       ║")
        print("║                                                            ║")
        print("║        You and the machine are equally matched!           ║")
        print("║              A legendary stalemate!                       ║")
        print("║                                                            ║")
        print("╚════════════════════════════════════════════════════════════╝")
        print("\033[0m")
    
    print("\n\033[1;36m")
    print("╔════════════════════════════════════════════════════════════╗")
    print("║              Thanks for playing, warrior!                 ║")
    print("║             The arcade awaits your return...              ║")
    print("║                                                            ║")
    print("║              Press ENTER to exit the game                 ║")
    print("╚════════════════════════════════════════════════════════════╝")
    print("\033[0m")
    input()

def main():
    """
    Main game loop with complete retro arcade experience.
    
    Controls the main game flow:
    1. Display title screen and rules
    2. Initialize score counters
    3. Execute battle loop until player exits
    4. Manage screen transitions
    5. Update scores and display results
    6. End with epic final results screen
    
    The game continues indefinitely until the player chooses to exit.
    """
    display_title_screen()
    display_game_rules()
    
    # Initialize score counters
    player_wins = 0
    computer_wins = 0
    ties = 0
    
    while True:
        clear_screen()
        
        # Get player choice
        player_choice = get_player_choice()
        
        # Check if player wants to quit
        if player_choice == 'quit':
            display_final_results(player_wins, computer_wins, ties)
            break
        
        # Get computer choice
        computer_choice = get_computer_choice()
        
        # Display epic battle scene
        display_battle_scene(player_choice, computer_choice)
        
        # Determine winner
        result = determine_winner(player_choice, computer_choice)
        
        # Update score
        if result == "player":
            player_wins += 1
        elif result == "computer":
            computer_wins += 1
        else:
            ties += 1
        
        # Display round result with animations
        display_round_result(result, player_choice, computer_choice)
        
        # Display current score
        display_score(player_wins, computer_wins, ties)
        
        # Pause before next round
        print("\n\033[1;33mPress ENTER for the next battle...\033[0m")
        input()

if __name__ == "__main__":
    """
    Main program entry point.
    
    Executes the game when the file is called directly,
    but allows module import without automatic execution.
    """
    main()

# ============================================================================
# END OF FILE - RETRO JOKENPO
# ============================================================================
# 
# Developed with AI assistance:
# - GitHub Copilot (programming assistant)
# - Claude Sonnet 4 (development and documentation)
#
# Main features:
# ✅ Retro visual interface with ASCII art
# ✅ Complete scoring system
# ✅ Animations and visual effects
# ✅ Cross-platform compatibility
# ✅ Robust input validation
# ✅ Complete documentation
#
# To play: python rock_paper_scissors.py
# For documentation: see README.md and TECHNICAL_DOCS.md
#
# ============================================================================
