import random


CARDS = {
    "1": 1,
    "2": 2,
    "3": 3,
    "4": 4,
    "5": 5,
    "6": 6,
    "7": 7,
    "8": 8,
    "9": 9,
    "10": 10,
    "jack": 10,
    "queen": 10,
    "king": 10
}

player_cards = []
computer_cards = []

def calculate_score(cards):
    score = sum(CARDS[card] for card in cards)
    if score == 21 and len(cards) == 2:
        return 0  # Blackjack
    if score > 21 and "1" in cards:
        score -= 10  # Adjust for Ace
    return score

def compare_scores(player_score, computer_score):
    if player_score == computer_score:
        return "Draw!"
    elif computer_score == 0:
        return "Lose, opponent has Blackjack!"
    elif player_score == 0:
        return "Win with a Blackjack!"
    elif player_score > 21:
        return "You went over. You lose!"
    elif computer_score > 21:
        return "Opponent went over. You win!"
    elif player_score > computer_score:
        return "You win!"
    else:
        return "You lose!"

def play_round():
    player_cards.clear()
    computer_cards.clear()

    # Deal initial cards
    deal_card = lambda: random.choice(list(CARDS.keys()))
    for _ in range(2):
        player_cards.append(deal_card())
        computer_cards.append(deal_card())

    print(f"Your cards: {player_cards}, current score: {calculate_score(player_cards)}")
    print(f"Computer's first card: {computer_cards[0]}")

    game_over = False

    while not game_over:
        if calculate_score(player_cards) == 21 or calculate_score(computer_cards) == 21 or calculate_score(player_cards) > 21:
            game_over = True
        else:
            should_continue = input("Type 'y' to get another card, type 'n' to pass:\n").lower()
            if should_continue == 'y':
                player_cards.append(deal_card())
                print(f"Your cards: {player_cards}, current score: {calculate_score(player_cards)}")
            else:
                game_over = True

    while calculate_score(computer_cards) < 17:
        computer_cards.append(deal_card())

    print(f"Your final hand: {player_cards}, final score: {calculate_score(player_cards)}")
    print(f"Computer's final hand: {computer_cards}, final score: {calculate_score(computer_cards)}")
    print(compare_scores(calculate_score(player_cards), calculate_score(computer_cards)))
    
    play_again = input("Do you want to play a game of Blackjack? Type 'y' or 'n':\n").lower()
    if play_again == 'y':
        play_round()
        
play_game = input("Do you want to play a game of Blackjack? Type 'y' or 'n':\n").lower()

if play_game == 'y':
    play_round()