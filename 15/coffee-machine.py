recipes = {
    "espresso": {
        "water": 50,
        "coffee": 18,
    },
    "latte": {
        "water": 200,
        "milk": 150,
        "coffee": 24,
    },
    "cappuccino": {
        "water": 250,
        "milk": 100,
        "coffee": 24,
    }
}

prices = {
    "espresso": 1.5,
    "latte": 2.5,
    "cappuccino": 3.0
}

coffee_machine_resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
}


coins = {
    "quarters": 0.25,
    "dimes": 0.10,
    "nickels": 0.05,
    "pennies": 0.01,
}


def check_resources(order):
    for ingredient in recipes[order]:
        if coffee_machine_resources[ingredient] < recipes[order][ingredient]:
            print(f"Sorry, there is not enough {ingredient}.")
            return False
    return True


def process_coins(cost):
    print(f"That's ${cost:.2f}. Please insert coins.")
    total = 0
    for coin, value in coins.items():
        count = input(f"How many {coin}? ")
        while not count.isdigit():
            count = input(f"Please enter a whole number. How many {coin}? ")
        total = round(total + int(count) * value, 2)
        if total >= cost:
            break
    return total


def process_transaction(order, total):
    cost = prices[order]
    if total < cost:
        print("Sorry, that's not enough money. Money refunded.")
        return False
    else:
        change = round(total - cost, 2)
        print(f"Here is ${change:.2f} in change.")
        for ingredient in recipes[order]:
            coffee_machine_resources[ingredient] -= recipes[order][ingredient]
        print(f"Here is your {order}. Enjoy!")
        return True


def coffee_machine():
    while True:
        order = input("What would you like? (espresso/latte/cappuccino): ").strip().lower()

        if order == "off":
            return

        if order == "report":
            for ingredient, amount in coffee_machine_resources.items():
                unit = "g" if ingredient == "coffee" else "ml"
                print(f"{ingredient.title()}: {amount}{unit}")
            continue

        if order not in recipes:
            print("Invalid selection.")
            continue

        if not check_resources(order):
            continue

        total = process_coins(prices[order])
        process_transaction(order, total)

coffee_machine()
