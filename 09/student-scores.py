student_scores = {
    'Harry': 88,
    'Ron': 78,
    'Hermione': 95,
    'Draco': 75,
    'Neville': 60
}

def grade(obj):
    ro = {}

    for key, value in obj.items():
        if value >= 91:
            ro[key] = "Outstanding"
        elif value >= 81:
            ro[key] = "Exceeds Expectations"
        elif value >= 71:
            ro[key] = "Acceptable"
        else:
            ro[key] = "Fail"

    return ro

student_grades = grade(student_scores)

print(student_grades)