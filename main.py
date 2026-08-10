from employee import EmployeeManager
from utils import print_table, get_input, print_header
from datetime import date


def main():
    manager = EmployeeManager()

    while True:
        print_header("Employee Management System")
        print("  1. Add Employee")
        print("  2. View All Employees")
        print("  3. View Employee by ID")
        print("  4. Update Employee")
        print("  5. Delete Employee")
        print("  6. Search Employees")
        print("  7. Update Salary")
        print("  8. Department Report")
        print("  9. Salary Report")
        print(" 10. List Departments")
        print("  0. Exit")
        print()

        choice = input("  Enter choice: ").strip()

        if choice == "1":
            print_header("Add New Employee")
            depts = manager.list_departments()
            print_table(["dept_id", "dept_name", "location"], depts)
            manager.add_employee(
                first_name = get_input("  First Name : "),
                last_name  = get_input("  Last Name  : "),
                email      = get_input("  Email      : "),
                phone      = get_input("  Phone      : "),
                dept_id    = get_input("  Dept ID    : ", cast=int),
                position   = get_input("  Position   : "),
                hire_date  = get_input("  Hire Date (YYYY-MM-DD): "),
                salary     = get_input("  Salary     : ", cast=float),
            )

        elif choice == "2":
            print_header("All Employees")
            rows = manager.view_all_employees()
            print_table(["emp_id","first_name","last_name","email",
                         "position","dept_name","salary","status"], rows)

        elif choice == "3":
            emp_id = get_input("  Enter Employee ID: ", cast=int)
            emp    = manager.view_employee(emp_id)
            if emp:
                print_table(list(emp.keys()), [emp])
            else:
                print("  ❌ Employee not found.")

        elif choice == "4":
            print_header("Update Employee")
            emp_id = get_input("  Employee ID: ", cast=int)
            print("  (Leave blank to skip a field)")
            updates = {}
            for field in ["first_name","last_name","email","phone","position","status"]:
                val = get_input(f"  New {field}: ", required=False)
                if val:
                    updates[field] = val
            if updates:
                manager.update_employee(emp_id, **updates)

        elif choice == "5":
            emp_id = get_input("  Employee ID to delete: ", cast=int)
            manager.delete_employee(emp_id)

        elif choice == "6":
            keyword = get_input("  Search keyword: ")
            rows    = manager.search_employees(keyword)
            print_table(["emp_id","first_name","last_name","email",
                         "position","dept_name"], rows)

        elif choice == "7":
            emp_id     = get_input("  Employee ID   : ", cast=int)
            new_salary = get_input("  New Salary    : ", cast=float)
            manager.update_salary(emp_id, new_salary)

        elif choice == "8":
            print_header("Department-wise Report")
            rows = manager.dept_wise_report()
            print_table(["dept_name","total_employees","avg_salary",
                         "max_salary","min_salary"], rows)

        elif choice == "9":
            print_header("Salary Report (High → Low)")
            rows = manager.salary_report()
            print_table(["emp_id","name","position","dept_name","salary"], rows)

        elif choice == "10":
            print_header("Departments")
            rows = manager.list_departments()
            print_table(["dept_id","dept_name","location"], rows)

        elif choice == "0":
            manager.close()
            print("\n  Goodbye! 👋\n")
            break

        else:
            print("  ⚠️  Invalid choice.")


if __name__ == "__main__":
    main()