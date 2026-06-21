attendance = {}

while True:
    print("\n1.Mark Attendance")
    print("2.View Attendance")
    print("3.Exit")

    choice = input("Choice: ")

    if choice == "1":
        name = input("Student Name: ")
        status = input("Present/Absent: ")
        attendance[name] = status

    elif choice == "2":
        print(attendance)

    elif choice == "3":
        break