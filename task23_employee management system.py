employees = []

while True:
    print("\n1.Add Employee")
    print("2.View Employees")
    print("3.Exit")

    choice = input("Choice: ")

    if choice == "1":
        name = input("Employee Name: ")
        employees.append(name)

    elif choice == "2":
        print(employees)

    elif choice == "3":
        break