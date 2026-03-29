class Employee:
    def __init__(self, emp_id, name, salary):
        self.emp_id = emp_id
        self.name = name
        self.salary = salary

employees = []

while True:
    print("\n===== Employee Management System =====")
    print("1. Add Employee")
    print("2. Show Employees")
    print("3. Highest Paid Employee")
    print("4. Total Salary Expense")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        emp_id = input("Enter ID: ")
        name = input("Enter Name: ")
        salary = float(input("Enter Salary: "))
        
        emp = Employee(emp_id, name, salary)
        employees.append(emp)
        print("Employee added!\n")

    elif choice == "2":
        if not employees:
            print("No employees found!\n")
        else:
            print("\nEmployee List:")
            for e in employees:
                print("ID:", e.emp_id, "| Name:", e.name, "| Salary:", e.salary)

    elif choice == "3":
        if not employees:
            print("No employees found!\n")
        else:
            highest = employees[0]
            for e in employees:
                if e.salary > highest.salary:
                    highest = e
            print("Highest Paid Employee:")
            print(highest.name, "-", highest.salary)

    elif choice == "4":
        total = 0
        for e in employees:
            total += e.salary
        print("Total Salary Expense:", total)

    elif choice == "5":
        print("Exiting...")
        break

    else:
        print("Invalid choice!\n")