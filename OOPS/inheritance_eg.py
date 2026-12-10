# class Camera():
#     camera_name=None
#     camera_model=None
#     brand=None
#     def camera_details(self,name,model,brand):
#         self.camera_name=name
#         self.camera_model=model
#         self.brand=brand
#         print("Camera name is:",self.camera_name)
#         print("Camera model is:",self.camera_model)
#         print("Camera brand is:",self.brand)

# class Music_Player(): 
#     MP_name=None
#     MP_Brand=None
#     def MP_details(self, name, brand):
#         self.MP_name=name
#         self.MP_Brand=brand
#         print("Music Player name is:",self.MP_name)
#         print("Music Player brand is:",self.MP_Brand)

                       
# class Smartphone(Camera,Music_Player):
#      S_name=None
#      S_model=None
#      def S_details(self, name, model):
#         super().camera_details("iPhone 14 Pro Max","A2650","Apple")
#         super().MP_details("iPod","Apple")
#         self.S_name=name
#         self.S_model=model
#         print("Smartphone name is:",self.S_name)
#         print("Smartphone model is:",self.S_model)

# obj=Smartphone()
# obj.S_details("iPhone 18 Pro Max","A2650")  

# Camera name is: iPhone 14 Pro Max
# Camera model is: A2650
# Camera brand is: Apple
# Music Player name is: iPod
# Music Player brand is: Apple
# Smartphone name is: iPhone 18 Pro Max
# Smartphone model is: A2650


# class Smartcar():
#     name=None
#     def car(self,name):
#         self.name=name
#         print("Car name is:",self.name)
            
            
# class GPS_Navigation(Smartcar):
#     def gps(self):
#         super().car("BMW")
#         print("Child 1 Class")

# class Music_System(Smartcar):
#     def music(self):
#         super().car("Audi")
#         print("Child 2 Class")        

# obj=GPS_Navigation()
# obj.gps()
# obj=Music_System()
# obj.music()

# Car name is: BMW
# Child 1 Class
# Car name is: Audi
# Child 2 Class

# class Bankaccount():
#     bank_name="SBI"
#     Account_type="Saving"
#     Branch_name="Pune"
#     def Bank_details(self):
#         self.bank_name="SBI"
#         self.Account_type="Saving"
#         self.Branch_name="Pune"
#         Balance=28000
#         Withdraw=5000
#         Deposit=10000
#         Updated_Balance=Balance-Withdraw+Deposit
#         print("Bank name is:",self.bank_name)
#         print("Account type is:",self.Account_type)
#         print("Branch name is:",self.Branch_name)
#         print("Balance is:",Balance)
#         print("Withdraw amount is:",Withdraw)
#         print("Deposit amount is:",Deposit)
#         print("Updated Balance is:",Updated_Balance)

# class Loan(Bankaccount):
#     def loan_detail(self):
#         super().Bank_details()
#         Loan_type="Home Loan"
#         Loan_amount=500000
#         ROI=7.5
#         EMI=Loan_amount*ROI/100
#         print("Loan type is:",Loan_type)
#         print("Loan amount is:",Loan_amount)
#         print("Rate of Interest is:",ROI)
#         print("EMI is:",EMI)

# class Customer(Loan):
#     def customer_detail(self):
#         super().loan_detail()
#         C_name="Anushka"
#         C_age=25
#         C_gender="Female"
#         Account_number=1234567890
#         print("Account number is:",Account_number)
#         print("Customer name is:",C_name)
#         print("Customer age is:",C_age)
#         print("Customer gender is:",C_gender)        
# obj=Customer()
# obj.customer_detail()        

# Bank name is: SBI
# Account type is: Saving
# Branch name is: Pune
# Balance is: 28000
# Withdraw amount is: 5000
# Deposit amount is: 10000
# Updated Balance is: 33000
# Loan type is: Home Loan
# Loan amount is: 500000
# Rate of Interest is: 7.5
# EMI is: 37500.0
# Account number is: 1234567890
# Customer name is: Anushka
# Customer age is: 25
# Customer gender is: Female

# class Machine():
#     def details(self):
#         name="Kyocera" 
#         model="ECOSYS P5026cdw"
#         print("Machine name is:",name)
#         print("Machine model is:",model)

# class Printer(Machine):
#     def printer_details(self):
#         super().details()
#         pages=100
#         type="duplex"
#         print("Printer pages are:",pages)
#         print("Printer type is:",type)
# class Scanner(Machine):
#     def scanner_details(self):
#         super().details()
#         resolution="1200 dpi"
#         type="flatbed"
#         print("Scanner resolution is:",resolution)
#         print("Scanner type is:",type)
# obj=Printer()
# obj.printer_details()
# obj=Scanner()
# obj.scanner_details()    

# Machine name is: Kyocera
# Machine model is: ECOSYS P5026cdw
# Printer pages are: 100
# Printer type is: duplex
# Machine name is: Kyocera
# Machine model is: ECOSYS P5026cdw
# Scanner resolution is: 1200 dpi
# Scanner type is: flatbed

# class HTML():
#     def display(self):
#         print("HTML Course")

# class CSS():
#     def display1(self):
#         print("CSS Course")

# class Web_developer(HTML,CSS):
#     def display(self):
#         super().display()
#         super().display1()
#         print("Web Developer Course")    
        
# obj=Web_developer()
# obj.display()           

# HTML Course
# CSS Course
# Web Developer Course

# class Doctor():
#     def display(self):
#         print("Parent class")

# class Surgeon(Doctor):
#     def display1(self):
#      super().display()
#      print("Child 1 Class")

# class Specialist(Doctor):
#    def display2(self):
#       super().display()
#       print("Child 2 Class")

# obj=Surgeon()
# obj.display1()
# obj2=Specialist()
# obj2.display2()

# Parent class
# Child 1 Class
# Parent class
# Child 2 Class      

class Engine():
    def Engine_type(self):
        Engine_type="abcd"
        print("Engine Type is", Engine_type)

class Fuel():
    def Fuel_type(self):
       Fuel_type="Petrol"  
       print("Fuel Type is", Fuel_type)   

         