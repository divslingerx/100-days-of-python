def calculate_love_score(name1, name2):
    TRUE_STRING = "true"
    LOVE_STRING = "love"
    true_count = 0
    love_count = 0

    for i in TRUE_STRING:
        true_count += name1.lower().count(i)
        true_count += name2.lower().count(i)

    for i in LOVE_STRING:
        love_count += name1.lower().count(i)
        love_count += name2.lower().count(i)

    print(str(true_count) + str(love_count))



