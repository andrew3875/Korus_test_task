import csv
import sys
import os
from datetime import datetime
from collections import defaultdict


def read_employees(file_path):
    employees = []
    with open(file_path, encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            employees.append((
                int(row['ID']),
                row['NAME1'],
                row['NAME2'],
                row['NAME3']
            ))
    return employees


def read_salaries(file_path):
    salaries = []
    with open(file_path, encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            salaries.append((
                int(row['ID']),
                datetime.strptime(row['dt'], '%Y-%m-%d').date(),
                row['Salary_Type'],
                float(row['Amount'])
            ))
    return salaries


def read_emails(file_path):
    emails = []
    with open(file_path, encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            emails.append((
                int(row['ID']),
                int(row['Empl_ID']),
                row['Email']
            ))
    return emails


def build_employee_dict(employees_data):
    return {
        emp_id: f"{name3} {name1} {name2}"
        for emp_id, name3, name1, name2 in employees_data
    }


def calculate_averages(salaries_data):
    salary_sum = defaultdict(float)
    salary_count = defaultdict(int)
    bonus_sum = defaultdict(float)
    bonus_count = defaultdict(int)

    for emp_id, dt, type, amount in salaries_data:
        if dt.year != 2020:
            continue

        if type == 'salary':
            salary_sum[emp_id] += amount
            salary_count[emp_id] += 1
        elif type == 'bonus':
            bonus_sum[emp_id] += amount
            bonus_count[emp_id] += 1

    averages = {}
    all_ids = set(salary_sum) | set(bonus_sum)

    for emp_id in all_ids:
        avg_salary = salary_sum[emp_id] / salary_count[emp_id] if salary_count[emp_id] else 0.0
        avg_bonus = bonus_sum[emp_id] / bonus_count[emp_id] if bonus_count[emp_id] else 0.0
        averages[emp_id] = (avg_salary, avg_bonus)

    return averages


def build_email_dict(emails_data):
    email_dict = defaultdict(list)
    for _, emp_id, email in emails_data:
        email_dict[emp_id].append(email)
    return email_dict


def generate_report(employees_data, salaries_data, emails_data):
    emp_dict = build_employee_dict(employees_data)
    avg_dict = calculate_averages(salaries_data)
    email_dict = build_email_dict(emails_data)

    printed_rows = set()

    for emp_id, fio in emp_dict.items():
        salary, bonus = avg_dict.get(emp_id, (0.0, 0.0))
        for email in email_dict.get(emp_id, ['']):
            row = (emp_id, fio, salary, bonus, email)
            if row not in printed_rows:
                print(f"{emp_id}, {fio}, {salary}, {bonus}, {email}")
                printed_rows.add(row)


def main():
    if len(sys.argv) != 4:
        print("Запуск: python generate_report.py employees.csv salary.csv emails.csv")
        sys.exit(1)

    emp_path, sal_path, email_path = sys.argv[1:4]

    for path in (emp_path, sal_path, email_path):
        if not os.path.isfile(path):
            print(f"Файл не найден: {path}")
            sys.exit(1)

    employees = read_employees(emp_path)
    salaries = read_salaries(sal_path)
    emails = read_emails(email_path)
    generate_report(employees, salaries, emails)


if __name__ == "__main__":
    main()