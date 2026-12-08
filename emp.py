# Multiple inheritance example



class Company:
    company_name = "TCS"
    def __init__(self):
        print("Company Constructor")

class Employee:
    e_name="Abcd"
    def __init__(self):
        print("Employee Constructor")

class Tech(Company,Employee):
    T_name=None
    def T_details(self, T_name):
        super().__init__()
        print("------------------------------")
        super().__init__()
        self.T_name = T_name
        print(T_name,"is working in",self.company_name,self.e_name)

obj=Tech()
obj.T_details("Anushka")
        

