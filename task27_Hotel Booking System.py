rooms = 5

while True:
    print("\n1.Book Room")
    print("2.View Available Rooms")
    print("3.Exit")

    choice = input("Choice: ")

    if choice == "1":
        if rooms > 0:
            rooms -= 1
            print("Room Booked")
        else:
            print("No Rooms Available")

    elif choice == "2":
        print("Available Rooms:", rooms)

    elif choice == "3":
        break