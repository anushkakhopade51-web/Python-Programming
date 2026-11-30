class Employee:
    ename="Anushka"
    Company_name="TCS"

    def namrata(self):
        self.ename="Namrata"
        self.Company_name="Infosys"
        empid=1
        salary=10000
        print(self.Company_name)
        print(empid)
        print(self.ename)
        print(salary)

employee=Employee()
employee.namrata()        