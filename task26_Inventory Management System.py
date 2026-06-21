inventory = []

while True:
    print("\n1.Add Item")
    print("2.View Items")
    print("3.Exit")

    choice = input("Choice: ")

    if choice == "1":
        item = input("Item Name: ")
        inventory.append(item)

    elif choice == "2":
        print(inventory)

    elif choice == "3":
        break