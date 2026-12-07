#ATM Transcactions System
# name=input("Enter your name: ")
# balance=eval(input("Enter your balance: "))
# deposit=eval(input("Enter your deposit amount: "))
# Withdraw=eval(input("Enter your withdraw amount: "))
# print("Name:",name)     
# print("Balance:",balance-Withdraw+deposit)
# print("Deposit Amount:",deposit)
# print("Withdraw Amount:",Withdraw)
# if Withdraw>balance:
#     print("Insufficient balance")
# Enter your name: Anushka
# Enter your balance: 200000
# Enter your deposit amount: 500
# Enter your withdraw amount: 10000
# Name: Anushka
# Balance: 190500
# Deposit Amount: 500
# Withdraw Amount: 10000

#Create a shopping billing program for a supermarket.
# name=input("Enter Customer name: ")
# Product_name=input("Enter Product name: ")
# quantity=eval(input("Enter Product quantity: "))
# price=eval(input("Enter Product price: "))
# total_amount=quantity*price
# print("Customer Name:",name)
# print("Product Name:",Product_name)
# print("Quantity:",quantity)
# print("Price:",price)
# print("Total:",total_amount)
# if total_amount>5000:
#     print("discount of 10%")
#     discount=total_amount*0.1
#     print("Discount:",discount)
#     print("Final Bill:",total_amount-discount)
# Enter Customer name: Sonal
# Enter Product name: Sugar
# Enter Product quantity: 8
# Enter Product price: 50
# Customer Name: Sonal
# Product Name: Sugar
# Quantity: 8
# Price: 50
# Total: 400    

# class Employee:
#     emp_id=1
#     emp_name="namrata"
#     Salary=50000

#     def salary_details(self):
#         self.emp_id
#         self.emp_name
#         self.Salary
#         HRA=self.Salary*0.2
#         DA=self.Salary*0.1
#         Gross_salary=self.Salary+HRA+DA
#         print("Employee ID:",self.emp_id)
#         print("Employee Name:",self.emp_name)
#         print("Salary:",self.Salary)
#         print("HRA:",HRA)
#         print("DA:",DA)
#         print("Gross Salary:",Gross_salary)

# employee=Employee()
# employee.salary_details()    
#     
# Employee ID: 1
# Employee Name: namrata
# Salary: 50000
# HRA: 10000.0
# DA: 5000.0
# Gross Salary: 65000.0

# class Trainticket:
#     def __init__(self,a,b,c,d,e):
#         self.passenger_name=a
#         self.train_number=b
#         self.source=c
#         self.destination=d
#         self.ticket_price=e

#     def display(self):
#         print("Passenger name:",self.passenger_name)
#         print("Train number:",self.train_number)
#         print("source:",self.source)
#         print("Destination:",self.destination)
#         print("Ticket Price:",self.ticket_price)    
        
# train=Trainticket("Namrata",54321,"Mumbai","Pune",600)
# train2=Trainticket("Anushka",12345,"Pune","Mumbai",800)
# train3=Trainticket("Sonal",67890,"Pune","Nagpur",700)
# total=train.ticket_price+train2.ticket_price+train3.ticket_price
# train.display()
# train2.display()
# train3.display()
# print("Total Ticket amount",total)

# Passenger name: Namrata
# Train number: 54321
# source: Mumbai
# Destination: Pune
# Ticket Price: 600
# Passenger name: Anushka
# Train number: 12345
# source: Pune
# Destination: Mumbai
# Ticket Price: 800
# Passenger name: Sonal
# Train number: 67890
# source: Pune
# Destination: Nagpur
# Ticket Price: 700
# Total Ticket amount 2100

class Student:
    def Student_details(self):
        name="Deepali"
        roll=28

    def result(self):
        marks=[]
        for i in range(5):
            m=eval(input("Enter marks"))
            marks.append(m)
            total=sum(marks)
            percentage=total/5
            print("student name",self.name)
            print("Roll number",self.roll)
            print("total marks",total)
            print("Percentage",percentage)
            if all(m >=35 for m in marks):
                print


