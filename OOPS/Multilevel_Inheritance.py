class Grandfather():
    name=None
    Last_name=None
    def g_details(self, name, Last_name):
        self.name = name
        self.Last_name = Last_name
        print("Grandfather Name:",self.name)
        print("Grandfather Last Name:",self.Last_name)

class Father(Grandfather):
    f_name=None
    def f_details(self, f_name):
        super().g_details("Mahesh","Patil")
        self.f_name = f_name
        print("Father Name:",self.f_name)

class Son(Father):
    s_name=None
    def s_details(self, s_name):
        super().f_details("ramesh")
        self.s_name = s_name
        print("My Name is:",self.s_name,self.f_name,self.Last_name)

obj=Son()        
obj.s_details("Sakshi")

# Grandfather Name: Mahesh
# Grandfather Last Name: Patil
# Father Name: ramesh
# My Name is: Sakshi ramesh Patil
