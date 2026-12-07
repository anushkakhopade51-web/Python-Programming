class Father:
    name=None
    Last_name=None
    def f_details(self, name, Last_name):
        self.name = name
        self.Last_name = Last_name
        print("Father Name:",self.name)
        print("Father Last Name:",self.Last_name)
class Mother:
    m_name=None
    def m_details(self, m_name):
        self.m_name = m_name
        print("Mother Name:",self.m_name)
class Son(Father,Mother):
    s_name=None
    def s_details(self, s_name):
        super().f_details("Krishna","Khopade")
        print("------------------------------")
        super().m_details("Deepali")
        self.s_name = s_name
        print("My Name is:",self.s_name,self.name,self.Last_name)        
obj=Son()
obj.s_details("Anushka")       

# Father Name: Krishna
# Father Last Name: Khopade
# ------------------------------
# Mother Name: Deepali
# My Name is: Anushka Krishna Khopade