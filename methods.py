class students:
    company_name = "Futura"

    def __init__(self,name):
        self.name=name

    def demo(self):
        print(self.name)

    @classmethod
    def demo1(cls):
        print(cls.company_name)

    @staticmethod
    def demo2(a,b):
        print(a+b)


obj=students("Sreethu")
obj.demo()
obj.demo1()
obj.demo2(10,30)


