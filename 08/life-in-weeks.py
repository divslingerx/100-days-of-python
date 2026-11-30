def life_in_weeks(age: int) -> str:
    years_left = 90 - age
    weeks = years_left * 52
    print(f"You have {weeks} weeks left.")


life_in_weeks(30)