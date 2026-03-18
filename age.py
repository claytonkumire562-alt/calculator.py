a = input("what is your birthyear\n")
print("your age" + str( 2026 - int(a)) + "years old")


from datetime import date

def age (birth_date):
    today = date.today()
    return today.year - birth_date.year - ((today.month, today.day) < (birth_date.month,birth_date.day))

    my_age = age(date(1996, 1, 12))
    print(f"Age: {my_age}")