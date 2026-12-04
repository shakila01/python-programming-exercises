balance = 5500000

while True:
    print("1. mojoudi")
    print("2. variz")
    print("3. bardasht")
    print("4. khorouj")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        print(balance)

    elif choice == 2:
        amount = int(input("Enter amount: "))
        balance = balance + amount
        print(balance)

    elif choice == 3:
        amount = int(input("Enter amount: "))

        if amount <= balance:
            balance = balance - amount
            print(balance)
        else:
            print("Not enough balance")

    elif choice == 4:
        print("Goodbye")
        break

    else:
        print("Invalid choice")