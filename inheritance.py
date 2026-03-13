class parent:

    def __init__(self,name,mark):
        self.name=name
        self.mark=mark

    def method1(self):
        print("parent class")


class child(parent):
    def __init__(self,place,name,mark):
        self.place=place
        super().__init__(name,mark)

    def method2(self):
        print(self.name,self.mark,self.place)


obj=child("Vadakara","Sreethu",25)
# obj.method1()
obj.method2()
