def ask_user(s):
    if s.endswith("?"):
        return input(s + " ")
    else:
        return input(s + "? ")


def ask_until_valid(prompt, validator, error_message):
    while True:
        answer = ask_user(prompt)

        if validator(answer):
            return answer

        print(error_message)

name = ask_until_valid("What is your name", lambda x: len(x) > 0, "Please enter a valid name.")
where = ask_until_valid("Where are you from", lambda x: len(x) > 0, "Please enter a valid location.")
age = ask_until_valid("How old are you", lambda x: x.isdigit() and int(x) > 0, "Please enter a valid age.")

print(f"Hello {name}, you are {age} years old and from {where}.")
print(f"Your name is {len(name)} characters long.")