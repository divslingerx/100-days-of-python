
import string

alphabet = list(string.ascii_lowercase)


def caesar(original_text, shift_amount, direction):
    result = ""

    if direction == "decode":
        shift_amount *= -1

    for letter in original_text:
        if letter not in alphabet:
            result += letter
        else:
            shifted_position = alphabet.index(letter) + shift_amount
            shifted_position %= len(alphabet)
            result += alphabet[shifted_position]

    print(f"Here is the {direction}d result: {result}")


should_continue = True

while should_continue:
    direction = input("Type 'encode' to encrypt, or 'decode' to decrypt:\n").lower()
    text = input("Type your message:\n").lower()
    shift = int(input("Type the shift number:\n"))

    shift %= 26

    caesar(text, shift, direction)

    restart = input("Type 'yes' to go again, or 'no' to stop:\n").lower()

    if restart == "no":
        should_continue = False
        print("Goodbye!")
