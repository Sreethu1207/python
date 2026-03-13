class Circle:
    def __init__(self,radius,pi=3.14):
        self.radius=radius
        self.pi=pi

    def area(self):
        a=self.pi*self.radius*self.radius
        print(a)

    @classmethod
    def value(cls):
        cls.pi=3
        print("value of pi:",cls.pi)

    @staticmethod
    def check(radius):
        if radius>0:
            print("radius is positive")
        else:
            print("radius is negative")


obj=Circle(4)
obj.area()
obj.value()
obj.check(-1)
