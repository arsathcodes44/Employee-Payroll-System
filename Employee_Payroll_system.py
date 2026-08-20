#Employee List
employee = []

#Add Employee
def add_employee():
    employee_id = input("Enter Employee ID : ")
    employee_name = input("Enter Name :")
    employee_dept = input("enter Department : ")
    basic_salary =  float(input("Enter Basic Salary : "))
    allowance = float(input("Enter Allowance : "))
    deduction =  float(input("Enter Deduction : "))


    employee.append({
        "id" : employee_id,
        "name" : employee_name,
        "department" : employee_dept,
        "basic_salary" : basic_salary,
        "allowance" : allowance,
        "deduction" : deduction
    })

#view Employee
def view_employees():
    if not employee:
        print("There are no employees yet.")
    else:
        for emp in employee:
            print(emp)

#search Employee
def search_employee():
    employee_id = input("Enter Employee ID : ")
    found = False

    for emp in employee:
        if emp["id"] == employee_id:
            print(emp)
            found = True

    if not found:
        print("Employee not found")

#Calculate Salary 
def calculate_salary():
    employee_id = input("Enter Employee ID : ")
    found = False

    for emp in employee:
        if emp["id"] == employee_id:
            gross_salary = emp["basic_salary"] + emp["allowance"]
            net_salary = gross_salary - emp["deduction"]
            found = True

            print("Gross Salary",gross_salary)
            print("Net Salary", net_salary)

    if not found:
        print("Employee not found")

#generate payslip
def generate_payslip():
    employee_id = input("Enter Employee ID : ")
    found = False

    for emp in employee:
        if emp["id"] == employee_id:
             gross_salary = emp["basic_salary"] + emp["allowance"]
             net_salary = gross_salary - emp["deduction"]

             print("----------PAYSLIP----------")
             print("Employee ID:",emp["id"])
             print("Employee name:",emp["name"])
             print("Department  :", emp["department"])
             print("Basic Salary:", emp["basic_salary"])
             print("Allowance   :", emp["allowance"])
             print("Gross Salary:", gross_salary)
             print("Deduction   :", emp["deduction"])
             print("Net Salary  :", net_salary)
             print("---------------------------")

             found = True 


    if not found:
        print("Employee not found!")

#Update Employee
def update_employee():
    employee_id = input("Enter Employee ID:")
    found = False 

    for emp in employee:
        if emp["id"] == employee_id:
            new_salary = float(input("Enter New Basic Salary : "))
            emp["basic_salary"] = new_salary
            print("Employee salary updated successfully!")
            found = True 

    if not found:
        print("Employee not found!")

#Delete Employee
def delete_employee():
    employee_id = input("Enter Employee ID : ")
    found = False 

    for emp in employee:
        if emp["id"] == employee_id:
            employee.remove(emp)
            print("Employee removed successfully!")
            found = True 
            break

    if not found:
        print("Employee not found!")

#user connect 
while True:
    print("\n===== EMPLOYEE PAYROLL SYSTEM =====")
    print("1. Add Employee")
    print("2. View Employees")
    print("3. Search Employee")
    print("4. Calculate Salary")
    print("5. Generate Payslip")
    print("6. Update Employee")
    print("7. Delete Employee")
    print("8. Exit")

    choice = input("Enter your choice : ")

    if choice == "1":
        add_employee()

    elif choice == "2":
        view_employees()

    elif choice == "3":
        search_employee()

    elif choice == "4":
        calculate_salary()

    elif choice == "5":
        generate_payslip()

    elif choice == "6":
        update_employee()

    elif choice == "7":
        delete_employee()

    elif choice == "8":
        print("Thank you for using Employee Payroll System!")
        break

    else:
        print("Invalid choice!")