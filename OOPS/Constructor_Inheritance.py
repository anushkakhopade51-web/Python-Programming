class Father:
    def __init__(self, name):
        self.name = name
        print("Father's name is:",self.name)

class Son(Father):
    def __init__(self,s_name):
        super().__init__("Krishna")  # Assuming a default name for the father
        self.s_name = s_name
        print("Son's name is:",self.s_name)    
            
obj=Son("Pratik")        

# Father's name is: Krishna
# Son's name is: Pratik