class A():
    def __init__(self):
        print("This is class A")

class B(A):
    def __init__(self):
        super().__init__()
        print("This is class B")

class C(B):  
    def __init__(self):
        super().__init__()
        print("This is class C")

class D(C):
    def __init__(self):
        print("This is class D")
        return super().__init__()

class E(D):
    def __init__(self):
        print("This is class E")
        return super().__init__()

obj=E()        
    