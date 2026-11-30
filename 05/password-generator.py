
import secrets
import string

password_characters = []

num_letters = int(input("How many letters would you like in your password?\n"))
num_symbols = int(input("How many symbols would you like?\n"))
num_numbers = int(input("How many numbers would you like?\n"))

# Character pools
letters = string.ascii_lowercase
symbols = "!#$%&()*+,-./:;<=>?@[]^_{|}~"
numbers = string.digits

# Generate letters
for _ in range(num_letters):
    password_characters.append(secrets.choice(letters))

# Generate symbols
for _ in range(num_symbols):
    password_characters.append(secrets.choice(symbols))

# Generate numbers
for _ in range(num_numbers):
    password_characters.append(secrets.choice(numbers))

# Shuffle the password characters securely
secrets.SystemRandom().shuffle(password_characters)

# Convert the list into a string
password = "".join(password_characters)

print(f"Your password is: {password}")
