employeeDatabase = {
    101: {'name': 'Satya', 'age': 27, 'department': 'HR', 'salary': 50000},
    102 : {'name': 'Ravi', 'age': 30, 'department': 'Sales', 'salary': 45000},
    103 : {'name': 'Miles', 'age': 32, 'department': 'Business Operations', 'salary': 95000}
    }

def add_employee():
    while True:
        try:
            userInput = input("Please Enter Employee ID: ").strip()
            emp_ID = int(userInput)
            if emp_ID in employeeDatabase:
                print(f"Employee ID {emp_ID} Already Exists, Please Try Another")
            else:
                break
        except ValueError:
            print("Invalid Input, Please Enter Employee ID Number")
            
    while True:
        name = input("Name: ")
        if name.strip():
            name = name.strip()
            break
        else:
            print("Name Cannot Be Blank. Please Try Again.")
    
    while True:
        try:
            userInput = input("Age: ")
            age = int(userInput)
            if 18 <= age < 120:
                break
            elif age < 18:
                print("Employee Must Be At Least 18")
            else:
                print("Please Enter A Valid Age")
        except ValueError:
            print("Invalid Input, Please Enter Employee Age")
            
    while True:
        department = input("Department: ")
        if department.strip():
            department = department.strip()
            break
        else:
            print("Department Cannot Be Blank. Please Try Again.")
            
    while True:
        try:
            userInput = input("Salary: ")
            salary = int(userInput)
            if salary > 0:
                break
            else:
                print("Salary Cannot Be Negative or Zero")
        except ValueError:
            print("Invalid Input, Please Enter Employee Salary")
             
    newEmployeeData = {emp_ID : {'name': name, 'age': age, 'department': department, 'salary': salary}}    
    print("Confirm Employee Details \n", newEmployeeData)
    
    while True:
        confirmDetails = input("Proceed Adding Employee (Y/N)?").strip()
        confirmDetails = confirmDetails.upper()
        if confirmDetails == "Y":
            employeeDatabase.update(newEmployeeData)
            print(f"Employee {name} Has Been Successfully Added To Employee ID {emp_ID} ")
            print(employeeDatabase[emp_ID])
            break
        elif confirmDetails == "N":
            print("Employee Not Added")
            break
        else:
            print("Please Select Y or N")
    
def view_employees():
    if len(employeeDatabase) == 0:
        print("No Employees Available")
        return
    else:
        print(f"{'ID':>6} {'Name':<20} {'Age':>5} {'Department':<28} {'Salary':>12}")
        print("-" * 75)
        for emp_id in sorted(employeeDatabase.keys()):
            emp = employeeDatabase[emp_id]
            print(f"{emp_id:>6} {emp['name']:<20} {emp['age']:>5} {emp['department']:<28} {emp['salary']:>12,}")
            
def search_employee():
    while True:
        try:
            userInput = input("Enter Employee ID To Search: ").strip()
            idInput = int(userInput)
            if idInput > 0:
                if idInput in employeeDatabase:
                    emp = employeeDatabase[idInput]
                    print(f"{'ID':>6} {'Name':<20} {'Age':>5} {'Department':<28} {'Salary':>12}")
                    print("-" * 75)
                    print(f"{idInput:>6} {emp['name']:<20} {emp['age']:>5} {emp['department']:<28} {emp['salary']:>12,}")
                    break
                else:
                    print("Employee Not Found")
            else:
                print("Please Enter A Valid Employee ID")
        except ValueError:
            print("Please Enter Employee ID Only")

def main_menu():
    
    while True:
        print("1. add Employee \n2. View All Employees \n3. Search for Employee \n4. Exit")
        choice = input("Enter choice (1-4): ").strip()
        if choice == "1":
            add_employee()
        elif choice == "2":
            view_employees()
        elif choice == "3":
            search_employee()
        elif choice == "4":
            print("Thank You, Have A Great Day")
            break
        else:
            print("Invalid Choice, Please Try Again")
            


main_menu()