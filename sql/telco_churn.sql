create database if not exists new;
use new;

create table customers(
customerID varchar(20) primary key,
gender varchar(10),
senior_citizen int,
partner varchar(10),
dependents varchar(10),
tenure int,
phone_service varchar(20),
multiple_lines varchar(30),
internet_service varchar(50),
online_security varchar(30),
online_backup varchar(30),
device_protection varchar(30),
tech_support varchar(30),
streaming_tv varchar(30),
streaming_movies varchar(30),
contract varchar(30),
paperless_billing varchar(10),
payment_method varchar(50),
monthly_charges decimal(10,2),
total_charges decimal(10,2),
churn varchar(10),
signup_date date default(current_date - interval floor(rand()*365)day)
);

select * from customers;

select customerID,gender,senior_citizen,partner,dependents,tenure,internet_service,contract,monthly_charges,total_charges,churn,signup_date
from customers
where signup_date <= current_date()
limit 0,1000;

