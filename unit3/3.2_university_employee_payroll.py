# Name: VINEET VIDYARTHI
# ERP / Roll Number: 11679
# Section: 3A
# Unit: 3 - Object-Oriented Programming in Python
# Question Number: 3.2

import csv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent


class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = float(base_salary)

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return f"{self.emp_id} | {self.name} | {self.department}"


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra, da, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra = float(hra)
        self.da = float(da)
        self.bonus = float(bonus)

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate = float(hourly_rate)
        self.hours_worked = float(hours_worked)

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_factor):
        super().__init__(emp_id, name, department, 0)
        self.stipend = float(stipend)
        self.attendance_factor = float(attendance_factor)

    def calculate_salary(self):
        return self.stipend * self.attendance_factor


def build_sample_employees():
    return [
        FullTimeEmployee("E101", "Aditi Sharma", "Computer Science", 42000, 8000, 3500, 5000),
        FullTimeEmployee("E102", "Rahul Verma", "Mathematics", 38000, 7000, 3200, 2500),
        PartTimeEmployee("P201", "Neha Singh", "Library", 450, 52),
        PartTimeEmployee("P202", "Karan Das", "Sports", 500, 40),
        Intern("I301", "Riya Gupta", "Computer Science", 12000, 0.95),
        Intern("I302", "Arjun Kumar", "Administration", 10000, 0.90),
    ]


def main():
    employees = build_sample_employees()  # mixed objects in one list
    report_path = BASE_DIR / "payroll_report.csv"
    total = 0.0
    print("UNIVERSITY EMPLOYEE & PAYROLL REPORT")
    print(f"{'ID':<8}{'Employee':<18}{'Department':<22}{'Type':<18}{'Monthly Salary':>16}")
    print("-" * 82)
    rows = []
    for employee in employees:  # polymorphic method call
        salary = employee.calculate_salary()
        total += salary
        employee_type = type(employee).__name__
        print(f"{employee.emp_id:<8}{employee.name:<18}{employee.department:<22}{employee_type:<18}{salary:>16.2f}")
        rows.append({
            "Employee_ID": employee.emp_id,
            "Name": employee.name,
            "Department": employee.department,
            "Employee_Type": employee_type,
            "Monthly_Salary": f"{salary:.2f}",
        })

    print("-" * 82)
    print(f"Total monthly payroll expenditure: Rs. {total:.2f}")
    with report_path.open("w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
    print(f"Payroll report saved to: {report_path.name}")


if __name__ == "__main__":
    main()
