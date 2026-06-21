patients = []

while True:
    print("\n1.Add Patient")
    print("2.View Patients")
    print("3.Exit")

    choice = input("Choice: ")

    if choice == "1":
        name = input("Patient Name: ")
        patients.append(name)

    elif choice == "2":
        print(patients)

    elif choice == "3":
        break