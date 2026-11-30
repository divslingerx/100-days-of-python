import random
import os

from game_data import data
from art import logo, vs


def clear_console():
    os.system("cls" if os.name == "nt" else "clear")


def format_account(account):
    """Return a formatted description of an account."""
    return (
        f"{account['name']}, "
        f"a {account['description']}, "
        f"from {account['country']}"
    )


def check_answer(guess, account_a, account_b):
    """Return True if the user's guess is correct."""

    if account_a["follower_count"] > account_b["follower_count"]:
        return guess == "a"

    return guess == "b"


def get_random_account(previous_account=None):
    """Choose a random account, avoiding the previous one."""

    account = random.choice(data)

    while account == previous_account:
        account = random.choice(data)

    return account


def play_game():
    score = 0
    account_a = get_random_account()
    game_should_continue = True

    while game_should_continue:
        clear_console()

        print(logo)
        print(f"Your current score: {score}\n")

        account_b = get_random_account(account_a)

        print(f"Compare A: {format_account(account_a)}")
        print(vs)
        print(f"Against B: {format_account(account_b)}")

        guess = input(
            "\nWho has more followers? Type 'A' or 'B': "
        ).lower()

        while guess not in ["a", "b"]:
            guess = input(
                "Please enter 'A' or 'B': "
            ).lower()

        clear_console()
        print(logo)

        is_correct = check_answer(
            guess,
            account_a,
            account_b
        )

        if is_correct:
            score += 1
            account_a = account_b

            print(f"You're right! Current score: {score}")

        else:
            print(f"Sorry, that's wrong. Final score: {score}")
            game_should_continue = False


play_game()
