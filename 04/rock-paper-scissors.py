
import random
import os


CHOICES = ("rock", "paper", "scissors")

WINNING_COMBINATIONS = {
    "rock": "scissors",
    "paper": "rock",
    "scissors": "paper",
}


def clear_console():
    os.system("cls" if os.name == "nt" else "clear")


def get_player_choice():
    while True:
        choice = input(
            "Enter your choice (rock, paper, scissors): "
        ).strip().lower()

        if choice in CHOICES:
            return choice

        print("Invalid choice. Try again.")


def determine_winner(player, computer):
    if player == computer:
        return "tie"

    if WINNING_COMBINATIONS[player] == computer:
        return "player"

    return "computer"


def play_round():
    player_choice = get_player_choice()
    computer_choice = random.choice(CHOICES)

    print(f"\nYou chose: {player_choice}")
    print(f"Computer chose: {computer_choice}")

    winner = determine_winner(player_choice, computer_choice)

    if winner == "tie":
        print("It's a tie!")
    elif winner == "player":
        print("You win!")
    else:
        print("You lose!")

    return winner


def main():
    player_wins = 0
    computer_wins = 0

    clear_console()

    print("Welcome to Rock, Paper, Scissors!")
    print("First to 2 wins takes the game.\n")

    while player_wins < 2 and computer_wins < 2:
        winner = play_round()

        if winner == "player":
            player_wins += 1
        elif winner == "computer":
            computer_wins += 1

        print(
            f"\nScore: You {player_wins} - "
            f"{computer_wins} Computer"
        )

        print()

    print("Game over!")

    if player_wins == 2:
        print("You won the best of three!")
    else:
        print("Computer won the best of three!")


if __name__ == "__main__":
    main()
