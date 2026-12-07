create database office_db;
use office_db;
create table employees(
emp_id varchar(10) primary key,
emp_name varchar(100) ,
department varchar(20),
city varchar(10),
manager_id varchar(10),
salary_inr int
);
create table managers (
manager_id varchar(10) primary key,
manager_name varchar(100),
department varchar(50),
city varchar(50),
salary_inr int
);

INSERT INTO managers
(manager_id, manager_name, department, city, salary_inr)
VALUES
('M001','Amit Sharma','IT','Pune',85000),
('M002','Priya Nair','HR','Bengaluru',88500),
('M003','Rahul Mehta','Finance','Kolkata',92000),
('M004','Neha Kapoor','Sales','Mumbai',95500),
('M005','Vikram Singh','Operations','Hyderabad',99000),
('M006','Anjali Rao','IT','Jaipur',102500),
('M007','Karan Shah','HR','Delhi',106000),
('M008','Sneha Iyer','Finance','Chennai',109500),
('M009','Rohit Verma','Sales','Pune',113000),
('M010','Pooja Gupta','Operations','Bengaluru',116500),
('M011','Arjun Patel','IT','Kolkata',120000),
('M012','Meera Joshi','HR','Mumbai',123500),
('M013','Nikhil Das','Finance','Hyderabad',127000),
('M014','Ritu Malhotra','Sales','Jaipur',130500),
('M015','Sanjay Kulkarni','Operations','Delhi',134000),
('M016','Kavita Menon','IT','Chennai',137500),
('M017','Dev Bansal','HR','Pune',141000),
('M018','Isha Sethi','Finance','Bengaluru',144500),
('M019','Manish Yadav','Sales','Kolkata',148000),
('M020','Tanya Bose','Operations','Mumbai',151500);

INSERT INTO employees
(emp_id, emp_name, department, city, manager_id, salary_inr)
VALUES
('E001','Aarav Kumar','IT','Delhi','M001',32000),
('E002','Diya Shah','Finance','Jaipur','M008',33750),
('E003','Aditya Jain','Operations','Hyderabad','M015',35500),
('E004','Sara Khan','HR','Mumbai','M002',37250),
('E005','Rohan Gupta','Sales','Kolkata','M009',39000),
('E006','Ananya Das','IT','Bengaluru','M016',40750),
('E007','Kabir Sinha','Finance','Pune','M003',42500),
('E008','Ishita Rao','Operations','Chennai','M010',44250),
('E009','Varun Nair','HR','Delhi','M017',46000),
('E010','Simran Kaur','Sales','Jaipur','M004',47750),
('E011','Yash Patel','IT','Hyderabad','M011',49500),
('E012','Nisha Verma','Finance','Mumbai','M018',51250),
('E013','Harsh Mehta','Operations','Kolkata','M005',53000),
('E014','Tara Kapoor','HR','Bengaluru','M012',54750),
('E015','Om Prakash','Sales','Pune','M019',56500),
('E016','Riya Sen','IT','Chennai','M006',58250),
('E017','Akash Singh','Finance','Delhi','M013',60000),
('E018','Maya Iyer','Operations','Jaipur','M020',61750),
('E019','Sahil Bansal','HR','Hyderabad','M007',63500),
('E020','Pallavi Joshi','Sales','Mumbai','M014',65250);

-- Merge both DataFrames on manager_id and display employee name, manager name, employee city and manager city.
select emp_id,emp_name,employees.manager_id,manager_name
from employees
inner join managers
on employees.manager_id = managers.manager_id;

-- Find employees whose city differs from their manager’s city
select *
from employees
inner join managers
on employees.manager_id = managers.manager_id
where employees.city != managers.city;

-- Calculate employee count and average salary department-wise.
select department ,count(emp_name),avg(salary_inr)
from employees
group by department;

-- Find the highest-paid employee in each department.
select emp_name,salary_inr,department
from employees
where (department,salary_inr) in 
( select department,max(salary_inr)
from employees
group by department);

-- Calculate the number of employees reporting to each manager.
select manager_name,count(emp_id)
from managers
inner join employees
on employees.manager_id = managers.manager_id
group by manager_name;




