class Father:
    def __init__(self):
        print("Father Constructor")

class Son1(Father):  
    def __init__(self):
        super().__init__()
        print("Son1 Constructor")

class Son2(Father):
    def __init__(self):
        super().__init__()
        print("Son2 Constructor")

obj1=Son1()
obj2=Son2()
        