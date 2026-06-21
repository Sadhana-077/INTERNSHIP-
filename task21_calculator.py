while True:
    print("\n1.Add")
    print("2.Subtract")
    print("3.Exit")

    choice = input("Choice: ")

    if choice == "1":
        a = int(input("First Number: "))
        b = int(input("Second Number: "))
        print("Result:", a + b)

    elif choice == "2":
        a = int(input("First Number: "))
        b = int(input("Second Number: "))
        print("Result:", a - b)

    elif choice == "3":
        break