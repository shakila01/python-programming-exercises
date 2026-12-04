contacts = {
    "Ilia": "092333333",
    "Matin": "091233333",
    "Hoodin": "091345678"
}

while True:
    print("1. Search contact")
    print("2. Add contact")
    print("3. Change number")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        name = input("Enter name: ")

        if name in contacts:
            print(contacts[name])
        else:
            print("Contact not found")

    elif choice == 2:
        name = input("Enter name: ")
        number = input("Enter number: ")

        contacts[name] = number

        print("Contact added")

    elif choice == 3:
        name = input("Enter name: ")

        if name in contacts:
            number = input("Enter new number: ")
            contacts[name] = number
            print("Number changed")
        else:
            print("Contact not found")

    elif choice == 4:
        break

    else:
        print("Invalid choice")