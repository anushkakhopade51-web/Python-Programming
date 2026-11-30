class Student:
    #Global Variable
    rollno=20
    name="Sonal"

    def display(self):
        #Local Variable
        mark=89
        subject="Marathi"
        print(mark)
        print(subject)
        print("Display Function")

    def print(self):
     self.name="Sakshi"


s1=Student()
s2=Student()
s1.display()
s1.print()


