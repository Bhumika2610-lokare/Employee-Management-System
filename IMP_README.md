# 🧑‍💼 Employee Management System — GUI Edition
> Built with **Python 3.12** · **MySQL 8.0** · **Tkinter GUI**  
> By **Bhumika Lokare** | Created: April 2026

---

## 📁 Project Structure

```
Employee_Management_System/
├── gui_app.py       → ⭐ MAIN FILE — Launch this to open the GUI
├── main.py          → Old CLI version (optional, can keep as backup)
├── employee.py      → Business logic (used by CLI)
├── database.py      → MySQL connection handler (used by CLI)
├── config.py        → DB credentials (used by CLI)
├── utils.py         → Display helpers (used by CLI)
├── schema.sql       → Database + tables + seed data
├── reset.sql        → MySQL password reset file (keep this!)
└── README.md        → This file
```

> ✅ **To run the project, you only need:** `gui_app.py` + MySQL running

---

## ⚙️ One-Time Setup (Do this only ONCE)

### Step 1 — Verify Python is installed
Open Command Prompt and run:
```cmd
python --version
```
You should see: `Python 3.12.x` ✅

---

### Step 2 — Install MySQL driver
```cmd
pip install mysql-connector-python
```
Wait for: `Successfully installed mysql-connector-python` ✅

---

### Step 3 — Set up the database in MySQL Workbench
1. Open **MySQL Workbench**
2. Click **Local instance MySQL80**
3. Enter your password: `bhumi123`
4. Go to **File → Open SQL Script**
5. Select `schema.sql` from your project folder
6. Click the ⚡ **Execute** button
7. You should see `emp_management` appear under **Schemas** on the left ✅

---

### Step 4 — Check the password in gui_app.py
Open `gui_app.py` and verify this section at the top:

```python
DB_CONFIG = {
    "host":     "localhost",
    "user":     "root",
    "password": "bhumi123",   # ← your MySQL password
    "database": "emp_management",
    "port":     3306,
}
```

---

## ▶️ How to Run the Project (Every Time)

### Option A — Double-click
Simply **double-click** `gui_app.py` — the GUI window will open directly!

### Option B — Command Prompt
```cmd
cd C:\Users\bhumi\Downloads\Projects\Employee_Management_System
python gui_app.py
```

### ✅ You should see this window open:

```
┌─────────────────────────────────────────────────────┐
│  👤 EMS Pro        │  Employee Management System    │
│  ─────────────     │  ─────────────────────────      │
│  🏠 Dashboard      │   📊 Stats Cards                │
│  ➕ Add Employee   │   👥 Recent Employees Table     │
│  👥 All Employees  │                                 │
│  🔍 Search         │                                 │
│  💰 Salary Update  │                                 │
│  📊 Reports        │                                 │
│  ─────────────     │                                 │
│  👩‍💼 Bhumika Lokare │                                 │
└─────────────────────────────────────────────────────┘
```

---

## 🖥️ GUI Features Guide

| Section | How to use |
|---|---|
| 🏠 **Dashboard** | Opens by default. Shows total employees, departments, avg salary, active staff + recent employees |
| ➕ **Add Employee** | Fill the form and click **Save Employee**. All fields marked * are required |
| 👥 **All Employees** | View all employees. Use the filter box to search live. Click **Actions** column to Edit or Delete |
| 🔍 **Search** | Type any keyword (name/email/department/position) and press Enter or click Search |
| 💰 **Salary Update** | Enter Employee ID → it auto-shows current salary → enter new salary → click Update |
| 📊 **Reports** | 3 tabs: Department Report · Salary Report · Salary History |

### How to Edit or Delete an Employee:
1. Go to **All Employees**
2. Click on the **✏️ Edit   🗑 Delete** cell in the Actions column
3. A menu pops up — choose Edit or Delete

---

## 🗄️ Database Details

| Item | Value |
|---|---|
| Database name | `emp_management` |
| MySQL user | `root` |
| Password | `bhumi123` |
| Host | `localhost` |
| Port | `3306` |

### Tables created by schema.sql:

| Table | Purpose |
|---|---|
| `employees` | Main employee records |
| `departments` | Department list with locations |
| `salaries` | Full salary history log |
| `attendance` | Daily attendance records |

### Seed Data (pre-loaded employees):
| ID | Name | Department | Position |
|---|---|---|---|
| 1 | Rahul Sharma | Engineering | Software Engineer |
| 2 | Priya Desai | HR | HR Manager |
| 3 | Arjun Mehta | Engineering | DevOps Engineer |
| 4 | Sneha Patil | Marketing | Marketing Lead |
| 5 | Vikram Joshi | Finance | Finance Analyst |
| 6 | Bhumika Lokare | Engineering | Data Science |

