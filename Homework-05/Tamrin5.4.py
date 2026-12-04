appointments = []

while True:
    print("Appointment Management")
    print("1. Add appointment")
    print("2. Show all appointments")
    print("3. Search appointment")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        title = input("Enter appointment title: ")

        if title == "":
            print("Title cannot be empty!")

        else:
            date = input("Enter date: ")
            time = input("Enter time: ")

            appointment = {
                "Title": title,
                "Date": date,
                "Time": time
            }

            appointments.append(appointment)
            print("Appointment added.")

    elif choice == "2":
        if len(appointments) == 0:
            print("No appointments registered.")

        else:
            for appointment in appointments:
                print("-" * 30)
                print("Title:", appointment["Title"])
                print("Date:", appointment["Date"])
                print("Time:", appointment["Time"])

    elif choice == "3":
        search_title = input("Enter appointment title: ")
        found = False

        for appointment in appointments:
            if search_title.lower() in appointment["Title"].lower():
                print("Title:", appointment["Title"])
                print("Date:", appointment["Date"])
                print("Time:", appointment["Time"])
                found = True

        if found == False:
            print("Appointment not found.")

    elif choice == "4":
        break

    else:
        print("Invalid choice.")

    print()