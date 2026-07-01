attendance = {}

while True:
    print("\n===== Attendance Management System =====")
    print("1. Mark Attendance")
    print("2. View Attendance")
    print("3. Save Attendance")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        name = input("Enter student name: ")
        status = input("Enter attendance (Present/Absent): ")
        attendance[name] = status
        print("Attendance marked successfully!")

    elif choice == "2":
        if attendance:
            print("\nAttendance Record:")
            for name, status in attendance.items():
                print(name, "-", status)
        else:
            print("No attendance records found.")

    elif choice == "3":
        with open("attendance.txt", "w") as file:
            for name, status in attendance.items():
                file.write(name + " : " + status + "\n")
        print("Attendance saved successfully!")

    elif choice == "4":
        print("Thank you for using Attendance Management System.")
        break

    else:
        print("Invalid choice! Please try again.")