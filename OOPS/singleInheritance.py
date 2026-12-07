class Father():
    def behaviour(self):
        print("Father class")

class Son(Father):
    def SonBehave(self):
        super().behaviour()
        print("Son class")

obj=Son()
obj.SonBehave()


# Father class
# Son class
