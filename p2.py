
def calculate_salary(name, days, daily_salary):
    total_salary = days * daily_salary

    if total_salary > 50000:
        tax = total_salary * 0.10
    else:
        tax = 0

    net_salary = total_salary - tax

    print(name, days, daily_salary, total_salary, tax, net_salary)


employees = [
    ("Ali", 4, 15000),
    ("Sara", 3, 18000),
    ("Omar", 2, 12000)
]

for employee in employees:
    calculate_salary(*employee)
