USE college_db;
-- Task 1: Insert Update AND delete data
-- Insertion of sample data has bee completed in HANDSON1.sql file alongside creation of the database

-- Insertion of additional students:

INSERT INTO students VALUES (9,'Harshinee','Umasankar','harshineeu2111@gmail.com','2005-11-21',1,2023);
INSERT INTO students VALUES (10,'Francine','Geneva','francie@gmail.com','2006-09-04',2,2022);

UPDATE enrollments
SET grade='B'
WHERE student_id=5 AND course_id=1;

SELECT * FROM enrollments
WHERE grade IS NULL;

DELETE FROM enrollments
WHERE grade IS NULL;

SELECT * FROM enrollments
WHERE grade IS NULL;

SELECT COUNT(*) FROM students;
SELECT COUNT(*) FROM departments;
SELECT COUNT(*) FROM professors;
SELECT COUNT(*) FROM courses;
SELECT COUNT(*) FROM enrollments;

-- Task 2
SELECT * FROM students
WHERE enrollment_year=2022
ORDER BY last_name;

SELECT * FROM courses
WHERE credits>3
ORDER BY credits DESC;

SELECT professor_id, prof_name, salary FROM professors
WHERE salary BETWEEN 80000 AND 950000;

SELECT * FROM students
WHERE email LIKE '@college.edu';

SELECT enrollment_year, COUNT(*) AS Total_students
FROM students
GROUP BY enrollment_year;

-- Task 3
SELECT concat(s.first_name,' ',s.last_name) AS student_name, d.dept_name
FROM students s JOIN departments d ON s.department_id=d.department_id;

SELECT concat(s.first_name,' ',s.last_name) AS student_name, c.course_name, e.grade,
       e.enrollment_date
FROM students s JOIN enrollments e ON s.student_id=e.student_id
JOIN courses c ON e.course_id=c.course_id;

SELECT s.student_id,
       CONCAT(s.first_name,' ',s.last_name) AS student_name
FROM students s
LEFT JOIN enrollments e
ON s.student_id = e.student_id
WHERE e.student_id IS NULL;

SELECT c.course_name,
       COUNT(e.student_id) AS total_students
FROM courses c
LEFT JOIN enrollments e
ON c.course_id = e.course_id
GROUP BY c.course_id, c.course_name;

SELECT d.dept_name,
       p.prof_name,
       p.salary
FROM departments d
LEFT JOIN professors p
ON d.department_id = p.department_id;

-- Task 4
SELECT COUNT(e.student_id) AS enrollment_count, c.course_name
FROM enrollments e JOIN courses c ON e.course_id=c.course_id
GROUP BY c.course_id,c.course_name;

SELECT d.dept_name,
       ROUND(AVG(p.salary),2) AS average_salary
FROM departments d
JOIN professors p
ON d.department_id = p.department_id
GROUP BY d.department_id, d.dept_name;

SELECT dept_name,
       budget
FROM departments
WHERE budget > 600000;

SELECT e.grade,
       COUNT(*) AS grade_count
FROM enrollments e
JOIN courses c
ON e.course_id = c.course_id
WHERE c.course_code = 'CS101'
GROUP BY e.grade;

SELECT d.dept_name,
       COUNT(e.student_id) AS total_students
FROM departments d
JOIN students s
ON d.department_id = s.department_id
JOIN enrollments e
ON s.student_id = e.student_id
GROUP BY d.department_id, d.dept_name
HAVING COUNT(e.student_id) > 2;