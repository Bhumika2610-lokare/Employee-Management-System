<div align="center">

# 🧑‍💼 Employee Management System

**A Python + MySQL based Employee Management System with a CLI app and a Tkinter desktop GUI.**

Python &nbsp;•&nbsp; MySQL &nbsp;•&nbsp; Tkinter

</div>

---

## 📖 Overview

This project manages employee records, department data, and salary history through a MySQL relational database, accessible via **two interfaces**:

- 🖥️ A **command-line app** (`main.py`)
- 🎨 A **Tkinter desktop GUI app** (`gui_app.py`)

---

## ✨ Features

### 🎨 GUI App (`gui_app.py`)

| Screen | What it does |
|---|---|
| 📊 **Dashboard** | Stat cards for Total Employees, Departments, Average Salary, Active Staff + a "Recent Employees" table |
| ➕ **Add Employee** | Registers a new employee (name, email, phone, position, hire date, salary, department, status) and logs the initial salary into `salaries` |
| 👥 **All Employees** | Full employee table with live filter by name/email/department, plus right-click ✏️ **Edit** / 🗑️ **Delete** actions |
| 🔍 **Search** | Keyword search across name, email, department, and position |
| 💰 **Salary Update** | Look up an employee by ID, view current salary, and update it (logs the change to `salaries`) |
| 📈 **Reports** | Tabbed view — 🏢 Department report, 💰 Salary report, 📋 Salary history |

### 🖥️ CLI App (`main.py`)

- ➕ Add Employee
- 👥 View All Employees
- 🔎 View Employee by ID
- ✏️ Update Employee
- 🗑️ Delete Employee
- 🔍 Search Employees
- 💰 Update Salary
- 🏢 Department Report
- 📊 Salary Report
- 📋 List Departments

> ⚠️ **Note:** `attendance_summary` exists in `employee.py` and the `attendance` table exists in `schema.sql`, but attendance is **not currently exposed** as a menu option in `main.py` or as a screen in `gui_app.py`.

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| 🐍 Language | Python 3 |
| 🗄️ Database | MySQL |
| 🔌 DB Driver | `mysql-connector-python` |
| 🎨 GUI | Tkinter / ttk |

---

## 📂 Project Structure

```
employee-management-system/
├── 🖥️ main.py          # CLI application entry point
├── 🎨 gui_app.py        # Tkinter GUI application
├── 🗄️ database.py       # Database class (connect, execute_query, fetch_all, fetch_one)
├── 🧠 employee.py        # EmployeeManager class — business logic used by main.py
├── ⚙️ config.py          # MySQL connection settings (DB_CONFIG)
├── 🧰 utils.py           # CLI helpers: print_table, get_input, print_header
├── 🗃️ schema.sql         # Database + table creation and seed data
├── 🔑 reset.sql          # Resets local MySQL root password
└── 📄 README.md
```

---

## 🧩 Database Schema (`schema.sql`)

**Database:** `emp_management`

| Table | Key Columns |
|---|---|
| 🏢 `departments` | `dept_id`, `dept_name`, `location` |
| 👤 `employees` | `emp_id`, `first_name`, `last_name`, `email`, `phone`, `dept_id` (FK), `position`, `hire_date`, `salary`, `status` (`Active` / `Inactive` / `On Leave`) |
| 💰 `salaries` | `salary_id`, `emp_id` (FK, `ON DELETE CASCADE`), `amount`, `effective_date` |
| 📅 `attendance` | `attendance_id`, `emp_id` (FK, `ON DELETE CASCADE`), `date`, `status` (`Present` / `Absent` / `Half Day` / `Leave`) |

📌 `schema.sql` also seeds **4 departments** and **5 sample employees**.

---

## 🚀 Setup

### 1️⃣ Install dependencies
```bash
pip install mysql-connector-python
```

### 2️⃣ Create the database
```bash
mysql -u root -p < schema.sql
```

### 3️⃣ Configure database credentials
Edit `config.py`:
```python
DB_CONFIG = {
    "host":     "localhost",
    "user":     "your_user",
    "password": "your_password",
    "database": "emp_management",
    "port":     3306,
}
```

### 4️⃣ Run the app

**CLI:**
```bash
python main.py
```

**GUI:**
```bash
python gui_app.py
```


