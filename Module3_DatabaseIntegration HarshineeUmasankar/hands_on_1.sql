-- Task 1: Create the Database and Tables
-- 1.Create new database 

CREATE DATABASE college_db;
USE college_db;
-- Table cration with all constraints

CREATE TABLE departments (
    department_id INT PRIMARY KEY AUTO_INCREMENT,
    dept_name VARCHAR(100) NOT NULL,
    hod_name VARCHAR(100),
    budget DECIMAL(12,2)
);

CREATE TABLE students (
    student_id INT PRIMARY KEY AUTO_INCREMENT,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    date_of_birth DATE,
    department_id INT,
    enrollment_year INT,

    FOREIGN KEY (department_id)
    REFERENCES departments(department_id)
);
CREATE TABLE courses (
    course_id INT PRIMARY KEY AUTO_INCREMENT,
    course_name VARCHAR(150) NOT NULL,
    course_code VARCHAR(20) UNIQUE,
    credits INT,
    department_id INT,

    FOREIGN KEY (department_id)
    REFERENCES departments(department_id)
);
CREATE TABLE professors (
    professor_id INT PRIMARY KEY AUTO_INCREMENT,
    prof_name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE,
    department_id INT,
    salary DECIMAL(10,2),

    FOREIGN KEY (department_id)
    REFERENCES departments(department_id)
);

CREATE TABLE enrollments (
    enrollment_id INT PRIMARY KEY AUTO_INCREMENT,
    student_id INT,
    course_id INT,
    enrollment_date DATE,
    grade CHAR(2),

    FOREIGN KEY (student_id)
    REFERENCES students(student_id),

    FOREIGN KEY (course_id)
    REFERENCES courses(course_id)
);
INSERT INTO departments (dept_name, hod_name, budget)
VALUES
('Computer Science', 'Dr. Ramesh Kumar', 850000.00),
('Electronics', 'Dr. Priya Nair', 620000.00),
('Mechanical', 'Dr. Suresh Iyer', 540000.00),
('Civil', 'Dr. Ananya Sharma', 430000.00);

INSERT INTO students
(first_name, last_name, email, date_of_birth, department_id, enrollment_year)
VALUES
('Arjun', 'Mehta', 'arjun.mehta@college.edu', '2003-04-12', 1, 2022),
('Priya', 'Suresh', 'priya.suresh@college.edu', '2003-07-25', 1, 2022),
('Rohan', 'Verma', 'rohan.verma@college.edu', '2002-11-08', 2, 2021),
('Sneha', 'Patel', 'sneha.patel@college.edu', '2004-01-30', 3, 2023),
('Vikram', 'Das', 'vikram.das@college.edu', '2003-09-14', 1, 2022),
('Kavya', 'Menon', 'kavya.menon@college.edu', '2002-05-17', 2, 2021),
('Aditya', 'Singh', 'aditya.singh@college.edu', '2004-03-22', 4, 2023),
('Deepika', 'Rao', 'deepika.rao@college.edu', '2003-08-09', 1, 2022);

INSERT INTO courses
(course_name, course_code, credits, department_id)
VALUES
('Data Structures & Algorithms', 'CS101', 4, 1),
('Database Management Systems', 'CS102', 3, 1),
('Object Oriented Programming', 'CS103', 4, 1),
('Circuit Theory', 'EC101', 3, 2),
('Thermodynamics', 'ME101', 3, 3);


INSERT INTO enrollments
(student_id, course_id, enrollment_date, grade)
VALUES
(1, 1, '2022-07-01', 'A'),
(1, 2, '2022-07-01', 'B'),

(2, 1, '2022-07-01', 'B'),
(2, 3, '2022-07-01', 'A'),

(3, 4, '2021-07-01', 'A'),

(4, 5, '2023-07-01', NULL),

(5, 1, '2022-07-01', 'C'),
(5, 2, '2022-07-01', 'A'),

(6, 4, '2021-07-01', 'B'),

(7, 5, '2023-07-01', NULL),

(8, 1, '2022-07-01', 'A'),
(8, 3, '2022-07-01', 'B');


INSERT INTO professors (prof_name, email, department_id, salary)
VALUES
('Dr. Anand Krishnan', 'anand.k@college.edu', 1, 95000.00),
('Dr. Meena Pillai', 'meena.p@college.edu', 1, 88000.00),
('Dr. Sunil Rajan', 'sunil.r@college.edu', 2, 82000.00),
('Dr. Latha Gopal', 'latha.g@college.edu', 3, 79000.00),
('Dr. Kartik Bose', 'kartik.b@college.edu', 4, 76000.00);

DESC departments;
DESC students;
DESC courses;
DESC professors;
DESC enrollments;

SELECT COUNT(*) FROM departments;
SELECT COUNT(*) FROM enrollments;
-- Task 2: Normalization Analysis

-- 1NF:
-- All the tables satisfy Firsst Normal Form because every column stores only single values.
-- Hypothetical situation for violation of 1NF: Each student has one email per row. A violation would occur if multiple emails
-- were stored in a single column like 'renu@gmail.com,renu2@gmail.com'

-- 2NF:
-- The schema satisfies Second Normal Form because all non-key attributes depend on the entire key.
-- In the enrollments table, the candidate key is (student_id, course_id) and attributes such as enrollment_date and grade describe a student's enrollment in a specific course,
-- so they depend on both student_id and course_id and not just one of them.

-- 3NF:
-- The schema satisfies Third Normal Form because there are no transitive dependencies.
-- For example,here the students table stores department_id instead of dept_name.
-- Department details such as dept_name and hod_name are stored only in the departments table.
-- If dept_name were stored in students, then accessing would be as follows:
-- student_id -> department_id -> dept_name
-- which would create a transitive dependency and violate 3NF.
-- Therefore, the enrollments table and the overall schema satisfy 3NF.

-- Task 3: ALTER
ALTER TABLE students
ADD phone_number VARCHAR(15);

ALTER TABLE courses
ADD max_seats INT DEFAULT 60;

ALTER TABLE enrollments
ADD CONSTRAINT check_grade
CHECK(grade IN ('A','B','C','D','E','F') OR grade IS NULL);

ALTER TABLE departments
CHANGE hod_name head_of_dept VARCHAR(100);

ALTER TABLE students
DROP COLUMN phone_number;

SELECT COLUMN_NAME
FROM INFORMATION_SCHEMA.COLUMNS
WHERE TABLE_NAME = 'students';

SELECT COLUMN_NAME
FROM INFORMATION_SCHEMA.COLUMNS
WHERE TABLE_NAME = 'courses';

SELECT COLUMN_NAME
FROM INFORMATION_SCHEMA.COLUMNS
WHERE TABLE_NAME = 'departments';
