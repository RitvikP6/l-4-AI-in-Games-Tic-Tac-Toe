import random
from colorama import init, Fore, Style

# Initialize colorama
init(autoreset=True)

def colored(choice):
    if choice == "rock":
        return Fore.RED + "🪨 Rock" + Style.RESET_ALL
    elif choice == "paper":
        return Fore.BLUE + "📄 Paper" + Style.RESET_ALL
    elif choice == "scissors":
        return Fore.GREEN + "✂️ Scissors" + Style.RESET_ALL
    else:
        return choice

def decide_winner(player, ai):
    if player == ai:
        return "tie"
    elif (player == "rock" and ai == "scissors") or \
         (player == "scissors" and ai == "paper") or \
         (player == "paper" and ai == "rock"):
        return "player"
    else:
        return "ai"

def rock_paper_scissors():
    print(Fore.CYAN + "🎮 Welcome to Rock-Paper-Scissors! 🎮" + Style.RESET_ALL)
    player_name = input(Fore.GREEN + "Enter your name: " + Style.RESET_ALL)

    choices = ["rock", "paper", "scissors"]

    while True:
        player_choice = ""
        while player_choice not in choices:
            player_choice = input(
                Fore.YELLOW + "Choose Rock (r), Paper (p), or Scissors (s): " + Style.RESET_ALL
            ).strip().lower()

            # Allow short forms
            if player_choice in ["r", "rock"]:
                player_choice = "rock"
            elif player_choice in ["p", "paper"]:
                player_choice = "paper"
            elif player_choice in ["s", "scissors"]:
                player_choice = "scissors"

        ai_choice = random.choice(choices)

        print()
        print(f"{Fore.MAGENTA}{player_name}{Style.RESET_ALL} chose {colored(player_choice)}")
        print(f"{Fore.CYAN}AI{Style.RESET_ALL} chose {colored(ai_choice)}")
        print()

        result = decide_winner(player_choice, ai_choice)
        if result == "tie":
            print(Fore.YELLOW + "🤝 It's a tie!" + Style.RESET_ALL)
        elif result == "player":
            print(Fore.GREEN + f"🎉 Congratulations {player_name}, you win! 🎉" + Style.RESET_ALL)
        else:
            print(Fore.RED + "💻 AI wins this round!" + Style.RESET_ALL)

        play_again = input(Fore.CYAN + "Do you want to play again? (yes/no): " + Style.RESET_ALL).lower().strip()
        if play_again != "yes":
            print(Fore.MAGENTA + "👋 Thank you for playing!" + Style.RESET_ALL)
            break

if __name__ == "__main__":
    rock_paper_scissors()

