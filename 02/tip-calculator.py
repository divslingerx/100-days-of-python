total_price = float(input("Enter the total price: "))
num_people = int(input("Enter the number of people: "))

options = ["10%", "15%", "20%", "30%"]

for i, option in enumerate(options, start=1):
    print(f"{i}. {option}")

while True:
    choice = input("Select an option: ")

    if choice.isdigit() and 1 <= int(choice) <= len(options):
        break

    print("Invalid selection. Try again.")


selected = options[int(choice) - 1]


print(f"A {selected}% tip is: ${total_price * float(selected.rstrip('%')) / 100:.2f}")
print(f"Total price: ${total_price + (total_price * float(selected.rstrip('%')) / 100):.2f}")
print(f"Each person should pay: ${(total_price + (total_price * float(selected.rstrip('%')) / 100)) / num_people:.2f}")

