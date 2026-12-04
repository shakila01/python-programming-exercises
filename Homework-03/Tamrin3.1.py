age = int(input("enter your age: "))
if age >= 1 and age < 6:
    print("you are infant")
elif age >= 6 and age < 18:
    print("you are teenager")
elif age >= 18 and age < 45:
    print("you are young")
elif age >= 45 and age < 60:
    print("you are middle-age")
elif age > 60:
    print("you are old")
else:
    print("age is not valid")