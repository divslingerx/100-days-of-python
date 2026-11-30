def is_leap_year(year):
    """Return True if year is a leap year.

    - divisible by 4
    - except years divisible by 100
    - unless also divisible by 400
    """
    if year % 4 == 0 and year % 100 != 0:
        return True
    elif year % 400 == 0:
        return True
    else:
        return False


print(is_leap_year(2020))
