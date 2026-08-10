CREATE DATABASE IF NOT EXISTS emp_management;
USE emp_management;


CREATE TABLE departments (
    dept_id     INT AUTO_INCREMENT PRIMARY KEY,
    dept_name   VARCHAR(100) NOT NULL UNIQUE,
    location    VARCHAR(100)
);

CREATE TABLE employees (
    emp_id      INT AUTO_INCREMENT PRIMARY KEY,
    first_name  VARCHAR(50)  NOT NULL,
    last_name   VARCHAR(50)  NOT NULL,
    email       VARCHAR(100) NOT NULL UNIQUE,
    phone       VARCHAR(15),
    dept_id     INT,
    position    VARCHAR(100),
    hire_date   DATE         NOT NULL,
    salary      DECIMAL(10,2),
    status      ENUM('Active','Inactive','On Leave') DEFAULT 'Active',
    FOREIGN KEY (dept_id) REFERENCES departments(dept_id) ON DELETE SET NULL
);

CREATE TABLE salaries (
    salary_id   INT AUTO_INCREMENT PRIMARY KEY,
    emp_id      INT NOT NULL,
    amount      DECIMAL(10,2) NOT NULL,
    effective_date DATE NOT NULL,
    FOREIGN KEY (emp_id) REFERENCES employees(emp_id) ON DELETE CASCADE
);

CREATE TABLE attendance (
    attendance_id INT AUTO_INCREMENT PRIMARY KEY,
    emp_id        INT NOT NULL,
    date          DATE NOT NULL,
    status        ENUM('Present','Absent','Half Day','Leave') DEFAULT 'Present',
    FOREIGN KEY (emp_id) REFERENCES employees(emp_id) ON DELETE CASCADE
);

-- Seed data
INSERT INTO departments (dept_name, location) VALUES
    ('Engineering',  'Floor 3'),
    ('HR',           'Floor 1'),
    ('Marketing',    'Floor 2'),
    ('Finance',      'Floor 4');

INSERT INTO employees (first_name, last_name, email, phone, dept_id, position, hire_date, salary) VALUES
    ('Rahul',   'Sharma',  'rahul@company.com',  '9876543210', 1, 'Software Engineer', '2022-01-15', 75000.00),
    ('Priya',   'Desai',   'priya@company.com',  '9123456789', 2, 'HR Manager',        '2021-06-01', 60000.00),
    ('Arjun',   'Mehta',   'arjun@company.com',  '9988776655', 1, 'DevOps Engineer',   '2023-03-10', 80000.00),
    ('Sneha',   'Patil',   'sneha@company.com',  '9001122334', 3, 'Marketing Lead',    '2020-11-20', 55000.00),
    ('Vikram',  'Joshi',   'vikram@company.com', '9765432100', 4, 'Finance Analyst',   '2022-08-05', 65000.00);
    
select* from employees;


    
    