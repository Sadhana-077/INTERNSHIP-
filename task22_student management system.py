students = []

while True:
    print("\n1.Add Student")
    print("2.View Students")
    print("3.Exit")

    choice = input("Choice: ")

    if choice == "1":
        name = input("Student Name: ")
        students.append(name)

    elif choice == "2":
        print(students)

    elif choice == "3":
        break