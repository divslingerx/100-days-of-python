
import os


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


def get_bid():
    while True:
        try:
            bid = int(input("What is your bid?: $"))

            if bid <= 0:
                print("Please enter a bid greater than $0.")
                continue

            return bid

        except ValueError:
            print("Invalid bid. Please enter a whole number.")


def get_yes_no():
    while True:
        answer = input(
            "Are there any other bidders? (y/n): "
        ).strip().lower()

        if answer == "y":
            return True

        elif answer == "n":
            return False

        else:
            print("Invalid response. Please enter y or n.")


print("Welcome to the Silent Auction!")

bids = {}

while True:
    name = input("What is your name?: ").strip()

    bid = get_bid()

    bids[name] = bid

    if not get_yes_no():
        break

    clear_screen()


highest_bid = 0
winner = ""

for bidder, amount in bids.items():
    if amount > highest_bid:
        highest_bid = amount
        winner = bidder

print(f"The winner is {winner} with a bid of ${highest_bid}!")
