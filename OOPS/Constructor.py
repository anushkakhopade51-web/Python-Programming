#Default Constructor 
# class Student:
#     name="Anushka"
#     roll_no=20
#     def __init__(self):
#         self.name
#         self.roll_no
#         age=18
#         print(self.name)
#         print(self.roll_no)
#         print(age)

#     def display(self):
#             subject="Hindi"
#             print(subject)

# s1=Student()
# s1.display()        

#Parameterized Constructor

class Car:

    def __init__(self,Car_name,model):
        self.Car_name=Car_name
        self.model=model
        print(self.Car_name)
        print(self.model)

    def display(self,Price):
        self.Price=Price
        print(self.Price)
           

car=Car("BMW","X5")
car.display(2000000)