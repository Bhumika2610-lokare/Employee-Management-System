from database import Database
from datetime import date


class EmployeeManager:
    def __init__(self):
        self.db = Database()
        self.db.connect()

    def close(self):
        self.db.disconnect()

    # ─────────────────────────── ADD ───────────────────────────
    def add_employee(self, first_name, last_name, email, phone,
                     dept_id, position, hire_date, salary):
        query = """
            INSERT INTO employees
                (first_name, last_name, email, phone, dept_id, position, hire_date, salary)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """
        emp_id = self.db.execute_query(
            query,
            (first_name, last_name, email, phone, dept_id, position, hire_date, salary)
        )
        if emp_id:
            # Log into salaries table
            self.db.execute_query(
                "INSERT INTO salaries (emp_id, amount, effective_date) VALUES (%s, %s, %s)",
                (emp_id, salary, hire_date)
            )
            print(f"✅ Employee added with ID: {emp_id}")
        return emp_id

    # ─────────────────────────── VIEW ALL ──────────────────────
    def view_all_employees(self):
        query = """
            SELECT e.emp_id, e.first_name, e.last_name, e.email,
                   e.position, d.dept_name, e.salary, e.status
            FROM employees e
            LEFT JOIN departments d ON e.dept_id = d.dept_id
            ORDER BY e.emp_id
        """
        return self.db.fetch_all(query)

    # ─────────────────────────── VIEW ONE ──────────────────────
    def view_employee(self, emp_id):
        query = """
            SELECT e.*, d.dept_name
            FROM employees e
            LEFT JOIN departments d ON e.dept_id = d.dept_id
            WHERE e.emp_id = %s
        """
        return self.db.fetch_one(query, (emp_id,))

    # ─────────────────────────── UPDATE ────────────────────────
    def update_employee(self, emp_id, **kwargs):
        if not kwargs:
            print("⚠️  Nothing to update.")
            return
        set_clause = ", ".join(f"{k} = %s" for k in kwargs)
        values     = list(kwargs.values()) + [emp_id]
        query      = f"UPDATE employees SET {set_clause} WHERE emp_id = %s"
        self.db.execute_query(query, values)
        print("✅ Employee updated.")

    # ─────────────────────────── DELETE ────────────────────────
    def delete_employee(self, emp_id):
        confirm = input(f"⚠️  Delete employee {emp_id}? (yes/no): ")
        if confirm.lower() == "yes":
            self.db.execute_query("DELETE FROM employees WHERE emp_id = %s", (emp_id,))
            print("✅ Employee deleted.")
        else:
            print("Cancelled.")

    # ─────────────────────────── SEARCH ────────────────────────
    def search_employees(self, keyword):
        query = """
            SELECT e.emp_id, e.first_name, e.last_name, e.email,
                   e.position, d.dept_name
            FROM employees e
            LEFT JOIN departments d ON e.dept_id = d.dept_id
            WHERE e.first_name  LIKE %s
               OR e.last_name   LIKE %s
               OR e.email       LIKE %s
               OR d.dept_name   LIKE %s
               OR e.position    LIKE %s
        """
        kw = f"%{keyword}%"
        return self.db.fetch_all(query, (kw, kw, kw, kw, kw))

    # ─────────────────────────── SALARY ────────────────────────
    def update_salary(self, emp_id, new_salary):
        self.db.execute_query(
            "UPDATE employees SET salary = %s WHERE emp_id = %s",
            (new_salary, emp_id)
        )
        self.db.execute_query(
            "INSERT INTO salaries (emp_id, amount, effective_date) VALUES (%s, %s, %s)",
            (emp_id, new_salary, date.today())
        )
        print("✅ Salary updated and logged.")

    # ─────────────────────────── REPORTS ───────────────────────
    def dept_wise_report(self):
        query = """
            SELECT d.dept_name,
                   COUNT(e.emp_id)    AS total_employees,
                   AVG(e.salary)      AS avg_salary,
                   MAX(e.salary)      AS max_salary,
                   MIN(e.salary)      AS min_salary
            FROM departments d
            LEFT JOIN employees e ON d.dept_id = e.dept_id
            GROUP BY d.dept_name
        """
        return self.db.fetch_all(query)

    def salary_report(self):
        query = """
            SELECT e.emp_id,
                   CONCAT(e.first_name,' ',e.last_name) AS name,
                   e.position, d.dept_name, e.salary
            FROM employees e
            LEFT JOIN departments d ON e.dept_id = d.dept_id
            ORDER BY e.salary DESC
        """
        return self.db.fetch_all(query)

    def attendance_summary(self, emp_id):
        query = """
            SELECT status, COUNT(*) AS count
            FROM attendance
            WHERE emp_id = %s
            GROUP BY status
        """
        return self.db.fetch_all(query, (emp_id,))

    # ─────────────────────────── DEPARTMENTS ───────────────────
    def list_departments(self):
        return self.db.fetch_all("SELECT * FROM departments")