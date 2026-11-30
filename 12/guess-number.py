import random

difficulty_levels = {
    "easy": 10,
    "medium": 5,
    "hard": 3
}

def guess_number():
    print("Welcome to the Number Guessing Game!")
    print("I'm thinking of a number between 1 and 100.")

    number_to_guess = random.randint(1, 100)

    difficulty = input("Choose a difficulty. Type 'easy', 'medium', or 'hard': ").lower()
    attempts = difficulty_levels.get(difficulty, 5)  # Default to medium if invalid input

    while attempts > 0:
        print(f"You have {attempts} attempts remaining to guess the number.")
        guess = int(input("Make a guess: "))

        if guess < number_to_guess:
            print("Too low.")
        elif guess > number_to_guess:
            print("Too high.")
        else:
            print(f"You got it! The answer was {number_to_guess}.")
            return

        attempts -= 1

        if attempts == 0:
            print(f"You've run out of guesses. The number was {number_to_guess}.")
            
if __name__ == "__main__":
    guess_number()