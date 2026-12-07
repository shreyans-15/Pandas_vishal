select * from Customers
where city = "Mumbai";

select * from Customers
where age > 35;

select * from Accounts
where account_status = "Active";

select * from Accounts
where balance between 50000 and 200000;

select * from Customers
where city in ("Mumbai","Pune","Delhi");

select * from Customers
where customer_name like 'R%' ;

select * from Loans
where loan_status != "Approved";

select * from Transactions
where transaction_date >= '2026-01-01'and transaction_date >= '2026-01-01';

select * from Employees
where (salary > 60000) and (salary < 100000);

select distinct city from Customers;

select * from Customers order by age asc;

select * from Accounts 
order by balance asc limit 3;

select * from Loans
order by loan_amount desc limit 5;

select * from Transactions
order by transaction_date desc limit 5;

select * 
from Accounts 
order by account_type ASC, balance DESC;

select account_type, sum(balance) as total_balance
from accounts
group by account_type
having sum(balance) > 1000000;

select account_id, count(*) as total_transactions
from transactions
group by account_id
having count(*) > 2;

select customer_id, sum(balance) as total_balance
from accounts
group by customer_id
having sum(balance) > 400000;