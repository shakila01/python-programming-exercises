import logging

logging.basicConfig(
    filename="cafe.log",
    level=20,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger()

menu = {}

try:
    with open(file="menu.txt", mode="r") as f:
        content = f.readlines()

    for i in range(len(content)):
        food_info = content[i].split()
        food_id = food_info[0]
        food_name = food_info[1]
        food_price = int(food_info[2])

        menu[food_id] = {
            "name": food_name,
            "price": food_price
        }
        logger.info(
            msg=f"Information of food id {food_id} "
                f"with name {food_name} was read."
        )

except FileNotFoundError as e:
    logger.error(msg=e)
    print("Menu file not found!")

except ValueError as e:
    logger.error(msg=e)
    print("Invalid price in menu file!")

except IndexError as e:
    logger.error(msg=e)
    print("Menu file has wrong format!")


if len(menu) > 0:
    print("Welcome to Cafe Restaurant")
    print("------ MENU ------")

    for food_id, food_info in menu.items():
        print(f"{food_id}. {food_info['name']} - {food_info['price']}")

    order = {}

    while True:
        choice = input("Enter food id (0 to finish): ")

        if choice == "0":
            break

        if choice not in menu:
            print("Food id not found!")
            logger.warning(msg=f"Invalid food id: {choice}")
            continue

        try:
            quantity = int(input("Enter quantity: "))
        except ValueError as e:
            logger.error(msg=e)
            print("Please enter a valid number!")
            continue

        if quantity <= 0:
            print("Quantity must be positive!")
            logger.warning(msg=f"Invalid quantity: {quantity}")
            continue

        if choice in order:
            order[choice]["quantity"] += quantity
        else:
            order[choice] = {
                "name": menu[choice]["name"],
                "price": menu[choice]["price"],
                "quantity": quantity
            }
        logger.info(msg=f"{quantity} of {menu[choice]['name']} was added.")

    print()
    print("------ INVOICE ------")
    total = 0

    for food_id, food_info in order.items():
        cost = food_info["price"] * food_info["quantity"]
        total += cost
        print(f"{food_info['name']} | {food_info['quantity']} | {cost}")

    print("---------------------")
    print(f"Total Price: {total}")
    logger.info(msg=f"Invoice was printed. Total: {total}")