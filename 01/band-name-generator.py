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

name = ask_until_valid("What is your pets name", lambda x: len(x) > 0, "Please enter a valid name.")
where = ask_until_valid("Where are you from", lambda x: len(x) > 0, "Please enter a valid location.")

print(f"Your band name is {where} {name}.")