---

## 🔑 MySQL Password Reset Guide
> Use this if you ever forget your MySQL password or get "Access Denied" error

### Step 1 — Recreate reset.sql
Open **Admin CMD** (right-click → Run as Administrator):
```cmd
echo ALTER USER 'root'@'localhost' IDENTIFIED BY 'bhumi123'; > "C:\Users\bhumi\Downloads\Projects\Employee_Management_System\reset.sql"
echo FLUSH PRIVILEGES; >> "C:\Users\bhumi\Downloads\Projects\Employee_Management_System\reset.sql"
```

Verify it was created:
```cmd
type "C:\Users\bhumi\Downloads\Projects\Employee_Management_System\reset.sql"
```
You should see:
```
ALTER USER 'root'@'localhost' IDENTIFIED BY 'bhumi123';
FLUSH PRIVILEGES;
```

### Step 2 — Stop MySQL
```cmd
net stop MySQL80
```

### Step 3 — Run with init file (leave this window open)
```cmd
"C:\Program Files\MySQL\MySQL Server 8.0\bin\mysqld.exe" --defaults-file="C:\ProgramData\MySQL\MySQL Server 8.0\my.ini" --init-file="C:\Users\bhumi\Downloads\Projects\Employee_Management_System\reset.sql" --console
```
⏳ Wait until you see: `ready for connections`

### Step 4 — Open a SECOND Admin CMD and start MySQL
```cmd
net start MySQL80
```
> If you get "service could not be started", go back to first CMD and press `Ctrl+C` first, then retry.

### Step 5 — Go back to first CMD and press `Ctrl + C`

### Step 6 — Test login
```cmd
"C:\Program Files\MySQL\MySQL Server 8.0\bin\mysql.exe" -u root -pbhumi123
```
If `mysql>` appears — ✅ Password reset successful!

### Step 7 — Re-run the GUI
```cmd
cd C:\Users\bhumi\Downloads\Projects\Employee_Management_System
python gui_app.py
```

---

## 🐛 Common Errors & Fixes

| Error Message | Cause | Fix |
|---|---|---|
| `Access denied for user 'root'` | Wrong password | Follow **Password Reset Guide** above |
| `Cannot connect to MySQL` | MySQL service not running | Run `net start MySQL80` in Admin CMD |
| `Unknown database 'emp_management'` | schema.sql not run | Re-run `schema.sql` in MySQL Workbench |
| `ModuleNotFoundError: mysql.connector` | Driver not installed | Run `pip install mysql-connector-python` |
| `MySQL80 service could not be started` | mysqld.exe still running | Run `taskkill /F /IM mysqld.exe` then `net start MySQL80` |
| `Email already exists` | Duplicate email in form | Use a different email address |
| GUI window doesn't open | Python not in PATH | Reinstall Python and check "Add to PATH" option |

---

## ✅ Quick Checklist — Before Running Every Time

Run through this in 30 seconds before launching the project:

- [ ] **MySQL is running** → open Task Manager → Services → MySQL80 should say "Running"
- [ ] **Password is correct** → `bhumi123` in `gui_app.py` under `DB_CONFIG`
- [ ] **Database exists** → open MySQL Workbench → `emp_management` should appear under Schemas

### One-line MySQL status check (Admin CMD):
```cmd
sc query MySQL80
```
- `STATE: 4 RUNNING` → ✅ Good to go
- `STATE: 1 STOPPED` → Run `net start MySQL80`

---

## 🚀 Quick Start (Every Time — Just 2 Steps)

```cmd
# Step 1: Go to your project folder
cd C:\Users\bhumi\Downloads\Projects\Employee_Management_System

# Step 2: Launch the GUI
python gui_app.py
```

---

## 📄 Resume Description

> **Employee Management System (GUI)** | Python, MySQL, Tkinter  
> Developed a desktop GUI application for employee management using Python (Tkinter) and MySQL. Features include full CRUD operations, live search/filter, salary history tracking, department-wise analytics, and a modern multi-page interface with sidebar navigation. Backend uses a 4-table relational schema with parameterized queries to prevent SQL injection.

---

## 👩‍💻 Project Info

| Item | Detail |
|---|---|
| Author | Bhumika Lokare |
| Language | Python 3.12 |
| Database | MySQL 8.0 |
| GUI Framework | Tkinter (built-in) |
| Project Path | `C:\Users\bhumi\Downloads\Projects\Employee_Management_System` |
| MySQL Password | `bhumi123` |
| Created | April 2026 |
