# Ankit Kumar Prajapati
# ERP - RU-25-10215

class Employee:
    def __init__(self, emp_id, name):
        self.emp_id = emp_id
        self.name = name

    def calculate_salary(self):
        return 0

    def display(self):
        print("\nEmployee ID:", self.emp_id)
        print("Employee Name:", self.name)
        print("Salary:", self.calculate_salary())


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, monthly_salary, bonus):
        super().__init__(emp_id, name)
        self.monthly_salary = monthly_salary
        self.bonus = bonus

    def calculate_salary(self):
        return self.monthly_salary + self.bonus


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, hours, rate):
        super().__init__(emp_id, name)
        self.hours = hours
        self.rate = rate

    def calculate_salary(self):
        return self.hours * self.rate


class Intern(Employee):
    def __init__(self, emp_id, name, stipend):
        super().__init__(emp_id, name)
        self.stipend = stipend

    def calculate_salary(self):
        return self.stipend


employees = []

while True:
    print("\n--- Employee Payroll System ---")
    print("1. Add Full-Time Employee")
    print("2. Add Part-Time Employee")
    print("3. Add Intern")
    print("4. Display All Employees")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        emp_id = input("Enter Employee ID: ")
        name = input("Enter Employee Name: ")
        salary = float(input("Enter Monthly Salary: "))
        bonus = float(input("Enter Bonus: "))

        emp = FullTimeEmployee(emp_id, name, salary, bonus)
        employees.append(emp)
        print("Full-Time Employee Added.")

    elif choice == "2":
        emp_id = input("Enter Employee ID: ")
        name = input("Enter Employee Name: ")
        hours = float(input("Enter Working Hours: "))
        rate = float(input("Enter Hourly Rate: "))

        emp = PartTimeEmployee(emp_id, name, hours, rate)
        employees.append(emp)
        print("Part-Time Employee Added.")

    elif choice == "3":
        emp_id = input("Enter Employee ID: ")
        name = input("Enter Employee Name: ")
        stipend = float(input("Enter Monthly Stipend: "))

        emp = Intern(emp_id, name, stipend)
        employees.append(emp)
        print("Intern Added.")

    elif choice == "4":
        if not employees:
            print("No Employees Found.")
        else:
            for emp in employees:
                emp.display()

    elif choice == "5":
        print("Payroll System Closed.")
        break

    else:
        print("Invalid Choice!")